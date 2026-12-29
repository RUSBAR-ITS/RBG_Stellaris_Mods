"""Literal equipment editor addresses and control bindings. Layout stays in the GUI files."""

from argparse import ArgumentParser
from datetime import datetime, timezone
from hashlib import sha256
from struct import pack

from bindings import reachable, selector
from catalog import MOD, ROOT, PROFILE, SYNTAX, dump, parse_text, require
from dictionary import BASE, NS
from editor_bindings import ACCOUNTS, accounts, shared_template
from editor_data import equipment_order
from editor_feedback import feedback
from registry_bindings import registry_bindings, RESOURCES as PRICE_RESOURCES
from quote_bindings import quote_bindings
from menu_bindings import menu_bindings
from order_bindings import order_bindings
from price_bindings import price_bindings, price_controls
from defense_bindings import defense_bindings, defense_controls

COMMANDS = NS + "commands/"
SLOTS = range(1, 31)
ROWS = range(1, 78)
RESOURCES = tuple(dict.fromkeys(x for _, x in accounts()))


def eq(field, value, op="="):
    return f"check_variable = {{ which = {NS}{field} value {op} {value} }}"


def free(n):
    return f"resource_stockpile_compare = {{ resource = {NS}reserve_{n} value >= 1000000 }}"


def addresses(items):
    resources, loads, available, versions, stores = [], [], [], [], []
    effects = [shared_template("reserve_init"), "\tif = { limit = { NOT = { has_country_flag = " + NS + "reserve_issued } }"]
    for n in SLOTS:
        f, l = divmod(n - 1, 10)
        head = "if" if n == 1 else "else_if"
        ident = eq("ui_id", n)
        record = f"{NS}s{n}_rev"
        resources.append(f"""{NS}reserve_{n} = {{
    category = other
    tradable = no
    tradable_in_market = {{ always = no }}
    visibility_prerequisite = {{ always = no }}
    fixed_max_amount = yes
    max = 1000000
}}""")
        effects.append(f"\t\tset_resource = {{ resource = {NS}reserve_{n} value = 1000000 }}")
        loads.append(f"""{head} = {{
    limit = {{ {eq("ui_family", f)} {eq("ui_slot", l + 1)} }}
    {NS}load_gear_s{n} = yes
    {NS}load_fields = {{ N = {n} F = {f} }}
}}""")
        available.append(f"\t\tAND = {{ {ident} {free(n)} }}")
        # Scripted text may inspect every OR operand. Select a slot first,
        # then read its revision only in the branch where the field exists.
        versions.append(f"""\t\t{head} = {{
\t\t\tlimit = {{ {ident} }}
\t\t\t{eq("ui_family", f)} {eq("ui_slot", l + 1)}
\t\t\tif = {{ limit = {{ is_variable_set = {record} }} {eq("d_rev", record)} }}
\t\t\telse = {{ {eq("d_rev", 0)} }}
\t\t}}""")
        stores.append(f"\t{head} = {{ limit = {{ {ident} }} {NS}store_record = {{ N = {n} }} }}")
    yield f"common/strategic_resources/{NS}reserve.txt", "\n".join(resources)
    yield "common/inline_scripts/" + COMMANDS + "slots_load.txt", "\n".join(loads)
    required = " ".join(f"is_variable_set = {NS}{key}" for key in ("ui_id", "ui_family", "ui_slot", "d_rev"))
    guards = [shared_template("unlocked"), "\tis_variable_set = " + NS + "ui_id",
              "\tOR = {", *available, "\t}", "}",
              shared_template("same_revision"), "\tif = {", f"\t\tlimit = {{ {required} }}",
              *versions, "\t\telse = { always = no }", "\t}", "\telse = { always = no }", "}"]
    yield f"common/scripted_triggers/{NS}records.txt", "\n".join(guards)
    effects.extend(["\t\tset_country_flag = " + NS + "reserve_issued", "\t}", "}",
                    shared_template("store_slot"), *stores, "}", shared_template("store_record"),
                    NS + "store_fields = { N = $N$ }"])
    effects.extend(f"\t{NS}store_pair = {{ CODE = {c} REC = s$N$ }}" for c in sorted(items))
    effects.extend(["}", shared_template("refresh")])
    # The UI may evaluate the hidden save effect with no bound station.
    effects.append("\tif = { limit = { is_scope_valid = yes is_scope_type = starbase exists = owner exists = ship exists = fleet }")
    body_start = len(effects)
    effects.append(f"\t{NS}scan_saved = yes")
    # Direct calls keep the shared row and resource readers within four effects.
    saved = "\n".join(f"                {NS}{action} = {{ {arg} = {i} }}"
                      for action, arg in (("read_arm", "J"), ("bill_line", "H")) for i in SLOTS)
    # Match the family precedence of bind even if a level comparison matches more than one kind.
    for f, family in ((1, "is_orbital_ring"), (2, "is_space_citadel"), (0, "is_normal_starbase")):
        head = "if" if f == 1 else "else_if"
        effects.append(f"\t{head} = {{ limit = {{ {family} = yes }}")
        for n in range(10 * f + 1, 10 * f + 11):
            effects.append(f"""\t\tif = {{
            limit = {{ NOT = {{ {NS}paid_here = {{ N = {n} }} }} }}
            {NS}menu_clear = {{ N = {n} ID = {n:02} }}
            clear_variables = {NS}q{n}_
            if = {{
                limit = {{ owner = {{ {NS}saved_header = {{ N = {n} MAX = {(77,63,18)[f]} }} }} }}
                {NS}equipment_s{n} = yes
                {NS}totals = {{ Z = q{n} }}
                {NS}start_saved = {{ N = {n} }}
                {NS}read_saved = {{ N = {n} }}
{saved}
                {NS}finish_bill = yes
                {NS}publish_saved = {{ N = {n} }}
                {NS}menu_publish = {{ N = {n} ID = {n:02} }}
            }}
        }}""")
        effects.append("\t}")
    effects.extend(f"\tclear_variables = {NS}{prefix}_" for prefix in ("v", "d", "ui", "scan", "work"))
    effects[body_start:] = ["\t"+line for line in "\n".join(effects[body_start:]).splitlines()]
    effects.extend(["\t}", "}", shared_template("count_position")])
    for i in ROWS:
        head = "if" if i == 1 else "else_if"
        effects.append(f"""\t{head} = {{
        limit = {{ {eq("work_pos", i)} NOT = {{ is_variable_set = {NS}work_seen{i} }} }}
        set_variable = {{ which = {NS}work_seen{i} value = 1 }}
        change_variable = {{ which = {NS}work_rows value = 1 }}
    }}""")
    effects.extend(["}", shared_template("remember")])
    effects.extend(f"\t{NS}original = {{ I = {i} }}" for i in ROWS)
    effects.extend(["}", shared_template("diff"), f"\tset_variable = {{ which = {NS}ui_changed value = 0 }}",
                    f"\tif = {{ limit = {{ NOT = {{ {eq('d_n', NS+'ui_original_n')} }} }}",
                    f"\t\tset_variable = {{ which = {NS}ui_changed value = 1 }} }}", "\telse = {"])
    effects.extend(f"\t\t{NS}compare = {{ I = {i} }}" for i in ROWS)
    effects.extend(["\t}", f"\tset_variable = {{ which = {NS}d_dirty value = {NS}ui_changed }}",
                    f"\tif = {{ limit = {{ NOT = {{ check_variable = {{ which = {NS}d_arms value = {NS}ui_original_arms }} }} }}",
                    f"\t\tset_variable = {{ which = {NS}d_dirty value = 1 }} }}",
                    f"\t{NS}compare_arms = yes",
                    f"\tif = {{ limit = {{ NOT = {{ {eq('d_show', NS+'ui_original_show')} }} }}",
                    f"\t\tset_variable = {{ which = {NS}d_dirty value = 1 }} }}", "}",
                    shared_template("compact"), f"\tif = {{ limit = {{ is_variable_set = {NS}work_remove }}"])
    effects.extend(f"\t\t{NS}shift = {{ I = {i} J = {i+1} }}" for i in range(1, max(ROWS)))
    effects.extend([f"\t\t{NS}index_address = {{ OP = drop_tail AT = {NS}d_n }}",
                    f"\t\tchange_variable = {{ which = {NS}d_n value = -1 }}", "\t}",
                    "\tclear_variables = " + NS + "work_", "}", shared_template("totals")])
    for stage, time in (("base", "days"), ("net", "work")):
        for r in (*RESOURCES, "time"):
            total = ("base_days" if stage == "base" else "work") if r == "time" else stage + "_" + r
            field = NS + "$Z$_" + total
            effects.append(f"\tset_variable = {{ which = {field} value = 0 }}")
            for kind, keys in ACCOUNTS.items():
                if r == "time" or r in keys:
                    source = NS + "$Z$_" + kind + "_" + (time if r == "time" else stage + "_" + r)
                    effects.append(f"\tchange_variable = {{ which = {field} value = {source} }}")
    effects.append(f"\tset_variable = {{ which = {NS}$Z$_days value = value:{NS}total_days|Z|$Z$| }}")
    yield f"common/scripted_effects/{NS}records.txt", "\n".join([*effects, "}"])


def equipment():
    files = {p.relative_to(MOD).as_posix(): p.read_bytes() for p in (MOD / BASE).rglob("*.txt")}
    items = {}
    for col in ("modules", "buildings"):
        rows = equipment_order(files, col)
        expected = [(g, code) for g, pair in enumerate(PROFILE["order"].values(), 1)
                    for code in pair[int(col == "buildings")]]
        require([(int(r["g"]), int(r["code"])) for r in rows] == expected, col)
        for r in rows:
            c = int(r["code"])
            r["families"] = [f for f in "srd" if r["family_" + f] == "1"]
            require(c not in items, c)
            items[c] = r
    require(len(items) == 113, "Incomplete editor dictionary")
    return items


def ui(items):
    loc, selectors, buttons, sprites = {}, [], [], []
    player = "event_target:" + NS + "player"
    idle, edit = NS + "idle = yes", NS + "editable = yes"
    active = NS + "equipment_tab = yes"
    clear = f"set_variable = {{ which = {NS}ui_action value = 0 }} "
    post = " inline_script = " + COMMANDS + "post"
    choose = " inline_script = " + COMMANDS + "choose"

    def ref(key):
        return f"[{player}.{NS}{key}]"

    def label(key, value):
        require(key not in loc, key)
        loc[key] = value
        return NS + key

    def define(key, entries):
        selectors.append(selector(NS + "get_" + key, entries))
        return label(key, ref("get_" + key))

    def match(key, value):
        return f"is_variable_set = {NS}{key} " + eq(key, value)

    def bind(key, show="", enabled="", tip="", action="", *, invert=False):
        condition = f"exists = {player} {player} = {{ {show or 'always = yes'} }}"
        if invert:
            condition = f"NOT = {{ AND = {{ {condition} }} }}"
        allow = f"exists = {player} {player} = {{ {enabled} }}" if enabled else "always = yes"
        text = f"custom_tooltip = {tip}" if tip else ""
        if action:
            text += f" hidden_effect = {{ if = {{ limit = {{ {condition} {allow} }} {player} = {{ {action} }} }} }}"
        buttons.append(f"""{NS}{key} = {{
    potential = {{ {condition} }}
    allow = {{ {allow} }}
    effect = {{ {text} }}
}}""")

    script, ids, gates, details = feedback(items)
    yield f"common/scripted_effects/{NS}feedback.txt", script
    sprites.append(f'\tspriteType = {{ name = "GFX_text_{NS}warning" texturefile = "{WARNING}" }}')

    def choices(key, field, codes, title):
        # Only bind the denials reachable by this cell. The action is still
        # guarded at dispatch in case the live session has changed.
        possible = set().union(*(gates[c] for c in codes))
        reason = define(key + "_denial", [(match(field, ids[k]), NS + "hint_" + k + "_tip")
                                         for k in sorted(possible)])
        tip = define(key + "_tip", [(f"is_variable_set = {NS}{field}",
                                     label(key + "_why", f"${title}$\\n${reason}$")),
                                    ("always = yes", title)])
        return edit + f" NOT = {{ is_variable_set = {NS}{field} }}", tip

    table = {}
    for c, item in sorted(items.items()):
        variants = {"name": [], "icon": []}
        for v in range(int(item["variants"])):
            alias = f"{NS}texture_{c}_{v}"
            texture = item[f"texture{v+1}"]
            sprites.append(f'\tspriteType = {{ name = "GFX_text_{alias}" texturefile = "{texture}" }}')
            variants["icon"].append(label(f"sprite{c}_{v}", f"£{alias}£"))
            variants["name"].append(label(f"label{c}_{v}", "$" + item[f"name{v+1}"] + "$"))
        for field, keys in variants.items():
            table[c, field] = keys[0] if len(keys) == 1 else define(f"{field}_of{c}", [
                (match(f"ui_variant{c}", v), k) for v, k in enumerate(keys)])
    for g, group in enumerate(PROFILE["order"], 1):
        label("expanded" + str(g), f"§H−§!     ${group}$")
        label("folded" + str(g), f"§H+§!     ${group}$")
    for col in "mb":
        starts, heads, odd = reachable(items, col)
        cells = {}
        for y, codes in sorted(odd.items()):
            for field in ("name", "icon"):
                define(f"{field}_{col}{y}", [(match(f"ui_{col}{y}", c), table[c, field]) for c in sorted(codes)])
            if col == "b":
                define(f"tick_b{y}", [(f"is_variable_set = {NS}ui_b_tick{y}", "TRIGGER_PASS")])
            cells[y] = choices(f"card_{col}{y}", f"ui_{col}_stop{y}", codes, NS + f"name_{col}{y}")
        for y in sorted(starts):
            args = f"COL = {col} Y = {y} NEXT = {y+1}"
            bind(f"{col}{y}", f"{active} {NS}pair = {{ {args} }}", *cells[y | 1],
                 clear + f"{NS}pick = {{ {args} }}" + choose)
        for y, groups in sorted(heads.items()):
            keys = []
            for g in sorted(groups):
                group = list(PROFILE["order"])[g-1]
                test = match(f"ui_{col}{y}", -g)
                keys.extend([(test + f" has_country_flag = {NS}ui_fold_{col}_{group}", NS + f"folded{g}"),
                             (test, NS + f"expanded{g}")])
            caption = define(f"head_{col}{y}", keys)
            args = f"COL = {col} Y = {y}"
            bind(f"h{col}{y}", f"{active} {NS}header = {{ {args} }}", idle, caption, f"{NS}fold = {{ {args} }}")

    modules = [c for c, item in items.items() if item["kind"] == "module"]
    for i in ROWS:
        visible = f"{active} {NS}row = {{ I = {i} }}"
        repeat = visible + " " + match(f"ui_repeat{i}", 1)
        title = define(f"row{i}_name_text", [(match(f"d_gear{i}", c), table[c, "name"]) for c in sorted(items)])
        define(f"row{i}_icon_text", [(match(f"d_gear{i}", c), table[c, "icon"]) for c in sorted(items)])
        label(f"v{i}_idx", f"§H{i:02}§!")
        label(f"v{i}_total", ref(f"d_qty{i}"))
        label(f"have{i}", ref(f"ui_have{i}"))
        label(f"due{i}", ref(f"ui_due{i}"))
        for suffix, extra in (("text", ""), ("tip", "_tip")):
            states = [(match(f"ui_why{i}", k), NS + "reason" + str(k) + extra) for k in (0, 19)]
            states.extend((match(f"ui_detail{i}", ids[k]), NS + "hint_" + k + extra) for k in sorted(details))
            states.extend((match(f"ui_why{i}", k), NS + "reason" + str(k) + extra) for k in (4, 21))
            define(f"plan{i}_" + suffix, states)
        line = label(f"skipline{i}", f"${title}$   ·   ${NS}plan{i}_text$\\n")
        define(f"skip{i}", [(match(f"ui_why{i}", 10), line)])
        for field in ("strip", "index", "sprite", "name"):
            bind(f"v{i}_" + field, visible, tip=title if field == "name" else "")
        # The same five cells switch data sources together with the active tab.
        shown = visible
        if i in SLOTS:
            arms = NS + "defense_tab = yes"
            shown = f"OR = {{ AND = {{ {visible} }} AND = {{ {arms} {NS}arm_row = {{ J = {i} }} }} }}"
            for suffix, arm, gear in (("title","title",f"row{i}_name_text"), ("goal","goal",f"v{i}_total"),
                                      ("have","have",f"have{i}"), ("due","due",f"due{i}"),
                                      ("state","result",f"plan{i}_text"), ("tip","result_tip",f"plan{i}_tip")):
                define(f"view{i}_{suffix}", [(match("ui_tab", 1), NS+f"arm{i}_{arm}"), ("always = yes", NS+gear)])
        bind(f"plan{i}_title", shown, tip=NS+f"view{i}_title" if i in SLOTS else title)
        bind(f"plan{i}_counts", shown)
        bind(f"plan{i}_reason", shown, tip=NS + (f"view{i}_tip" if i in SLOTS else f"plan{i}_tip"))
        bind(f"v{i}_count", repeat)
        bind(f"v{i}_minus", repeat, edit, "REMOVE", clear + f"{NS}less = {{ I = {i} }}" + post)
        bind(f"v{i}_plus", repeat, *choices(f"more{i}", f"ui_plus_stop{i}", modules, title),
             clear + f"set_variable = {{ which = {NS}ui_selected value = {NS}d_gear{i} }}" + choose)
        bind(f"v{i}_delete", visible, edit, "DELETE",
             clear + f"set_variable = {{ which = {NS}work_remove value = {i} }}" + post)
        for direction, j in (("up", i-1), ("down", i+1)):
            can_move = edit + f" {NS}row = {{ I = {j} }}" if j in ROWS else "always = no"
            action = clear + f"{NS}move = {{ I = {i} J = {j} }}" + post if j in ROWS else ""
            bind(f"v{i}_" + direction, visible, can_move, NS + direction + "_tip", action)


    bind("preview_heading", tip="BUILD")
    bind("catalog_display")
    bind("catalog_heading", f"exists = event_target:{NS}focus")
    defense_controls(bind, define, label, match, ref, sprites)
    price_controls(bind, define, label, match, ref, sprites)
    for n in SLOTS:
        family, local = divmod(n - 1, 10)
        kind = ("shipclass_starbase", "orbital_ring", "dsc_name")[family]
        label(f"reserve_{n}", f"${NS}reserve_label$ · ${kind}$ · ${NS}slot{local+1}$")
        label(f"reserve_{n}_desc", "$" + NS + "reserve_desc$")
    define("slot_text", [(match("ui_slot", n), label(f"slot{n}", "$" + NS + f"template$   §Y{n:02}§! / 10"))
                         for n in range(1, 11)])
    for arrow, step in (("prev", -1), ("next", 1)):
        bind(arrow, enabled=idle, tip=arrow.upper(),
             action=f"inline_script = {{ script = {COMMANDS}navigate STEP = {step} }}")
    prompt = f"{NS}session = yes " + eq("ui_next", 0, ">")
    bind("confirm", prompt)
    bind("save_switch", prompt, NS + "saveable = yes", "SAVE",
         f"inline_script = {COMMANDS}save if = {{ limit = {{ {eq('ui_action', 0)} }} inline_script = {COMMANDS}switch }} "
         f"else = {{ set_variable = {{ which = {NS}ui_next value = 0 }} }}")
    bind("discard", prompt, tip="SETTINGS_DISCARD", action=f"inline_script = {COMMANDS}switch")
    bind("stay", prompt, tip=NS + "stay_text", action=f"set_variable = {{ which = {NS}ui_next value = 0 }}")
    define("visibility_text", [(match("d_show", 1), "TRIGGER_PASS")])
    bind("visibility", enabled=edit, tip=NS + "visibility_tip",
         action=clear + f"if = {{ limit = {{ {eq('d_show', 1)} }} set_variable = {{ which = {NS}d_show value = 0 }} }} "
         f"else = {{ set_variable = {{ which = {NS}d_show value = 1 }} }} {NS}diff = yes")
    full = tuple(dict.fromkeys((*PRICE_RESOURCES, *RESOURCES)))
    for prefix, group, resources in (("", "gear_", RESOURCES), ("bill_", "bill_", PRICE_RESOURCES),
                                     ("total_", "", full)):
        for stage in ("base", "net"):
            amounts = []
            for resource in resources:
                field = f"v_{group}{stage}_{resource}"
                key = label(f"line_{prefix}{stage}_{resource}", f"£{resource}£ §Y{ref(field)}§!    ")
                rule = f"get_line_{prefix}{stage}_{resource}"
                selectors.append(selector(NS + rule, [(f"is_variable_set = {NS}{field} " + eq(field, 0, ">"), key)]))
                amounts.append(ref(rule))
            days = ref("v_"+group+("base_days" if stage == "base" else "days"))
            time = label(prefix+stage+"_time", "£resource_time£ §Y"+days+"§! $DAYS$")
            if stage == "net":
                invalid = []
                if group != "bill_":
                    invalid.append((match("v_gear_reason", 14), "DASH"))
                if group != "gear_":
                    invalid.append(("is_variable_set = "+NS+"ui_slow_defense", "DASH"))
                time = define(prefix+stage+"_duration", invalid+[("always = yes",time)])
            note = "$"+NS+"partial$  " if prefix else ""
            label(prefix+stage+"_text", note+"$"+NS+stage+"_label$    "+"".join(amounts)+"$"+time+"$")
    define("partial", [(match("v_priced", 0), NS+"incomplete"),
                       ("is_variable_set = "+NS+"ui_stale", NS+"incomplete"),
                       ("is_variable_set = "+NS+"ui_need_titans", NS+"incomplete")])
    define("defense_room", [("is_variable_set = "+NS+"v_free", label("free_slots", "§Y"+ref("v_free")+"§!")),
                            ("always = yes", "DASH")])
    bind("summary", active, tip=NS + "summary_tip")
    bind("defense_summary", NS+"defense_tab = yes", tip=NS+"defense_summary_tip")
    # Only button conditions resolve the live session and its station. Scripted
    # text reads the player's own fields, including revision and reserve checks.
    session = NS + "session = yes"
    outpost = f"event_target:{NS}focus = {{ has_starbase_size = starbase_outpost }}"
    blocking = [
        ("is_variable_set = " + NS + "ui_damaged", "damaged"),
        (NS + "same_revision = no", "stale"), (NS + "unlocked = no", "locked"),
        *((match("ui_registry_error", reason), f"registry_{reason}") for reason in (2,3,5,6,7,8)),
        (match("ui_action", 1), "refused"), (match("ui_action", 3), "limit"),
        (match("ui_action", 4), "cannot_add"), (match("ui_invalid", 4), "order"),
        (match("ui_invalid", 21), "closed"), (match("ui_invalid", 3), "invalid"),
    ]
    on_defense = match("ui_tab", 1) + " "
    blocking.extend([
        *((on_defense + match("ui_defense_error", n), "deny"+str(n)) for n in (3,5,6,22)),
        (on_defense + match("ui_pick_busy", 1), "registry_2_pick"),
        (on_defense + match("ui_pick_busy", 2), "changed_source"),
        (on_defense + eq("ui_rebind", 0, ">"), "pick"),
    ])
    for n in (3, 5, 6, 22):
        label("status_deny"+str(n), "$"+NS+"deny_arm"+str(n)+"$")
    # All status inputs are country fields, including the filtered counts.
    preview = [
        ("is_variable_set = " + NS + "ui_stale", "missing_design"),
        ("is_variable_set = " + NS + "ui_need_titans", "need_titans"),
        ("is_variable_set = " + NS + "v_mismatch", "defense_mismatch"),
        ("is_variable_set = " + NS + "v_short", "defense_short"),
        (on_defense + eq("cat_total", 30, ">"), "overflow"),
        ("is_variable_set = " + NS + "ui_unpriced", "unpriced"),
        ("is_variable_set = " + NS + "ui_skip_gun", "skip_gun"),
        (match("v_gear_reason", 11), "capacity"), (match("v_reason", 14), "speed"),
        (match("v_gear_ok", 0), "requirements"), (eq("ui_skipped", 0, ">"), "skipped"),
        (match("d_dirty", 1), "dirty"), (match("d_n", 0)+" "+match("d_arms", 0), "empty"),
        (on_defense + eq("d_arms", 0, ">"), "arms"),
        (on_defense + match("d_arms", 0), "no_arms"),
        (match("v_base_days", 0), "done"),
    ]
    for name, reasons, fallback in (("status_text", blocking + preview, "ready"),
                                    ("status_outpost_text", blocking, "outpost")):
        define(name, [(test, NS + "status_" + key) for test, key in reasons + [("always = yes", fallback)]])

    def tips(reasons):
        result = []
        for test, key in reasons:
            rule = "get_tip_" + key
            body = "$" + NS + "status_" + key + "$\\n"
            if key == "skipped":
                # Preserve row order while keeping individual localization lines short.
                for start in ROWS[::11]:
                    group = "".join(f"${NS}skip{i}$" for i in range(start, start + 11))
                    body += "$" + label(f"skips{start}", group) + "$"
            line = label("tip_" + key, body)
            selectors.append(selector(NS + rule, [(test, line)]))
            result.append(ref(rule))
        return "".join(result)

    before, after = tips(blocking), tips(preview) + "$" + NS + "visibility_tip$"
    bind("status", f"{session} NOT = {{ {outpost} }}", tip=label("status_tip", before + after))
    bind("status_outpost", f"{session} {outpost}",
         tip=label("status_outpost_tip", before + "$" + NS + "status_outpost$\\n" + after))
    bind("status_lost", session, tip=NS + "status_lost", invert=True)
    yield f"common/button_effects/{NS}controls.txt", "\n\n".join(buttons)
    yield f"common/scripted_loc/{NS}controls.txt", "\n\n".join(selectors)
    yield f"interface/{NS}icons.gfx", "spriteTypes = {\n" + "\n".join(sprites) + "\n}"
    for lang in PROFILE["languages"]:
        lines = [f"l_{lang}:"] + [f' {NS}{key}: "{value}"' for key, value in loc.items()]
        yield f"localisation/{lang}/{NS}controls_l_{lang}.yml", "\n".join(lines)


def reserve_icons():
    """Match vanilla resource filenames and keep the six modifier textures shared."""
    source = ROOT / "Instruments/RBG_SSM/templates/reserve"
    root = "gfx/interface/icons/"
    sprites = ["spriteTypes = {"]

    def sprite(name, path):
        sprites.append(f'\tspriteType = {{ name = "{name}" textureFile = "{path}" }}')

    for suffix, variant in (("", "color"), ("_grey", "grey")):
        data = (source / (variant + ".dds")).read_bytes()
        for n in SLOTS:
            key = f"{NS}reserve_{n}{suffix}"
            # The resource loader reported both icons missing with sprite aliases alone.
            path = f"{root}resources/{key}.dds"
            yield path, data
            for prefix in ("GFX_resource_", "GFX_text_resource_", "GFX_text_"):
                sprite(prefix + key, path)

    marks = ROOT / "Instruments/RBG_SSM/ref_ui/templates/reserve"
    for kind in ("produces", "upkeep", "cost"):
        for op in ("add", "mult"):
            variant = f"{kind}_{op}"
            path = f"{root}modifiers/mod_{NS}reserve_{variant}.dds"
            yield path, (marks / (variant + ".dds")).read_bytes()
            for n in SLOTS:
                name = f"{NS}reserve_{n}"
                sprite(f"GFX_mod_{name}_{variant}", path)
                if variant == "produces_mult":
                    sprite(f"GFX_mod_resource_{name}_mult", path)
                elif variant == "upkeep_mult":
                    sprite(f"GFX_mod_{name}_logistics_mult", path)
    yield f"interface/{NS}reserve.gfx", ("\n".join(sprites) + "\n}\n").encode()


WARNING = f"gfx/interface/icons/{NS}warning.dds"


def warning_icon():
    """Draw an outlined 24 px warning sign in the U font color (BGRA8 DDS)."""
    header = pack("<31I", 124, 0x100f, 24, 24, 96, 0, 0, *([0] * 11), 32, 65, 0, 32,
                  0xff0000, 0xff00, 0xff, 0xff000000, 0x1000, 0, 0, 0, 0)
    pixels = bytearray()
    for y in range(24):
        for x in range(24):
            dx = abs(x - 11.5)
            border = 1 <= y <= 21 and dx <= y / 2 and (dx >= y / 2 - 2 or y >= 20)
            mark = dx < 1 and (8 <= y <= 14 or 16 <= y <= 17)
            pixels.extend((255, 179, 204, 255 if border or mark else 0))
    return b"DDS " + header + pixels


def render_ui():
    items = equipment()
    files = dict(reserve_icons())
    files[WARNING] = warning_icon()
    for name, data in (*addresses(items), *registry_bindings(), *defense_bindings(), *price_bindings(),
                       *quote_bindings(items), *menu_bindings(), *order_bindings(items), *ui(items)):
        loc = name.endswith(".yml")
        text = ("" if loc else "# Generated by Instruments/RBG_SSM/ref_ui/editor_ui.py.\n") + data.strip() + "\n"
        if name.endswith(".txt"):
            parse_text(text, SYNTAX, name, role="template")
        files[name] = text.encode("utf-8-sig" if loc else "utf-8")
    return files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["trial", "check", "update"])
    args = parser.parse_args()
    work = ROOT / "TMP/RBG_SSM_4K_REF/editor_ui" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    files = render_ui()
    changed = [k for k,v in files.items() if not (MOD / k).is_file() or (MOD / k).read_bytes() != v]
    if args.mode != "check":
        root = work / "trial" if args.mode == "trial" else MOD
        require(not any(p.is_file() for p in root.rglob("*probe*")), "Cannot update bindings inside the test bench")
        for name in (files if args.mode == "trial" else changed):
            path = root / name
            require(path.resolve().is_relative_to(root.resolve()), name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(files[name])
    dump(work / "report.json", dict(mode=args.mode, changed=changed,
                                    outputs={k:sha256(v).hexdigest() for k,v in files.items()}))
    print(work, len(files), "files,", len(changed), "differences")
    require(args.mode != "check" or not changed, str(changed))


if __name__ == "__main__":
    main()

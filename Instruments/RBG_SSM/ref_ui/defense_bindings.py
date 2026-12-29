"""Defense addresses for the two ordered columns and shared template rows."""

from dictionary import NS, RULES, link
from editor_bindings import shared_template
from registry_bindings import SLOTS

KINDS = (1, 8)
KEYS = range(1, 61)


def defense_bindings():
    lines = []

    def batch(name, *actions):
        lines.append(shared_template(name))
        for group in actions:
            lines.extend("\t" + NS + entry for entry in group)
        lines.append("}")

    lines.append(shared_template("defense_levels"))
    for family in RULES["levels"].values():
        for hull in family:
            lines.append("\t" + link("levels/" + hull, NS + "defense_level").rstrip())
    lines.append("}")
    batch("forget_captions", (f"release_caption = {{ H = {h} }}" for h in KEYS))
    batch("block_conflicts", (f"mark_conflict = {{ H = {h} }}" for h in KEYS))
    batch("inspect_defense", (f"mark_card = {{ K = {k} }}" for k in SLOTS),
          (f"inspect_source = {{ R = {k} }}" for k in SLOTS),
          (f"identity = {{ H = {r} SOURCE = r{r} }}" for r in SLOTS),
          (f"identity = {{ H = {30+k} SOURCE = cat{k} }}" for k in SLOTS))
    batch("draw_defense", ["start_defense = yes"],
          (f"read_arm = {{ J = {j} }}" for j in SLOTS),
          (f"bill_line = {{ H = {h} }}" for h in KEYS),
          ["finish_bill = yes"],
          (f"read_card = {{ B = {b} P = {p} }}" for b in KINDS for p in SLOTS))
    batch("remove_arm", (f"shift_arm = {{ J = {j} NEXT = {j+1} }}" for j in SLOTS[:-1]),
          [f"index_address = {{ OP = drop_arm AT = {NS}d_arms }}"])
    yield f"common/scripted_effects/{NS}defense_bindings.txt", "\n".join(lines)


def defense_controls(bind, define, label, match, ref, sprites):
    """Bind a click to a position or a draft row, never a displayed name."""
    tab, gear = NS+"defense_tab = yes", NS+"equipment_tab = yes"
    pick, idle, edit = NS+"picking = yes", NS+"idle = yes", NS+"editable = yes"
    normal = edit + " " + NS + "picking = no"
    check = "inline_script = " + NS + "commands/defense_check"
    post = " inline_script = " + NS + "commands/defense_post"
    back = NS+"stop_picking = yes"

    def has(field):
        return f"is_variable_set = {NS}{field}"

    def absent(field):
        return "NOT = { " + has(field) + " }"

    def put(field, value):
        return f"set_variable = {{ which = {NS}{field} value = {value} }}"

    def text(key):
        return "$" + NS + key + "$"

    for name, active, on, off, index in (
            ("equipment", gear, NS+"equipment_text", NS+"gear_inactive", 0),
            ("defense", tab, NS+"arms_active", "DEFENSE", 1)):
        define(name+"_tab_text", [(active, on), ("always = yes", off)])
        go = back + " " + put("ui_tab", index)
        bind(name, enabled=idle, tip=off, action=go + (" "+check if index else ""))
    bind("gear_only", gear)
    bind("arms_only", tab)
    bind("pick_back", tab+" "+pick, idle, "BACK", back + " clear_variable = " + NS + "ui_defense_error " + NS + "draw_defense = yes clear_variables = " + NS + "work_")
    # Dynamic selectors only read country variables. A missing display name
    # falls back to the type, separate from the design's identity.
    for h in KEYS:
        label(f"caption{h}", f"[event_target:{NS}caption{h}.GetName]")
        define(f"identity{h}", [(has(f"ui_project{h}_named"), NS+f"caption{h}"),
                               (match(f"ui_original_kind{h}", 1), "military_station_small"),
                               (match(f"ui_original_kind{h}", 8), "ion_cannon"),
                               ("always = yes", "SHIP_DESIGN")])

    def identity(key, field):
        return define(key, [(match(field, h), NS+f"identity{h}") for h in KEYS])

    identity("price_design", "ui_price")

    def price_button(name, shown, field, stale):
        tip = define(name+"_price_tip", [(stale, NS+"arm_reason8_tip"), ("always = yes", NS+"price_tip")])
        # Keep the original H across revalidation. A catalog position alone is not an identity.
        action = (put("ui_expected", NS+field) + " " + check + " " + NS+"panel_read = yes "+NS+"open_price = yes")
        bind(name+"_price", shown, idle+" NOT = { "+stale+" }", tip, action)

    # Inline icons default to frame 1 even with a sprite alias. Select the
    # one-based frame in the text token, as in the game's fleet status label.
    icon = NS + "defense_class"
    sprites.append(f'\tspriteType = {{ name = "GFX_text_{icon}" '
                   'texturefile = "gfx/interface/icons/ship_classes_medium.dds" noOfFrames = 70 }')
    frames = {1: 27, 8: 26}
    for b in KINDS:
        label(f"kind{b}_icon", f"£{icon}|{frames[b]}£")
        define(f"caption_kind{b}", [(pick + " " + match("ui_pick_kind", b), NS+f"replace_kind{b}"),
                                   ("always = yes", NS+f"list_kind{b}")])
        for p in SLOTS:
            name = f"card_{b}_{p}"
            field = "ui_" + name
            stop = field + "_stop"
            shown = tab + " " + has(field)
            identity(name+"_title", field)
            define(name+"_symbol", [(pick, NS+"link_symbol"), ("always = yes", NS+"plus")])
            define(name+"_state", [(match(stop,n), NS+f"deny_arm{n}") for n in (2,3,5,6,22)]
                   + [(pick, NS+"replace_here"), (has(field+"_selected"), NS+"add_another"),
                      ("always = yes", NS+"add_project")])
            tip = label(name+"_tip", text(name+"_title")+"\\n"+text(name+"_state"))
            action = put("ui_expected", NS+field) + " " + check + f" {NS}select_arm = {{ B = {b} P = {p} }}" + post
            bind(name, shown, edit+" "+absent(stop), tip, action)
            price_button(name, shown, field, "AND = { "+match(stop,6)+" }")
    for j in SLOTS:
        name = f"arm{j}"
        row = f"ui_arm_{j}_"
        shown = tab + f" {NS}arm_row = {{ J = {j} }}"
        stale = absent(row+"live")
        title = identity(name+"_title", f"d_key{j}")
        label(name+"_goal", ref(f"d_goal{j}"))
        for col in ("have","due"):
            result = f"v_{col}_d{j}"
            define(name+"_"+col, [(has(result), label(name+"_"+col+"_value", ref(result))),
                                 ("always = yes", "DASH")])
        define(name+"_icon", [(match(row+"kind", b), NS+f"kind{b}_icon") for b in KINDS])
        label(name+"_obsolete", text(name+"_title")+"\\n"+text("obsolete")+"   ·   "+text("uses")+" "+ref(row+"uses"))
        label(name+"_expired", text(name+"_title")+"\\n"+text("expired"))
        define(name+"_description", [(has(row+"live"), title), (has(row+"uses"), NS+name+"_obsolete"),
                                     ("always = yes", NS+name+"_expired")])
        for suffix in ("", "_tip"):
            define(name+"_result"+suffix, [(match(f"v_why_d{j}", n), NS+prefix+str(n)+suffix)
                   for n, prefix in [(0,"reason"),(19,"reason"),(8,"arm_reason"),(9,"arm_reason"),
                                     (10,"arm_reason"),(21,"arm_reason")]])
        bind(name+"_face", shown, tip=NS+name+"_description")
        bind(name+"_minus", shown, normal, "REMOVE", check+f" {NS}reduce_arm = {{ J = {j} }}"+post)
        bind(name+"_plus", shown, normal+" "+has(row+"live"),
             define(name+"_more", [(stale, NS+"arm_reason8_tip"), ("always = yes", NS+"add_another")]),
             check+f" {NS}increase_arm = {{ N = {j} }}"+post)
        bind(name+"_delete", shown, normal, "DELETE", check+" "+put("work_delete", j)+post)
        price_button(name, shown, f"d_key{j}", stale)
        bind(name+"_rebind", shown+" "+stale+" "+has(row+"uses"), normal+" "+match(row+"busy", 0),
             define(name+"_rebind_tip", [(match(row+"busy", 1), NS+"deny_arm2"), ("always = yes", NS+"rebind_tip")]),
             f"{NS}begin_rebind = {{ J = {j} }} "+check)

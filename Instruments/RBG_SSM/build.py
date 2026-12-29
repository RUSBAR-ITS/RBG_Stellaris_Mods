"""Build the command-tab controls, matching effects and shared text lookups."""
import re
from collections import Counter

import orders
import families
import equipment
import records
import reserve as ledger
import panel
import defense
import platform_price
import station
from equipment import catalog_4k, RESOURCES
from records import LENGTH, VISIBLE, check, indexed_operations, branch
from sources import (trial_path, ESS_4K, HERE, MOD, MOD_4K, WORK, WORK_4K, catalog, ess_window_parts,
                     window_parts)

P = "rbg_ssm_"
OPEN = "has_country_flag = rbg_ssm_open"
EDIT = "rbg_ssm_editable = yes"
TYPE = "rbg_ssm_typing = yes"
LIST = "rbg_ssm_catalog = yes"
ASK = "is_variable_set = rbg_ssm_pending"
ROOM = "rbg_ssm_room = yes"
DARK, TILE, CLEAR = "GFX_button_dark", "GFX_tiles_frame", "GFX_invisible"
CAPS = "has_country_flag = rbg_ssm_upper"
LATIN = "has_country_flag = rbg_ssm_latin"


def neg(test):
    return "NOT = { " + test + " }"


def flag_toggle(flag):
    return (f"if = {{ limit = {{ has_country_flag = {flag} }} remove_country_flag = {flag} }} "
            f"else = {{ set_country_flag = {flag} }}")


class Editor:
    def __init__(self, four_k=False, reserve=True, soviet=True, stations=False):
        self.stations = four_k and stations
        self.ids = families.IDS if self.stations else orders.SLOT_IDS
        self.reserve = four_k and reserve
        self.reserved = (self.ids if self.stations else ledger.SLOTS) if self.reserve else ()
        self.soviet = four_k and soviet
        self.four_k = four_k
        self.height = 1080 if four_k else 602
        self.gui = []
        self.buttons = {}
        self.row_effects = {}
        self.texts = []
        self.loc = {}

    def px(self, value):
        return round(value * ESS_4K["scale"]) if self.four_k else value

    def request(self, action):
        if self.four_k:
            return (f"set_variable = {{ which = rbg_ssm_pending value = {action} }} "
                    "if = { limit = { NOT = { has_country_flag = rbg_ssm_dirty } } "
                    "rbg_ssm_navigate = yes }")
        return f"rbg_ssm_request = {{ ACTION = {action} }}"

    def button(self, ident, x, y, w, h, text="", action="", show=EDIT, allow="", *,
               gfx=DARK, tip="", hotkey="", left=False, font="cg_16b", scale=None,
               transparent=False, multiline=False, guard="", row=None, delta=None):
        key = P + ident
        if key in self.buttons:
            raise ValueError("Duplicate button " + key)
        gate = "rbg_ssm_target = yes"
        launcher = ident in ("launch", "launch_ring", "launch_deep")
        if self.stations and launcher and ident != "launch":
            gate = orders.PREFIX+ident.removeprefix("launch_")+"_selected = yes"
        if self.four_k and not launcher:
            gate = "from = { rbg_ssm_4k_session = yes }"
        permit = gate if action else "always = yes"
        if allow:
            permit += " from = { " + allow + " }"
        if guard:
            permit += " from = { " + guard.replace("$ROW$", str(row)) + " }"
        writing = self.reserve and action and not launcher and ident not in (
            "launch", "previous", "next", "new", "discard", "stay",
            "4k_df_equipment", "4k_df_defense", "4k_df_recalculate")
        if writing:
            permit += " from = { rbg_ssm_4k_writable = yes }"
        effects = f"custom_tooltip = {tip} " if tip else ""
        if action:
            body = "from = { " + action + " }"
            if self.four_k:
                if launcher:
                    body += " rbg_ssm_4k_preview = yes from = { country_event = { id = rbg_ssm_4k.2 } }"
                    if self.stations:
                        body = "if = { limit = { "+gate+" from = { NOT = { "+OPEN+" } } } "+body+" }"
                else:
                    # The engine can inspect button effects without a valid session during window setup.
                    refresh = " rbg_ssm_4k_quote = yes" if ident == "save_switch" else ""
                    if ident == "4k_df_recalculate":
                        refresh = " rbg_ssm_4k_quote = yes"
                    if self.stations and ident.startswith(("catalog_", "v")):
                        # The defense targets, their tab totals and their unrounded work are unchanged.
                        refresh += " owner = { rbg_ssm_4k_df_retotal = yes }"
                    else:
                        refresh += " rbg_ssm_4k_df_draft = yes"
                    capture = "" if ident.startswith("4k_df_") else "rbg_ssm_4k_capture = yes"
                    if self.stations and ident == "4k_df_recalculate":
                        capture = "if = { limit = { is_orbital_ring = yes } rbg_ssm_4k_capture = yes }"
                    body += " event_target:rbg_ssm_4k_focus? = { "+capture+refresh+" }"
                    if writing:
                        body = "if = { limit = { from = { rbg_ssm_4k_unlocked = yes } } "+body+" }"
                    limit = gate + (" from = { " + guard + " }" if guard else "")
                    body = "if = { limit = { " + limit + " } " + body + " }"
            if row is not None:
                if self.stations:
                    group = "defense" if ident.startswith("4k_df_") else "gear"
                    op = "move" if delta is not None else ident.rsplit("_", 1)[1]
                    name = f"row_{group}_{op}"
                    if self.row_effects.setdefault(name, body) != body:
                        raise ValueError("Inconsistent row action: " + name)
                    args = f"ROW = {row}" + (f" DELTA = {delta}" if delta is not None else "")
                    body = orders.PREFIX + name + " = { " + args + " }"
                else:
                    body = body.replace("$ROW$", str(row)).replace("$DELTA$", str(delta))
            effects += "hidden_effect = { " + body + " } "
        self.buttons[key] = (f"from = {{ {show} }} {gate}", permit, effects)
        if self.four_k:
            x, y, w, h = map(self.px, (x, y, w, h))
            font = ESS_4K["fonts"][font]
        props = [f'name = "{key}"', f'position = {{ x = {x} y = {y} }}']
        if scale:
            props.extend([f'spriteType = "{gfx}"', f"scale = {scale}"])
        else:
            props.extend([f'quadTextureSprite = "{gfx}"', f"size = {{ x = {w} y = {h} }}"])
        if text:
            props.extend([f'buttonText = "{text}"', f'buttonFont = "{font}"'])
        if left:
            props.append("format = left")
        if multiline:
            props.extend(["multiline = yes", "vertical_alignment = center"])
        if transparent:
            if action or tip:
                raise ValueError("Interactive control cannot pass mouse input through: " + key)
            props.append("alwaysTransparent = yes")
        if hotkey:
            props.append(f'shortcut = "{hotkey}"')
        if action:
            props.append('clicksound = "interface"')
        props.append(f'effect = "{key}"')
        self.gui.append("effectButtonType = {\n\t" + "\n\t".join(props) + "\n}")

    def render_buttons(self, write):
        shared = {}
        if self.stations:
            write("common/scripted_effects/rbg_ssm_4k_buttons.txt", orders.HEADER + "\n\n".join(
                orders.define(name, [body]) for name, body in self.row_effects.items()) + "\n")
        if self.four_k:
            counts = Counter(body for show, allow, _ in self.buttons.values() for body in (show, allow))
            triggers = []
            for body, count in counts.items():
                if count < 2:
                    continue
                name = "button_"+str(len(shared)+1)
                trigger = orders.define(name, [body])
                call = orders.PREFIX+name+" = yes"
                overhead = len((trigger+"\n\n\toptimize_memory\n").encode())
                if overhead + count*len(call) < count*len(body.encode()):
                    triggers.append(trigger)
                    shared[body] = call
            write("common/scripted_triggers/rbg_ssm_4k_buttons.txt",
                  orders.HEADER+"\n\n".join(triggers)+"\n")
        rows = []
        for key, (show, allow, effects) in self.buttons.items():
            rows.append(f"{key} = {{\n\tpotential = {{ {shared.get(show, show)} }}\n"
                        f"\tallow = {{ {shared.get(allow, allow)} }}\n\teffect = {{ {effects}}}\n}}")
        write("common/button_effects/rbg_ssm_editor.txt", "\n\n".join(rows)+"\n")

    def label(self, ident, x, y, w, h, text, show=OPEN, **opts):
        self.button(ident, x, y, w, h, text, show=show, gfx=opts.pop("gfx", CLEAR), **opts)

    def define(self, name, pairs, default="BLANK_STRING"):
        lines = ["defined_text = {", f"\tname = {P}{name}", "\trandom = no"]
        lines.extend(f"\ttext = {{ trigger = {{ {cond} }} localization_key = {loc} }}"
                     for cond, loc in pairs)
        lines.extend([f"\ttext = {{ localization_key = {default} }}", "}"])
        self.texts.append("\n".join(lines))

    def dynamic(self, name, value):
        self.loc[P + name] = value
        return P + name

    def header(self):
        b = self.button
        if self.stations:
            families.header(self)
        elif self.four_k:
            self.label("station", 240, 6, 320, 32, P+"station_name", transparent=True)
        else:
            self.label("backdrop", 0, 0, 660, self.height, "", gfx="GFX_plain_bg_tile")
            self.label("title", 14, 5, 334, 33, P+"heading", left=True, font="malgun_goth_24")
            self.label("station", 353, 6, 254, 32, P+"station_name")
            b("close", 615, 6, 30, 30, action="rbg_ssm_finish = yes", show=OPEN,
              gfx="GFX_close_square", scale=1, tip="CLOSE")
        b("previous", 13, 42, 32, 30, P+"left", self.request(1),
          allow=check("slot", ">", 1), tip="PREV")
        self.define("number", [(check("slot", "=", n), self.dynamic(f"num_{n}", f"{n:02}"))
                               for n in range(1, 11)])
        number_x, number_w, next_x = (47, 62, 111) if self.four_k else (46, 82, 130)
        self.label("number", number_x, 42, number_w, 30, P+"record")
        b("next", next_x, 42, 32, 30, P+"right", self.request(2),
          allow=check("count", ">", P+"slot") if self.four_k else check("slot", "<", P+"count"),
          tip="NEXT")
        if self.four_k:
            self.orders_header()
            return
        self.label("input_title", 175, 42, 182, 30, P+"name_label", left=True)
        self.label("length", 369, 42, 142, 30, P+"length_text", TYPE)
        b("new", 521, 41, 126, 31, P+"create", self.request(3),
          allow=check("count", "<", 10))
        self.define("default", [(check("d_len", "=", 0), P+"unnamed")])
        name = self.dynamic("name_value", "[This.Owner.rbg_ssm_default]" + "".join(
            f"[This.Owner.rbg_ssm_g{i}]" for i in range(1, LENGTH+1)))
        start = "set_country_flag = rbg_ssm_keyboard"
        b("name", 13, 77, 486, 32, name, start, tip="RENAME", gfx="GFX_tiles_frame_button")
        b("rename", 503, 77, 144, 32, "RENAME", start, LIST)
        b("done", 503, 77, 144, 32, "DONE", "remove_country_flag = rbg_ssm_keyboard",
          TYPE, hotkey="CTRL+RETURN")

    def orders_header(self):
        self.button("new", 254, 42, 92, 30, P+"create", self.request(3),
                    allow=check("count", "<", 10))
        self.label("4k_identity", 151, 42, 98, 30, P+"4k_title", EDIT, left=True)
        defense.header(self)
        self.label("4k_status", 561, 6, 190, 30, P+"4k_status_text", EDIT, left=True,
                   transparent=True, font="font_text_14")
        counts = [("rbg_ssm_4k_unlocked = no", P+"4k_locked")] if self.reserve else []
        for slot in orders.SLOT_IDS:
            n = f"{slot:02}"
            active = check("slot", "=", slot)
            counts.extend([(active+" "+check("4k_matches_"+n, ">", 1), P+"4k_duplicates_"+n),
                           (active+" "+check("4k_matches_"+n, "=", 0), P+"4k_missing")])
        self.define("4k_status_value", counts)

    def catalogs(self, icons):
        if self.four_k:
            return panel.catalogs(self, self.items)
        for side, title in enumerate(("STARBASE_MODULES", "STARBASE_BUILDINGS")):
            x = 12 + 322 * side
            self.label("catalog_"+str(side), x, 117, 314, 165, "", LIST, gfx=TILE)
            self.label("heading_"+str(side), x+9, 119, 288, 31, title, LIST, left=True)
            start = len(self.gui)
            for i, name in enumerate(list(icons)[side*3:side*3+3]):
                code, y = side*3 + i + 1, i*43
                self.label("icon_"+name, 8, y, 36, 36, "", LIST, gfx=icons[name], scale=0.62)
                self.label("label_"+name, 51, y, 207, 36, "sm_"+name, LIST, left=True)
                append = f"rbg_ssm_append = {{ CODE = {code} }}"
                if code <= 3:
                    self.button("add_"+name, 260, y+2, 34, 32, P+"plus", append, LIST, ROOM)
                else:
                    empty = check(f"d_qty{code}", "=", 0)
                    self.button("add_"+name, 260, y+2, 34, 32, "", append, LIST+" "+empty,
                                ROOM, tip="sm_"+name, gfx="GFX_tiles_frame_button")
                    self.button("uncheck_"+name, 260, y+2, 34, 32, P+"checked",
                                f"rbg_ssm_remove = {{ INDEX = rbg_ssm_d_last{code} }}",
                                LIST+" "+neg(empty), tip="REMOVE", gfx="GFX_tiles_frame_button")
            rows = "\n".join(self.gui[start:]).replace("\n", "\n\t")
            bg = (f'background = {{ name = "rbg_ssm_4k_scroll_{side}" '
                  'spriteType = "GFX_invisible" alwaysTransparent = yes }\n\t') if self.four_k else ""
            self.gui[start:] = [f'''containerWindowType = {{
	name = "rbg_ssm_catalog_rows_{side}"
	position = {{ x = {self.px(x)} y = {self.px(150)} }}
	size = {{ width = {self.px(310)} height = {self.px(129)} }}
	{bg}verticalScrollbar = "right_vertical_slider"
	{rows}
}}''']

    def table(self, icons):
        if self.four_k:
            panel.composition(self, self.items)
        else:
            self.label("summary", 12, 290, 636, 33, P+"summary_text", gfx=TILE)
            for name, x, width in (("index", 12, 35), ("component", 57, 191), ("slot", 259, 121),
                                   ("quantity", 384, 109), ("order", 495, 106)):
                self.label("column_"+name, x, 324, width, 26, P+"head_"+name, font="font_text_14")
            self.standard_table(icons)
        self.footer()

    def standard_table(self, icons):
        for j in range(1, VISIBLE + 1):
            y = 352 + (j-1)*38
            rid = f"v{j}_"
            active = EDIT+" "+check(f"d_v{j}", ">", 0)
            repeated = active+" "+check(f"d_v{j}", "<=", 3)
            at = f"rbg_ssm_d_at{j}"
            self.label(rid+"strip", 12, y, 597, 37, "", active, gfx=TILE)
            self.label(rid+"index", 13, y+2, 34, 33,
                       self.dynamic(rid+"idx", f"[This.Owner.{at}]"), active)
            for code, (name, sprite) in enumerate(icons.items(), 1):
                show = EDIT+" "+check(f"d_v{j}", "=", code)
                self.label(rid+name, 48, y+2, 32, 32, "", show, gfx=sprite, scale=0.55)
            self.define(rid+"item", [(check(f"d_v{j}", "=", code), "sm_"+name)
                                     for code, name in enumerate(icons, 1)])
            self.label(rid+"name", 86, y+2, 173, 33,
                       self.dynamic(rid+"label", f"[This.Owner.rbg_ssm_v{j}_item]"),
                       active, left=True, font="font_text_14")
            self.define(rid+"kind", [(check(f"d_v{j}", "<=", 3), P+"module")], "BUILDING")
            position = f"[This.Owner.rbg_ssm_v{j}_kind] [This.Owner.rbg_ssm_d_pos{j}]"
            minus = f"rbg_ssm_remove = {{ INDEX = rbg_ssm_d_tail{j} }}"
            self.label(rid+"slot", 259, y+2, 124, 33, self.dynamic(rid+"pos", position),
                       active, font="font_text_14")
            self.button(rid+"minus", 385, y+4, 30, 29, P+"minus", minus, repeated,
                        tip=P+"remove_last")
            self.label(rid+"count", 416, y+2, 41, 33, self.dynamic(
                rid+"total", f"§G[This.Owner.rbg_ssm_d_total{j}]§!"), repeated)
            self.button(rid+"plus", 458, y+4, 30, 29, P+"plus",
                        f"rbg_ssm_append = {{ CODE = rbg_ssm_d_v{j} }}", repeated, ROOM)
            for name, delta, x, bound in (("up", -1, 505, check(f"d_at{j}", ">", 1)),
                                          ("down", 1, 538, check(f"d_at{j}", "<", P+"d_n"))):
                self.button(rid+name, x, y+4, 28, 28,
                            action=f"rbg_ssm_move = {{ INDEX = {at} DELTA = {delta} }}",
                            show=active, allow=bound, gfx="GFX_button_"+name, scale=1)
            self.button(rid+"delete", 572, y+4, 30, 29, P+"cross",
                        f"rbg_ssm_remove = {{ INDEX = {at} }}", active, tip="REMOVE")
        for name, step, y in (("page_up", -5, 352), ("scroll_up", -1, 391),
                              ("scroll_down", 1, 467), ("page_down", 5, 506)):
            bound = check("d_top", ">", 1) if step < 0 else check("d_top", "<", P+"d_end")
            self.button(name, 614, y, 33, 34, P+name+"_text",
                        f"rbg_ssm_scroll = {{ STEP = {step} }}", allow=bound)
        self.label("empty", 25, 403, 568, 64, P+"empty_text", EDIT+" "+check("d_n", "=", 0))

    def footer(self):
        if self.four_k:
            panel.preview(self, self.items)
            defense.summary(self)
            eligible = EDIT
            on = "is_variable_set = rbg_ssm_d_show"
            for key, text, condition in (("show", "", neg(on)), ("hide", P+"checked", on)):
                self.button("4k_"+key, 13, 1024, 31, 31, text, "rbg_ssm_4k_toggle = yes",
                            eligible+" "+condition, gfx="GFX_tiles_frame_button", tip=P+"4k_visibility_tip")
            self.label("4k_visibility", 49, 1022, 380, 35, P+"4k_visible_text", eligible,
                       left=True, font="font_text_14", tip=P+"4k_visibility_tip")
        else:
            self.label("draft", 15, 552, 225, 35, P+"draft_label", EDIT, left=True)
            self.button("save", 328, 551, 153, 36, "SAVE", "rbg_ssm_commit = yes rbg_ssm_finish = yes")
            self.button("cancel", 489, 551, 158, 36, "CANCEL", "rbg_ssm_finish = yes")
        pending = OPEN+" "+ASK
        # Center the prompt and the three choices as a single block in the standalone window.
        x, y = (120, (self.height-112)//2) if self.four_k else (50, 371)
        self.label("confirm", x-21 if self.four_k else 28, y, 602, 64, P+"unsaved", pending)
        self.button("save_switch", x, y+76, 178, 36, "SAVE",
                    "rbg_ssm_commit = yes rbg_ssm_navigate = yes", pending,
                    guard="rbg_ssm_4k_valid_gear = yes" if self.four_k else "")
        self.button("discard", x+191, y+76, 178, 36, "SETTINGS_DISCARD", "rbg_ssm_navigate = yes", pending)
        self.button("stay", x+382, y+76, 178, 36, P+"stay_text",
                    "clear_variable = rbg_ssm_pending", pending)

    def keyboard(self):
        # Physical QWERTY positions, with seven more Cyrillic letters on screen.
        rows = [
            (" qwertyuiop  ", [1105,1081,1094,1091,1082,1077,1085,1075,1096,1097,1079,1093,1098]),
            ("asdfghjkl  ", [1092,1099,1074,1072,1087,1088,1086,1083,1076,1078,1101]),
            ("zxcvbnm  ", [1103,1095,1089,1084,1080,1090,1100,1073,1102]),
        ]
        letters = {32}
        self.label("keys_frame", 12, 117, 636, 165, "", TYPE, gfx=TILE)
        limit = check("d_len", "<", LENGTH)
        def key(code, x, y, hotkey, show):
            letters.add(code)
            self.button(f"key_{code}", x, y, 44, 33, P+f"u{code}",
                        f"rbg_ssm_type = {{ CHAR = {code} }}", show, limit, hotkey=hotkey)
        for i, digit in enumerate("1234567890"):
            key(ord(digit), 19+i*48, 122, "CTRL+"+digit, TYPE)
        self.button("backspace", 499, 122, 140, 33, P+"backspace_text", "rbg_ssm_erase = yes",
                    TYPE, check("d_len", ">", 0), hotkey="CTRL+BACKSPACE")
        for row, (en, ru) in enumerate(rows):
            for col, (letter, code) in enumerate(zip(en, ru, strict=True)):
                hotkey = "CTRL+"+letter.upper() if letter != " " else ""
                for latin, char in ((False, chr(code)), (True, letter)):
                    if char == " ":
                        continue
                    for upper in (False, True):
                        show = " ".join([TYPE, LATIN if latin else neg(LATIN), CAPS if upper else neg(CAPS)])
                        key(ord(char.upper() if upper else char), 19+col*48, 162+40*row, hotkey, show)
        self.button("language", 548, 202, 91, 33, P+"language_text",
                    flag_toggle(P+"latin"), TYPE)
        self.button("case", 452, 242, 89, 33, P+"case_text", flag_toggle(P+"upper"), TYPE)
        self.button("space", 548, 242, 91, 33, P+"space_text",
                    "rbg_ssm_type = { CHAR = 32 }", TYPE, limit, hotkey="CTRL+SPACE")
        for code in sorted(letters):
            self.dynamic(f"u{code}", chr(code))
        for i in range(1, LENGTH+1):
            self.define(f"g{i}", [(check("d_len", "<", i), "BLANK_STRING")] + [
                (f"is_variable_set = rbg_ssm_d_c{i} " + check(f"d_c{i}", "=", code), P+f"u{code}")
                for code in sorted(letters)])

    def build(self, out):
        if self.four_k:
            if self.stations:
                self.catalogs_by_type = equipment.station_catalogs()
                self.items = sorted({d.code:d for group in self.catalogs_by_type.values()
                                     for d in group}.values(), key=lambda d:d.code)
                self.levels = defense.additional_levels()
                self.max_rows = max(map(len, self.catalogs_by_type.values()))
                families.labels(self)
            else:
                self.items = catalog_4k()
                self.max_rows = len(self.items)
            self.catalog_limit, self.row_limit = panel.row_limits(self, self.items)
            icons = {d.name: d.variants[0][1] for d in self.items}
        else:
            icons = catalog()
        if tuple(icons)[:6] != ("shipyard", "anchorage", "trading_hub", "fleet_academy",
                            "crew_quarters", "hydroponics_bay"):
            raise ValueError("Unexpected order for stored component codes")
        entry = (520, 4, 130, 30) if self.four_k else (146, 3, 116, 30)
        launch, deep = "", ""
        for i, ident in enumerate(("launch", "launch_ring", "launch_deep") if self.stations else ("launch",)):
            select = records.assign("4k_family", i)+" " if self.stations else ""
            self.button(ident, *entry, P+"templates", select+"rbg_ssm_start = yes", neg(OPEN),
                        allow=neg(OPEN) if self.four_k else "")
            if ident == "launch_deep":
                deep = self.gui.pop()
            else:
                launch += self.gui.pop()+"\n"
        launch = launch.rstrip()
        self.header()
        self.catalogs(icons)
        self.table(icons)
        if not self.four_k:
            self.keyboard()
        def indent(s, n):
            return "".join("\t"*n + line + "\n" for line in s.splitlines())
        if self.four_k:
            host, rest = ess_window_parts(indent(deep, 4) if deep else "")
            gui = host + indent(launch, 4) + rest
        else:
            host, middle, rest = window_parts()
            position = """	if_scaled_resolution = {
		max_height = 800
		position = { x = 562 y = -32 }
	}
	if_scaled_resolution = {
		min_height = 801
		position = { x = 562 y = -223 }
	}
"""
            window = ('containerWindowType = {\n\tname = "rbg_ssm_panel"\n'
                     f'\tsize = {{ width = {self.px(660)} height = {self.px(self.height)} }}\n'
                     '\tclipping = no\n' + position + indent("\n".join(self.gui), 1) + "}")
            gui = host + indent(launch, 4) + middle + indent(window, 3) + rest
        def write(file, contents, encoding="utf-8"):
            if self.four_k and file.startswith(("common/scripted_effects/", "common/scripted_triggers/")):
                # Stellaris 99_advanced_documentation.txt: share repeated effect and trigger templates.
                contents = re.sub(r"^(rbg_ssm_\w+ = \{\n)", r"\1\toptimize_memory\n", contents, flags=re.M)
            f = out / file
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(contents, encoding=encoding, newline="\n")
        write(ESS_4K["output"] if self.four_k else "interface/starbase_view.gui", gui)
        if self.four_k:
            template = (HERE / "templates/editor_window.gui").read_text(encoding="utf-8")
            write("interface/rbg_ssm_4k_editor.gui", template.replace("@CONTROLS@\n", indent("\n".join(self.gui), 2)))
            panel.assets(self, self.items, write)
            station.build(out, write)
            orders.generate(self, write, self.items)
            defense.generate(write, self.items, self.levels if self.stations else None)
            platform_price.generate(write, self.soviet, self.reserve)
            if self.reserve:
                ledger.generate(out, write, self.stations)
            for n in self.ids:
                number = f"{n:02}"
                hull = "$rbg_ssm_template_"+number+"$"
                self.dynamic("4k_order_"+number, hull)
                self.dynamic("4k_speed_"+number, hull+" — $DAYS$")
                self.loc[f"mod_shipsize_rbg_ssm_template_{number}_build_speed_mult"] = hull+" — $DAYS$"
                for res in defense.order_resources(self.items):
                    self.dynamic(f"4k_cost_{number}_{res}", hull+" — $"+res+"$")
                    self.loc[f"mod_rbg_ssm_4k_order_{number}_{res}_cost_add"] = hull+" — $"+res+"$"
        if self.four_k and out != MOD_4K:
            for rel in ("descriptor.mod", "common/scripted_effects/rbg_ssm_editor.txt",
                        "common/scripted_triggers/rbg_ssm_editor.txt",
                        "common/scripted_effects/rbg_ssm_4k_orders.txt",
                        "common/scripted_triggers/rbg_ssm_4k_orders.txt",
                        "common/on_actions/rbg_ssm_4k_orders.txt",
                        "events/rbg_ssm_4k_editor.txt",
                        "localisation/english/rbg_ssm_l_english.yml",
                        "localisation/russian/rbg_ssm_l_russian.yml"):
                target = out / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                # Start from unmodified inputs for files extended differently by each variant.
                authored = rel in ("common/scripted_effects/rbg_ssm_editor.txt", "events/rbg_ssm_4k_editor.txt")
                source = HERE / "templates/4k" if authored or rel.endswith(".yml") else MOD_4K
                contents = (source / rel).read_text(encoding="utf-8")
                if rel == "common/scripted_effects/rbg_ssm_editor.txt":
                    pick = "check_variable = { which = rbg_ssm_d_pick value >= 1 }"
                    contents = contents.replace(pick, "is_variable_set = rbg_ssm_d_pick\n\t\t\t"+pick)
                if rel == "events/rbg_ssm_4k_editor.txt":
                    # Cover both the visible option and the final effect limit.
                    contents = contents.replace("rbg_ssm_editable = yes",
                                                "rbg_ssm_editable = yes rbg_ssm_4k_valid_gear = yes")
                if self.stations:
                    contents = families.authored(rel, contents)
                if self.reserve:
                    contents = ledger.protect(rel, contents)
                if rel.endswith(".yml"):
                    contents = re.sub(r"(?m)^ rbg_ssm_4k_(finish_pending|df_preview):.*\n", "", contents)
                    language = rel.split("/")[1]
                    rules = (HERE / "templates" / f"rules_l_{language}.yml").read_text(encoding="utf-8-sig")
                    contents = contents.rstrip()+"\n"+"\n".join(rules.splitlines()[1:])+"\n"
                    if self.reserve:
                        more = (HERE / "templates" / f"trial_l_{language}.yml").read_text(encoding="utf-8-sig")
                        if self.stations:
                            more = ledger.expand_labels(more)
                        contents = contents.rstrip()+"\n"+"\n".join(more.splitlines()[1:])+"\n"
                target.write_text(contents, encoding="utf-8", newline="\n")
        self.render_buttons(write)
        write("common/scripted_effects/rbg_ssm_records.txt", indexed_operations(self.items if self.four_k else None, self.stations))
        write("common/scripted_loc/rbg_ssm_editor.txt", "\n\n".join(self.texts) + "\n")
        for lang in ("english", "russian"):
            data = f"l_{lang}:\n" + "".join(f' {key}: "{value}"\n' for key, value in self.loc.items())
            write(f"localisation/{lang}/rbg_ssm_values_l_{lang}.yml", data, "utf-8-sig")
        print(f"{out}: {len(self.buttons)} controls, {len(self.texts)} lookups, {len(icons)} native icons")


if __name__ == "__main__":
    import argparse
    cli = argparse.ArgumentParser()
    cli.add_argument("--trial", action="store_true")
    cli.add_argument("--4k", dest="four_k", action="store_true")
    cli.add_argument("--stations", action="store_true", help="Stage the multi-station editor")
    cli.add_argument("--no-reserve", action="store_true")
    cli.add_argument("--vanilla", action="store_true", help="Omit the optional RB_ST technology")
    args = cli.parse_args()
    if args.four_k and not args.trial:
        cli.error("Use --4k --trial to stage a build without overwriting the 0.3.0 release.")
    if args.stations and not (args.four_k and args.trial):
        cli.error("--stations requires --4k --trial")
    editor = Editor(args.four_k, not args.no_reserve, not args.vanilla, args.stations)
    editor.build(trial_path(editor.reserve, editor.soviet, editor.stations) if args.four_k else WORK / "trial" if args.trial else MOD)

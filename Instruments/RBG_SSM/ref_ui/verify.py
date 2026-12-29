"""Offline verification of shipped REF files, including .104 and .105 effects."""
import argparse
import operator
import re
import struct
from pathlib import Path

from catalog import (BENCH as MOD, PROFILE, PREFIX as P, Expansion, MemoryTemplates, OPTIONS,
                     Snapshot, children, fields, one, parsed, read_entries, require)
from bindings import reachable


def nodes(rows):
    for node in rows:
        if isinstance(node, list) and node[0] == "=":
            yield node
            if isinstance(node[3], list):
                yield from nodes(children(node))


def parse_mod():
    inline = MOD / "common/inline_scripts"
    scripts = {f.relative_to(inline).as_posix(): f.read_text("utf-8-sig") for f in inline.rglob("*.txt")}
    files = {}
    for path in MOD.rglob("*"):
        if path.suffix not in {".mod", ".txt", ".gfx", ".gui"}:
            continue
        raw = path.read_text("utf-8-sig")
        exp = Expansion(MemoryTemplates(scripts, OPTIONS), OPTIONS) if "inline_script =" in raw else None
        files[path] = parsed(raw, path.relative_to(MOD).as_posix(), exp)
    return files


def index(folder, key=None, kind=None):
    rows = [n for path, doc in files.items() if path.parent.name == folder for n in doc
            if not kind or n[1] == kind]
    table = {(fields(n)[key] if key else n[1]): n for n in rows}
    require(len(table) == len(rows), "Duplicate object in " + folder)
    return table


def sub(value, args):
    return re.sub(r"\$([A-Z0-9_]+)\$", lambda m: args[m[1]], value)


def params(n, args):
    return {x[1]: sub(x[3], args) for x in children(n)} if isinstance(n[3], list) else {}


def check_calls():
    visited = {}
    def visit(row, args, path):
        maximum = 0
        for n in nodes(children(row)):
            key = sub(n[1], args)
            if isinstance(n[3], str):
                sub(n[3], args)
            if not key.startswith(P) or (isinstance(n[3], str) and n[3] not in ("yes", "no")):
                continue
            require(key not in path, path)
            target = effects.get(key) or triggers[key]
            actual = params(n, args)
            mark = (key, tuple(sorted(actual.items())))
            if mark not in visited:
                visited[mark] = int(key in effects) + visit(target, actual, path + [key])
            maximum = max(maximum, visited[mark])
        return maximum
    depth = max(visit(r, {}, []) for r in [*events.values(), *buttons.values()])
    require(depth <= 4, depth)
    require(set(effects) <= {key for key, _ in visited}, "Unused scripted effect")
    print("Maximum scripted effect depth:", depth, "distinct calls:", len(visited))


def check_effect_logs():
    for path, doc in files.items():
        if path.parent.name != "scripted_effects":
            continue
        for n in nodes(doc):
            if n[1] != "log":
                continue
            # The macro reader sees brackets before game text does.
            message = n[3]
            require("[" not in message.replace(r"\\[", ""), ("Unescaped log lookup", path, message))
            if "[" in message or path.name == P + "catalog.txt":
                require("$" not in message, ("Macro inside log with lookups or catalog log", path, message))


def xy(entry, key):
    # The GUI reader consumes these pairs in order, unlike the script field dictionary.
    pair = one(children(entry, key))
    require([part[1] for part in children(pair)] == ["x", "y"],
            (fields(entry)["name"], key, "expected x before y"))
    return fields(pair)


def check_icon_fit(gui, game):
    cells = [xy(n, "size") for n in gui if n[1] == "effectButtonType"
             and fields(n).get("buttontext", "").startswith(P + "icon_")]
    require(len(cells) == 156, "Missing catalog icon controls")
    bounds = tuple(min(int(cell[axis]) for cell in cells) for axis in ("x", "y"))
    textures = {variant["texture"] for item in items.values() for variant in item["variants"]}
    proper = game.parent.parent / "workshop/content/281990/3846408463"
    for source in (game, proper):
        if source == proper and not source.is_dir():
            print("Proper 4K UI not installed in this Steam library, texture override check skipped")
            continue
        sizes = set()
        for texture in sorted(textures):
            path = source / texture
            if source == proper and not path.is_file():
                continue
            with path.open("rb") as stream:
                header = stream.read(20)
            require(header[:4] == b"DDS " and len(header) == 20, path)
            height, width = struct.unpack_from("<II", header, 12)
            require(0 < width <= bounds[0] and 0 < height <= bounds[1],
                    (path, (width,height), "does not fit icon control", bounds))
            sizes.add((width,height))
        print(source.name, "DDS sizes:", sorted(sizes), "icon controls:", len(cells), bounds)


def check_interface(game):
    gui = [n for path, doc in files.items() if path.suffix == ".gui" for n in nodes(doc)]
    check_icon_fit(gui, game)
    panels = {fields(n)["name"]: n for n in gui if n[1] == "containerWindowType"}
    require(set(events) == {f"rbg_ssm_4k_ref.{i}" for i in range(101, 112)}, "Event IDs")
    for event in events.values():
        for key in ("custom_gui", "custom_gui_option"):
            if key in fields(event):
                require(fields(event)[key] in panels, key)
    # Diplomatic events look up these widgets even when no portrait is shown.
    def widget_names(panel):
        return {n[3] for n in nodes(children(panel))
                if n[1] == "name" and not n[3].strip('"').startswith(P)}
    for view in ("names", "price", "order"):
        panel = panels[P + view]
        require(widget_names(panel) == widget_names(panels[P + "draft"]), view)
        message = one([n for n in children(panel, "instantTextBoxType") if fields(n).get("name") == "alien_message"])
        require(fields(message)["scrollbartype"] == "standardtext_slider"
                and int(fields(message)["maxheight"]) > 0, view)
    controls = [fields(n) for n in gui if n[1] == "effectButtonType"]
    require(len({x["name"] for x in controls}) == len(controls), "Duplicate control")
    require({x["effect"] for x in controls} == buttons.keys(), "Unbound GUI or button")
    for view, size in [("module", (688,448)), ("building", (688,448)),
                       ("composition", (1396,480)), ("preview", (1396,204))]:
        panel = panels[P + view + "_list"]
        box = fields(one(children(panel, "size")))
        require((int(box["width"]), int(box["height"])) == size, view)
        require(fields(panel)["verticalscrollbar"] == "right_vertical_slider_thick"
                and fields(panel)["autohide_scrollbars"] == "yes", view)
        entries = children(panel, "effectButtonType")
        if view in ("preview", "composition"):
            require(len(entries) == 6, view)
            for i, n in enumerate(entries):
                h = int(xy(n, "size")["y"])
                require(h * (5 if view == "composition" else 4) == size[1], view)
                require(int(xy(n, "position")["y"]) == i*h, view)
            continue
        col = view[0]
        starts, heads, odds = reachable(items, col)
        expected = {("h", y) for y in heads} | {(letter, y) for letter in "in" for y in starts}
        for n in entries:
            attrs = fields(n)
            label = attrs["name"].removeprefix(P)
            role, y = label[0], int(label[2:])
            expected.remove((role, y))
            pos = xy(n, "position")
            dim = xy(n, "size")
            x, width, height = {"h": (0,644,56), "i": (0,112,112), "n": (112,532,112)}[role]
            if role == "i":
                require(attrs["buttonfont"] == "font_text_16", label)
            require((int(pos["x"]),int(pos["y"]),int(dim["x"]),int(dim["y"])) ==
                    (x,56*(y-1),width,height), label)
            src = {"h":"head_", "i":"icon_", "n":"name_"}[role] + col
            require(attrs["buttontext"] == P + src + str(y if role == "h" else y | 1), label)
            require(attrs["effect"] == P + ("h" if role == "h" else "") + col + str(y), label)
            tooltip = next(a[3] for a in nodes(children(buttons[attrs["effect"]])) if a[1] == "custom_tooltip")
            require(tooltip == attrs["buttontext"].replace(P+"icon_", P+"name_"), label)
        require(not expected, expected)
        for idx, cells in odds.items():
            for role in ("name","icon"):
                t = loc_rules[P + f"get_{role}_{col}{idx}"]
                checks = [fields(x) for x in nodes(children(t)) if x[1]=="check_variable"]
                require({int(x["value"]) for x in checks} == cells and len(checks)==len(cells), idx)
                require(all(x["which"] == P+f"ui_{col}{idx}" for x in checks), idx)
    print("GUI controls:", len(controls), "bindings:", len(buttons), "scroll areas: 4")
    return gui


files = parse_mod()
effects = index("scripted_effects")
triggers = index("scripted_triggers")
events = index("events", "id", "country_event")
buttons = index("button_effects")
loc_rules = index("scripted_loc", "name", "defined_text")

def check_selectors(loc, lang):
    # Test the actual localized button text, including the country scope and full rule name.
    for rule in loc_rules:
        if rule.startswith(P + "get_"):
            key = P + rule.removeprefix(P + "get_")
            expected = f"[{TARGET}.{rule}]"
            require(loc.get(key) == expected, (lang, key, loc.get(key), expected))


def check_design_labels(loc):
    for col in "pi":
        for i in range(1, 7):
            text = loc[P + f"ord_row_{col}{i}"]
            require(f"[{TARGET}.{P}ord_v_pos{i}]" in text and
                    f"[{TARGET}.{P}ord_v_{col}{i}]" in text, text)
    require(f"[event_target:{P}nm_fleet_order.GetName]" in loc[P + "ord_named"], "Order name")
    prefix = P + "nm_"
    menu = events["rbg_ssm_4k_ref.106"]
    rows = {fields(opt)["name"]: fields(opt) for opt in children(menu, "option")}
    for slot, number in (("a", 107), ("b", 108)):
        price = fields(events[f"rbg_ssm_4k_ref.{number}"])
        row = prefix + slot
        tip = rows[row]["custom_tooltip"]
        name = f"[event_target:{prefix}fleet_{slot}.GetName]"
        require(name in loc[row] and name in loc[price["title"]], slot)
        require(tip == price["desc"] and "$" + row + "$" in loc[tip]
                and f"[Root.{prefix}cost_{slot}]" in loc[tip], tip)
        missing = prefix + "lost_" + slot
        require("GetName" not in loc[missing] and "custom_tooltip" not in rows[missing], missing)
    require(f"[event_target:{prefix}fleet_old.GetName]" in loc[prefix + "control"], "Old design")


def check_labels(gui, game):
    ref = {n[3].strip('"') for n in gui if n[1] in ("buttonText","text")}
    ref.discard("OPTION_TEXT")
    ref.update(fields(opt)["name"] for event in events.values() for opt in children(event, "option"))
    ref |= {n[3] for n in nodes([*events.values(), *buttons.values(), *loc_rules.values()])
            if n[1] in ("localization_key", "title", "desc", "text", "custom_tooltip", "name")
            and isinstance(n[3], str) and (n[1] != "name" or n[3] == "CLOSE")}
    gfx = {fields(n)["name"]: fields(n)["texturefile"]
           for f, data in files.items() if f.suffix==".gfx" for n in nodes(data) if n[1]=="spriteType"}
    require(len(gfx)==118, "Text sprites")
    fixed = {n[3].strip('"') for n in gui if n[1] in ("spriteType","quadTextureSprite")}
    fixed.update(n[3] for n in nodes(events.values()) if n[1]=="picture")
    native_sprites = set()
    for path in (game/"interface").rglob("*.gfx"):
        native_sprites.update(re.findall(r'\bname\s*=\s*"?(\w+)', path.read_text("utf-8-sig",errors="replace")))
    require(fixed <= native_sprites, fixed - native_sprites)
    languages = []
    for lang in PROFILE["languages"]:
        loc = {}
        snap = Snapshot({"inputs":[]})
        for file in (MOD / "localisation" / lang).glob("*.yml"):
            require(file.read_bytes().startswith(b"\xef\xbb\xbf"), file)
            for key, text, _ in read_entries(file, "l_" + lang, "utf-8", snap):
                require(key not in loc and key.startswith(P), key)
                loc[key] = text
                ref.update(re.findall(r"\$([\w.]+)\$", text))
        check_selectors(loc, lang)
        check_design_labels(loc)
        vanilla = set()
        for file in (game / "localisation" / lang).rglob("*.yml"):
            vanilla.update(re.findall(r"^\s*([\w.]+):",file.read_text("utf-8-sig", errors="replace"),re.M))
        missing = ref - vanilla - loc.keys()
        require(not missing, (lang, sorted(missing)[:12]))
        for c, entry in items.items():
            require(loc[P+f"key{c}"] == entry["key"], entry["key"])
            for j, variant in enumerate(entry["variants"]):
                key = f"{c}_{j}"
                require("$"+variant["loc"]+"$" in loc[P+"label"+key],key)
                sprite = loc[P+"sprite"+key].strip("£")
                require(gfx["GFX_text_"+sprite]==variant["texture"],key)
        languages.append(loc)
    require(languages[0].keys()==languages[1].keys(), "Locale mismatch")
    print(len(gfx),"sprites,",len(languages[0]),"keys per language,",len(loc_rules),"text rules")


OPS = {"=":operator.eq, ">":operator.gt, "<":operator.lt, ">=":operator.ge, "<=":operator.le}
TARGET = "event_target:" + P + "player"


class Session:
    """Execute only the subset used by the test catalog. Fail on unsupported commands."""

    def __init__(self):
        self.v, self.flags, self.logs = {}, set(), []
        self.active = False
        self.design_targets = set()
        self.event = events["rbg_ssm_4k_ref.104"]

    def num(self, val):
        return int(val) if val.lstrip("-").isdigit() else self.v[val]

    def matches(self, n, args):
        k = sub(n[1], args)
        if k == "check_variable":
            pair = children(n)
            return OPS[pair[1][2]](self.v[sub(pair[0][3],args)], self.num(sub(pair[1][3],args)))
        if k == "is_variable_set":
            return sub(n[3],args) in self.v
        if k == "has_country_flag":
            return sub(n[3],args) in self.flags
        if k in ("always","is_ai","is_multiplayer"):
            return (n[3]=="yes") == (k=="always")
        if k == "exists":
            if n[3].startswith("event_target:" + P) and n[3].endswith("@this"):
                return sub(n[3], args).removeprefix("event_target:") in self.design_targets
            require(n[3]==TARGET, n[3])
            return self.active
        if k == TARGET:
            require(self.active,k)
            return self.test(n,args)
        if k in ("AND","NOT"):
            return self.test(n,args) == (k=="AND")
        if k=="OR":
            return any(self.matches(child,args) for child in children(n))
        return self.test(triggers[k], params(n,args))

    def test(self, row, args):
        return all(self.matches(x,args) for x in children(row))

    def apply(self, row, args):
        taken = False
        for n in children(row):
            key = sub(n[1],args)
            if key in ("limit","custom_tooltip"):
                continue
            if key in ("if","else_if","else"):
                if key=="if":
                    taken = False
                if not taken and (key=="else" or self.test(one(children(n,"limit")),args)):
                    taken = True
                    self.apply(n,args)
            elif key=="while":
                limit = one(children(n,"limit"))
                count = 0
                while self.test(limit,args):
                    count += 1
                    require(count<=55,"Unexpected loop length")
                    self.apply(n,args)
            elif key in ("hidden_effect", TARGET):
                require(key!=TARGET or self.active,key)
                self.apply(n,args)
            elif key in ("set_variable","change_variable","multiply_variable"):
                opts=params(n,args)
                var=opts["which"]
                value=self.num(opts["value"])
                if key=="set_variable":
                    self.v[var]=value
                elif key=="change_variable":
                    self.v[var]+=value
                else:
                    self.v[var]*=value
            elif key=="clear_variables":
                marker=sub(n[3],args)
                self.v={k:v for k,v in self.v.items() if marker not in k}
            elif key=="clear_variable":
                self.v.pop(sub(n[3],args), None)
            elif key=="clear_global_event_target" and n[3].endswith("@this"):
                target = sub(n[3], args)
                require(target in self.design_targets, ("Removing undefined design target", target))
                self.design_targets.remove(target)
            elif key in ("set_country_flag","remove_country_flag"):
                (self.flags.add if key=="set_country_flag" else self.flags.discard)(sub(n[3],args))
            elif key in ("clear_global_event_target","save_global_event_target_as"):
                require(n[3]==P+"player", n[3])
                self.active=key.startswith("save")
            elif key=="log":
                def lookup(match):
                    name = match[1]
                    if name == P + "get_chosen":
                        code = int(self.resolve("chosen").removeprefix("key"))
                        return items[code]["key"]
                    return str(self.v[name])
                text = sub(n[3],args).replace(r"\\[", "[")
                self.logs.append(re.sub(r"\[This\.(\w+)\]", lookup, text))
            else:
                self.call(key, n, args)

    def call(self, key, n, args):
        self.apply(effects[key], params(n, args))

    def section(self, row, key):
        self.apply(one(children(row,key)),{})

    def available(self, tag):
        return self.test(one(children(buttons[P+tag],"potential")),{})

    def click(self, tag, allow=True):
        obj=buttons[P+tag]
        ok=self.available(tag) and self.test(one(children(obj,"allow")),{})
        require(ok==allow,tag)
        if ok:
            self.section(obj,"effect")

    def resolve(self, rule):
        for block in children(loc_rules[P+"get_"+rule],"text"):
            cond=children(block,"trigger")
            if not cond or self.test(one(cond),{}):
                return fields(block)["localization_key"].removeprefix(P)
        raise ValueError(rule)

    def val(self, key):
        return self.v[P+key]

    def verify_column(self, col, codes, folded=(), gap=0, select=False):
        groups=list(PROFILE["order"])
        positions={c:i for i,c in enumerate(codes,1)}
        cells=[]
        previous=None
        for p,c in enumerate(codes,1):
            group=groups.index(items[c]["group"])+1
            require(self.val(f"cat_{col}{p}")==c and self.val(f"cat_{col}_g{p}")==-group, (p,c))
            if group!=previous:
                cells.append(-group)
                previous=group
            if group not in folded:
                cells.extend([None if c==27 and gap==i else c for i in (1,2)])
        require(len(codes)==self.val("cat_"+col+"_n"),col)
        require(len(cells)*56==self.val("ui_"+col+"_height"),col)
        for y in range(1,PROFILE["columns"][col]+1):
            expected=cells[y-1] if y<=len(cells) else None
            require(self.v.get(P+f"ui_{col}{y}")==expected,(col,y,expected))
            is_head=bool(expected and expected<0)
            is_row=bool(expected and expected>0 and y<len(cells) and cells[y]==expected)
            for tag,visible in [(f"h{col}{y}",is_head),(f"{col}{y}",is_row)]:
                require((P+tag in buttons and self.available(tag))==visible,(tag,expected,visible))
            if is_head:
                key=("folded" if -expected in folded else "expanded")+str(-expected)
                require(self.resolve(f"head_{col}{y}")==key,key)
            if is_row:
                for role,prefix in [("name","label"),("icon","sprite")]:
                    value=self.resolve(f"{role}_{col}{y|1}")
                    variant=0
                    if 70<=expected<=74:
                        variant=self.val(f"ui_variant{expected}")
                        require(value==role+"_of"+str(expected), value)
                        value=self.resolve(value)
                    require(value==f"{prefix}{expected}_{variant}", (value,expected,variant))
                if select:
                    self.click(f"{col}{y}")
                    require(self.val("ui_selected")==expected and self.resolve("chosen")==f"key{expected}",y)
                    message = f"click column={col} Y={y} P={positions[expected]} C={expected} key={items[expected]['key']}"
                    require(message in self.logs[-1],self.logs[-1])
        return len(cells)*56


class OrderSession(Session):
    """Simulate the design scopes used to take the .105 snapshot."""

    def __init__(self, designs):
        super().__init__()
        self.active = True
        self.designs = designs
        self.scope = "country"
        self.refs = {}

    def matches(self, n, args):
        key = sub(n[1], args)
        if key == "has_ship_owner_type":
            return self.scope[0] == n[3]
        if key == "is_ship_size":
            return self.scope[1] == n[3]
        if key == "exists" and n[3] != TARGET:
            return sub(n[3], args) in self.refs
        if key == "is_same_value":
            return self.scope == self.refs[sub(n[3], args)]
        if key == "root" or key in self.refs:
            before = self.scope
            self.scope = "country" if key == "root" else self.refs[key]
            result = self.test(n, args)
            self.scope = before
            return result
        return super().matches(n, args)

    def call(self, key, n, args):
        before = self.scope
        if key == "every_owned_design":
            for self.scope in self.designs:
                if self.test(one(children(n, "limit")), args):
                    self.apply(n, args)
        elif key == "save_event_target_as":
            self.refs["event_target:" + sub(n[3], args)] = self.scope
        elif key == "root" or key in self.refs:
            self.scope = "country" if key == "root" else self.refs[key]
            self.apply(n, args)
        else:
            super().call(key, n, args)
        self.scope = before


def check_order(gui):
    prefix = P + "ord_"
    refs = "event_target:" + prefix + "ref_k"
    for n in gui:
        if n[1] != "effectButtonType":
            continue
        attrs = fields(n)
        if attrs["name"].startswith(prefix + "cell_"):
            tag = attrs["name"].removeprefix(prefix + "cell_")
            require(attrs["effect"] == prefix + tag and attrs["buttontext"] == prefix + "row_" + tag, tag)
    kinds = {"p": "military_station_small", "i": "ion_cannon"}
    cases = [("ipp"*11)[:i] for i in (0, 1, 6, 7, 13, 29, 30, 31, 33)]
    cases += ["i" + "p"*12, "i"*31, "p"*31, "i"*30 + "p", "p"*30 + "i"]
    for sequence in cases:
        designs = [("country", kinds[c], 90-i) for i, c in enumerate(sequence)]
        excluded = [("country", "corvette", 1), ("other", kinds["p"], 2)]
        s = OrderSession(designs[:1] + excluded + designs[1:])
        s.apply(effects[P + "order_scan"], {})
        shown = sequence[:30]
        require((s.val("ord_total"), s.val("ord_shown")) == (len(sequence), len(shown)), sequence)
        require(prefix + "fault" not in s.v and refs + "32" not in s.refs, sequence)
        # Filter the original prefix by type, then reverse each full column before paging.
        columns = {c: [k for k, kind in enumerate(shown, 1) if kind == c][::-1] for c in kinds}
        first = columns["p"] or columns["i"]
        require(s.val("ord_selected") == (first[0] if first else 0), sequence)
        require(s.val("ord_extra") == (31 if len(sequence) > 30 else 0), sequence)
        for k, c in enumerate(sequence[:31], 1):
            require(s.refs[refs + str(k)] == designs[k-1], k)
            pos = columns[c].index(k) + 1 if k <= 30 else 0
            kind = 1 if c == "p" else 2
            require(s.val(f"ord_pos_{k}") == pos and s.val(f"ord_kind_{k}") == kind, (sequence, k))
            mark = f"05 .105 K={k} kind={kind} P={pos} match=1"
            require(sum(mark in line for line in s.logs) == 1, mark)
        s.v[prefix + "offset"] = 0
        s.apply(effects[P + "order_page"], {})
        s.click("ord_previous", False)
        height = max(map(len, columns.values()))
        for offset in range(0, max(1, height), 6):
            require(s.val("ord_offset") == offset, offset)
            for c, rows in columns.items():
                require(s.val(f"ord_{c}_n") == len(rows), c)
                for i in range(1, 7):
                    tag, pos = f"ord_{c}{i}", offset + i
                    require(s.available(tag) == (pos <= len(rows)), tag)
                    if pos <= len(rows):
                        s.click(tag)
                        k = s.val("ord_selected")
                        require(k == rows[pos-1] and s.val(f"ord_v_pos{i}") == s.val(f"ord_pos_{k}") == pos, tag)
            s.click("ord_next", offset + 6 < height)
        for _ in range(offset // 6):
            s.click("ord_previous")
        require(s.val("ord_offset") == 0, sequence)
        s.click("ord_extra", len(sequence) > 30)
        if len(sequence) > 30:
            require(s.val("ord_selected") == 31, sequence)
    print("Defense order:", len(cases), "cases, references, reversed columns, logs, paging, selection and cutoff passed")


def check_session():
    s=Session()
    saved={P+"s1_n":1, P+"s1_qty1":2, P+"s1_pos1":1}
    s.v.update(saved)
    s.section(s.event,"immediate")
    for col,height in (("m",2688),("b",6552)):
        require(any(f"column={col} height={height} fills=1 gap=0" in line for line in s.logs),s.logs)
    require(not s.test(one(children(s.event,"trigger")),{}),"Nested .104")
    reference={"s":((22,55,3,2688),(55,38,11,6552)),
               "r":((18,80,95,2184),(45,38,41,5432)),
               "d":((0,None,None,0),(18,48,44,2352))}
    def sequence(family,col):
        return [c for pair in PROFILE["order"].values() for c in pair["mb".index(col)]
                if family in items[c]["families"]]
    all_codes=set()
    for family in "srd":
        if family!="s":
            s.click("family")
        require(s.val("ui_family")=="srd".index(family), family)
        for cut in (False,True):
            if cut:
                s.click("filter")
            for col, expected in zip("mb",reference[family]):
                full=sequence(family,col)
                codes=full[1:-1] if cut else full
                all_codes.update(codes)
                h=s.verify_column(col,codes,select=True)
                if not cut:
                    require((len(codes),codes[0] if codes else None,codes[-1] if codes else None,h)==expected,expected)
                if cut and col=="m" and family=="s":
                    require((codes[0],codes[-1])==(52,50), codes)
            s.click("variant")
            seq=sequence(family,"b")
            s.verify_column("b",seq[1:-1] if cut else seq)
            s.click("variant")
        s.click("filter")
        filled=s.val("ui_fills")
        if family=="s":
            collapsed=set()
            for g in range(7,0,-1):
                y=next(y for y in range(1,118) if s.v.get(P+"ui_b"+str(y))==-g)
                s.click(f"hb{y}")
                collapsed.add(g)
                h=s.verify_column("b",seq,collapsed)
                if g in (7,1):
                    require(h==(5320 if g==7 else 392), h)
            s.click("hb7")
            s.verify_column("b",seq,range(1,7))
            s.verify_column("m",sequence("s","m"))
            s.click("b28")
            require(s.val("ui_selected")==11, "Last building")
        if family=="r":
            s.click("hb1")
            s.verify_column("b",seq,{1})
            s.click("b3")
            require(s.val("ui_selected")==27,"C27 at Y3")
            require(s.val("ui_fills")==filled,"Refill after folding")
            s.click("filter")
            filled+=1
            for missing in (1,2,0):
                s.click("gap")
                s.verify_column("b",seq[1:-1],{1},gap=missing)
                s.click("b2",allow=not missing)
                if missing:
                    s.section(buttons[P+"b2"], "effect")
                    require(s.val("ui_selected")==0, "Hidden click")
            require(s.val("ui_selected")==27,"C27 at Y2")
            s.click("filter")
            filled+=1
        if family=="d":
            s.click("gap",allow=False)
        require(s.val("ui_fills")==filled, "Unexpected refill")
    require(len(all_codes)==113, len(all_codes))
    s.section(s.event,"after")
    require(not s.active and not s.flags and s.v==saved, "Leaked session")
    s.section(s.event,"immediate")
    s.verify_column("m",sequence("s","m"))
    # Reproduce the 0.0.14 capture with C=27 missing its second half and all headings folded.
    s.click("gap")
    s.click("gap")
    for col, count, height in (("m",4,224),("b",7,392)):
        for y in range(1,count+1):
            s.click(f"h{col}{y}")
        require(s.verify_column(col, sequence("s",col), range(1,8), gap=2)==height,col)
    for col, count in (("m",4),("b",7)):
        for y in range(count,0,-1):
            s.click(f"h{col}{y}")
        s.verify_column(col,sequence("s",col),gap=2)
    s.click("gap")
    s.verify_column("b",sequence("s","b"))
    for tag, code in (("m2",55),("b2",38)):
        s.click(tag)
        require(s.val("ui_selected")==code and s.val("ui_fills")==1,tag)
    s.click("hb1")
    s.design_targets = {P + k + "@this" for k in ("nm_row_a","nm_row_b","nm_row_old","nm_row_order","old_design")}
    s.v.update({P+"nm_total":2, P+"old_set":1, P+"old_kind":2, P+"ord_total":31, P+"ord_v_p1":1})
    for _ in range(2):
        s.section(events["rbg_ssm_4k_ref.109"],"immediate")
        require(not s.flags and not s.v and not s.active and not s.design_targets,"Reset")
    print("113 codes, 6 fixtures, all visible clicks, variants, folds, missing halves, close, reopen and reset passed")


if __name__ == "__main__":
    from catalog import ROOT, snapshot
    from datetime import datetime, timezone
    from build import render
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--game",type=Path,default=Path(PROFILE["game"]))
    game=cli.parse_args().game
    work=ROOT / "TMP/RBG_SSM_4K_REF/probe14" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    items=snapshot(game,work/"inputs")
    for name,data in render(items).items():
        require((MOD/name).read_bytes()==data,name)
    check_calls()
    gui=check_interface(game)
    check_labels(gui,game)
    check_effect_logs()
    check_order(gui)
    check_session()

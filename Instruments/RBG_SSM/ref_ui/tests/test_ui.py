"""Validate the shipped editor, including actual GUI, commands and both languages."""

from hashlib import sha256
from pathlib import Path
from struct import unpack_from
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from catalog import MOD, ROOT, SYNTAX, OPTIONS, Expansion, MemoryTemplates, parse_text, parsed, children, fields, one
from dictionary import NS, walk


def read(file):
    return file.read_text("utf-8-sig")


def controls(file):
    return {fields(n)["name"]: fields(n) for n in walk(parsed(read(file), file.name))
            if n[1] == "effectButtonType"}


class EditorWindow(unittest.TestCase):
    def test_buttons(self):
        root = MOD / "common/inline_scripts"
        memory = MemoryTemplates({p.relative_to(root).as_posix(): read(p)
                                  for p in (root / (NS+"commands")).glob("*.txt")}, OPTIONS)
        effects = set()
        for folder in ("common/button_effects", "events"):
            for file in (MOD / folder).glob("*.txt"):
                objects = parsed(read(file), file.name, Expansion(memory, OPTIONS))
                if file.stem == NS+"order_bindings" and folder == "events":
                    event = one([n for n in objects if n[1] == "ship_event"])
                    self.assertEqual(fields(event)["is_triggered_only"], "yes")
                    self.assertEqual(fields(event)["hide_window"], "yes")
                    action = MOD / "common/on_actions" / (NS+"orders.txt")
                    self.assertEqual(fields(event)["id"], NS[:-1]+".3")
                    self.assertEqual(read(action).split(), ["on_ship_built","=","{","events","=","{",NS[:-1]+".3","}","}"])
                    gate = one(children(one(children(event,"trigger")),"OR"))
                    sizes = {row[3] for row in children(gate,"is_ship_size")}
                    self.assertEqual(sizes, {NS+f"template_{n:02}" for n in range(1,31)})
                    branches = children(one(children(event,"immediate")))
                    self.assertEqual(len(branches), 30)
                    for n, row in enumerate(branches, 1):
                        self.assertEqual(fields(one(children(row,"limit")))["is_ship_size"], NS+f"template_{n:02}")
                        finish = fields(one(children(row,NS+"finish")))
                        self.assertEqual(finish["n"],str(n))
                        self.assertEqual(finish["gear"],NS+f"same_equipment_s{n}")
                        self.assertEqual(finish["family"],NS+"menu_"+("base","ring","deep")[(n-1)//10])
                    continue
                if folder == "events":
                    event = one([n for n in objects if n[1] == "country_event"])
                    name = file.stem
                    self.assertIn(name, (NS+"editor", NS+"manual_price"))
                    self.assertEqual(fields(event)["custom_gui"], name)
                    self.assertTrue((MOD/"interface"/(name+".gui")).is_file())
                    self.assertEqual(fields(event)["custom_gui_option"], NS+"option")
                else:
                    for n in objects:
                        self.assertNotIn(n[1], effects)
                        effects.add(n[1])
        used = set()
        for file in (MOD / "interface").glob("*.gui"):
            used.update(v["effect"] for v in controls(file).values() if v["effect"].startswith(NS))
        self.assertEqual(effects, used)

    def test_station(self):
        file = MOD / "interface/zz_rbg_ssm_4k_ref_starbase_view.gui"
        base = ROOT / "RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui"
        self.assertEqual(re.sub(r'\n\t{4}effectButtonType = \{\s+name = "' + NS +
                                r'(?:launch|refresh)_[mb]".*?\n\t{4}\}', '', read(file), flags=re.S), read(base))
        self.assertEqual({k for k in controls(file) if k.startswith(NS)},
                         {NS+action+"_"+col for col in "mb" for action in ("launch","refresh")})

    def test_rows(self):
        file = MOD / "interface" / (NS+"editor.gui")
        gui = read(file)
        names = re.findall('name = "(' + NS + r'\w+)"', gui)
        self.assertEqual(len(names), len(set(names)))
        self.assertIn("width = 1440 height = 1944",gui)
        self.assertEqual(gui.count('verticalScrollbar = "right_vertical_slider_thick"'),4)
        for prefix, control, pitch in (("v","strip",96), ("plan","title",51)):
            actual = re.findall(f'name = "{NS}{prefix}([0-9]+)_{control}" position = '+r'\{ x = \d+ y = (\d+)',gui)
            self.assertEqual([(int(n),int(y)) for n,y in actual], [(n+1,n*pitch) for n in range(77)])

    def test_editor_geometry(self):
        path = MOD / "interface" / (NS+"editor.gui")
        gui = read(path)
        widgets = {fields(n)["name"].removeprefix(NS): n for n in walk(parsed(gui, path.name))
                   if n[1] in ("effectButtonType", "buttonType", "containerWindowType", "listboxType")}

        def box(key):
            n = widgets[key]
            p, size = (fields(one(children(n, name))) for name in ("position", "size"))
            return tuple(map(int, (p["x"], p["y"], size.get("x", size.get("width")),
                                   size.get("y", size.get("height")))))

        self.assertEqual(box("visibility"), (22,1724,796,120))
        self.assertEqual(box("option"), (0,0,580,58))
        self.assertEqual(box("option_button"), (0,0,580,58))
        self.assertEqual(box("option_list"), (0,0,580,120))
        self.assertEqual(fields(widgets["option_list"])["spacing"], "4")
        self.assertEqual(box("EVENT_DIPLO"), (838,1724,580,120))
        self.assertEqual(box("preview_list"), (22,1300,1396,204))
        columns = zip(("preview","goal","existing","build_short","state"),
                      ("name_frame","goal","have","due","state_frame"),
                      (0,646,724,802,880), (646,78,78,78,470))
        for header, field, x, width in columns:
            self.assertEqual(box(header+"_heading"), (x+22,1240,width,60))
            for i in range(1,78):
                self.assertEqual(box(f"plan{i}_{field}"), (x,(i-1)*51,width,51))
        for i in range(1,78):
            self.assertEqual(box(f"plan{i}_title"), (18,(i-1)*51,624,51))
            self.assertEqual(box(f"plan{i}_reason"), (898,(i-1)*51,442,51))
            self.assertEqual(box(f"v{i}_delete"), (1291,(i-1)*96+29,38,38))
            self.assertEqual(fields(widgets[f"v{i}_delete"])["buttontext"], "TRIGGER_FAIL")
        for name in widgets:
            if not re.fullmatch(r"n[mb]\d+", name):
                continue
            action = name[1:]
            x, y, w, h = box(name)
            self.assertEqual((x, h), (130,112))
            self.assertEqual(box("face_"+action), (112,y,532,112))
            pieces = [name, "i"+action, "face_"+action]
            if action[0] == "b":
                pieces.append("check_"+action)
                self.assertEqual(box(pieces[-1]), (580,y+32,48,48))
                self.assertLessEqual(x+w, 580-18)
            for key in pieces:
                self.assertEqual(fields(widgets[key])["effect"], NS+action)
        for key in ("visibility", "visibility_check", "visibility_caption"):
            self.assertEqual(fields(widgets[key])["effect"], NS+"visibility")

    def test_defense_geometry(self):
        path = MOD / "interface" / (NS+"editor.gui")
        nodes = {fields(n)["name"].removeprefix(NS): n for n in walk(parsed(read(path), path.name))
                 if n[1] in ("effectButtonType", "containerWindowType")}

        def check(key, effect, x, y, w, h, text=None):
            node = nodes[key]
            item = fields(node)
            self.assertEqual(item["effect"], NS+effect, key)
            if text:
                self.assertEqual(item["buttontext"], NS+text, key)
            for attr, expected in (("position",(x,y)),("size",(w,h))):
                value = fields(one(children(node, attr)))
                self.assertEqual(tuple(int(value[k]) for k in ("x","y")), expected, key)

        for b, x in ((1,22),(8,730)):
            check("kind"+str(b), "arms_only", x,160,688,60,"caption_kind"+str(b))
            layer = nodes["defense_cards"+str(b)]
            self.assertEqual(fields(layer)["clipping"], "no")
            self.assertNotIn("verticalscrollbar", fields(layer))
            for p in range(1,31):
                y, k = 112*(p-1), f"card_{b}_{p}"
                check(k,k,0,y,644,112)
                check(k+"_icon",k,0,y,96,112,f"kind{b}_icon")
                check(k+"_name",k,114,y+2,431,54,k+"_title")
                check(k+"_price",k+"_price",114,y+60,224,44,"change_price")
                check(k+"_choose",k,556,y+23,66,66,k+"_symbol")
        check("pick_back","pick_back",1080,690,290,48)
        for j in range(1,31):
            y, k = 96*(j-1), f"arm{j}"
            check(k+"_face",k+"_face",0,y,1350,96)
            check(k+"_sprite",k+"_face",72,y,112,96,k+"_icon")
            self.assertEqual(fields(nodes[k+"_sprite"])["alwaystransparent"], "yes")
            check(k+"_name",k+"_face",202,y,485,96,k+"_description")
            check(k+"_price",k+"_price",698,y+20,184,56,"change_price")
            check(k+"_rebind",k+"_rebind",1134,y+21,144,54,"rebind_text")
            for suffix in ("minus","count","plus","delete"):
                armed, gear = nodes[k+"_"+suffix], nodes[f"v{j}_{suffix}"]
                for attr in ("position", "size"):
                    self.assertEqual(fields(one(children(armed,attr))), fields(one(children(gear,attr))))
            for role, col in (("title","title"),("goal","goal"),("have","have"),("due","due"),("reason","state")):
                self.assertEqual(fields(nodes[f"plan{j}_{role}"])["buttontext"], NS+f"view{j}_{col}")
        for key, y in (("arm_totals",1520),("arm_weight",1614)):
            check(key,"defense_summary",22,y,1396,94,key+"_text")

    def test_price_panel(self):
        from registry_bindings import RESOURCES
        from catalog import PROFILE
        path = MOD / "interface" / (NS+"manual_price.gui")
        nodes = {fields(n)["name"].removeprefix(NS): n for n in walk(parsed(read(path), path.name))
                 if n[1] in ("effectButtonType", "buttonType", "containerWindowType", "listboxType")}
        self.assertEqual(fields(nodes["close"])["shortcut"], "ESCAPE")
        self.assertEqual(fields(nodes["price_heading"])["alwaystransparent"], "yes")
        self.assertEqual(fields(nodes["manual_price"])["moveable"], "yes")
        self.assertEqual(fields(one(children(nodes["manual_price"],"size"))),{"width":"1440","height":"500"})
        gfx = read(MOD / "interface" / (NS+"icons.gfx"))

        def check(name, action, x, y, w, h):
            b = nodes[name]
            self.assertEqual(fields(b)["effect"],NS+action)
            self.assertEqual(fields(one(children(b,"position"))),{"x":str(x),"y":str(y)})
            self.assertEqual(fields(one(children(b,"size"))),{"x":str(w),"y":str(h)})
        expected = ("alloys", "minerals", "rare_crystals", "volatile_motes", "exotic_gases",
                    "sr_dark_matter", "sr_living_metal", "sr_zro", "nanites", "minor_artifacts")
        self.assertEqual(RESOURCES,expected)
        for i,u in enumerate(RESOURCES):
            key = "price_"+u
            check(key,key,22+140*i,80,136,84)
            check(key+"_amount",key,22+140*i,164,136,58)
            texture = re.search('name = "GFX_text_'+NS+key+'" texturefile = "([^"]+)"', gfx)[1]
            self.assertTrue((Path(PROFILE["game"]) / texture).is_file(),texture)
        for i,suffix in enumerate(("minus1","minus10","minus100","minus1000","zero",
                                   "plus1","plus10","plus100","plus1000")):
            check("price_"+suffix,"price_"+suffix,22+i*156,238,148,70)
        for name, action in (("price_status","price_panel"),("price_lost","price_lost")):
            check(name,action,22,324,1396,74)
        self.assertEqual(fields(one(children(nodes["EVENT_DIPLO"],"position"))),{"x":"430","y":"414"})
        self.assertIn("option_list",nodes)
        self.assertEqual(sum(n[1]=="effectButtonType" for n in nodes.values()),32)

    def test_explanations(self):
        from editor_feedback import LOCAL, feedback
        from editor_ui import WARNING, equipment
        script = read(MOD / "common/scripted_triggers" / (NS+"local.txt"))
        local = {int(n[1].split("_")[-1]) for n in parsed(script, "local")
                 if n[1].startswith(NS+"local_") and fields(n).get("always") != "yes"}
        self.assertEqual(local, set(LOCAL))
        ids = feedback(equipment())[1]
        self.assertEqual(len(set(ids.values())), len(ids))
        icon = (MOD / WARNING).read_bytes()
        self.assertEqual(icon[:4], b"DDS ")
        self.assertEqual(len(icon), 128+24*24*4)
        for lang in ("english", "russian"):
            root = MOD / "localisation" / lang
            raw = read(root / (NS+"feedback_l_"+lang+".yml"))
            labels = dict(re.findall(NS + r'hint_(\w+): "(.+)"', raw))
            self.assertEqual(set(labels), set(ids) | {k+"_tip" for k in ids})
            for k in ids:
                if k.startswith("skip_"):
                    self.assertIn("£"+NS+"warning£ §U", labels[k])
                    self.assertIn(" — ", labels[k])
                else:
                    self.assertIn("§R", labels[k])
                self.assertNotEqual(labels[k], labels[k+"_tip"])
            loc = read(root / (NS+"controls_l_"+lang+".yml"))
            self.assertNotIn("(x)", loc)
            self.assertEqual([int(x) for x in re.findall(r"\$"+NS+r"skip(\d+)\$",loc)], list(range(1,78)))
            self.assertIn(NS+"ui_skipped]", read(root / (NS+"editor_l_"+lang+".yml")))

    def test_graphics_groups(self):
        path = MOD / "interface" / (NS+"editor.gui")
        windows = [w for w in walk(parsed(read(path), path.name)) if w[1] == "containerWindowType"]
        # The 4.6.2 dump contained 1024 entries for a single group of 1309 graphics.
        for window in windows:
            count = sum(1 + int("buttontext" in fields(n)) for n in children(window, "effectButtonType"))
            count += len(children(window, "containerWindowType"))
            self.assertLess(count, 1024, fields(window)["name"])

        parent = one([w for w in windows if fields(w)["name"] == NS+"composition_list"])
        layer = one([w for w in children(parent,"containerWindowType")
                     if fields(w)["name"] == NS+"composition_labels"])
        self.assertEqual(fields(layer)["name"], NS+"composition_labels")
        self.assertEqual(fields(one(children(layer, "position"))), {"x":"0", "y":"0"})
        self.assertEqual(fields(one(children(layer, "size"))), {"width":"893", "height":"480"})
        self.assertEqual(fields(layer)["clipping"], "no")
        self.assertNotIn("verticalscrollbar", fields(layer))
        for container, roles in ((parent, ("strip", "minus", "count", "plus", "up", "down", "delete")),
                                 (layer, ("index", "sprite", "name"))):
            buttons = [b for b in children(container, "effectButtonType")
                       if fields(b)["name"].startswith(NS+"v")]
            self.assertEqual([fields(b)["name"] for b in buttons],
                             [NS+f"v{i}_{role}" for i in range(1,78) for role in roles])
            for b in buttons:
                i = int(fields(b)["name"].split(NS+"v")[1].split("_")[0])
                y = int(fields(one(children(b, "position")))["y"])
                self.assertEqual(y // 96, i-1, fields(b)["name"])

    def test_heading(self):
        window = MOD / "interface" / (NS+"editor.gui")
        heading = controls(window)[NS+"catalog_heading"]
        self.assertEqual(heading["buttontext"], NS+"catalog_title")
        self.assertEqual(heading["effect"], NS+"catalog_heading")
        self.assertEqual(heading["alwaystransparent"], "yes")
        for path in (MOD / "common").rglob("*.txt"):
            self.assertNotRegex(read(path), NS + r"(?:focus|planet)@", path)
        for lang in ("russian", "english"):
            text = read(MOD / "localisation" / lang / (NS+"editor_l_"+lang+".yml"))
            title = one([x for x in text.splitlines() if x.startswith(" "+heading["buttontext"]+":")])
            self.assertIn("[event_target:"+NS+"focus.GetName]", title)

    def test_status_line(self):
        file = MOD / "interface" / (NS+"editor.gui")
        rows = [n for n in walk(parsed(read(file), file.name))
                if n[1] == "effectButtonType" and fields(n)["name"].startswith(NS+"status")]
        self.assertEqual(len(rows), 3)
        for n in rows:
            self.assertEqual(fields(one(children(n, "position"))), {"x":"22", "y":"1860"})
            self.assertEqual(fields(one(children(n, "size"))), {"x":"1396", "y":"60"})
            key = fields(n)["effect"]
            self.assertEqual(fields(n)["buttontext"], key if key == NS+"status_lost" else key+"_text")
        for lang in ("russian", "english"):
            text = read(MOD / "localisation" / lang / (NS+"controls_l_"+lang+".yml"))
            for key in ("status", "status_outpost"):
                line = one([x for x in text.splitlines() if x.startswith(" "+NS+key+"_tip:")])
                self.assertNotIn("lost", line)
                self.assertIn(NS+"get_tip_dirty", line)
                self.assertEqual(NS+"status_outpost" in line.split(": ",1)[1], key == "status_outpost")

    def test_defense_icons(self):
        from catalog import PROFILE

        def sprites(path):
            return {fields(n)["name"]: fields(n) for n in walk(parsed(read(path), path.name))
                    if n[1] == "spriteType"}

        game = Path(PROFILE["game"])
        sheet = "GFX_ship_class_medium"
        native = sprites(game / PROFILE["sprites"])[sheet]
        source = game / native["texturefile"]
        height, width = unpack_from("<II", source.read_bytes(), 12)
        frames = int(native["noofframes"])
        self.assertEqual(width % frames, 0)
        self.assertLessEqual(width // frames, 96)
        self.assertLessEqual(height, 96)
        self.assertFalse((MOD / native["texturefile"]).exists())
        icons = sprites(MOD / "interface" / (NS+"icons.gfx"))
        icon = icons["GFX_text_"+NS+"defense_class"]
        self.assertEqual(icon["texturefile"], native["texturefile"])
        self.assertEqual(icon["noofframes"], native["noofframes"])
        self.assertGreaterEqual(frames, 27)
        self.assertNotIn("default_frame", icon)

        path = MOD / "common/scripted_loc" / (NS+"controls.txt")
        selectors = {fields(n)["name"]: n for n in parsed(read(path), path.name) if n[1] == "defined_text"}
        for j in range(1, 31):
            selector = selectors[NS+f"get_arm{j}_icon"]
            options = children(selector, "text")
            self.assertEqual(len(options), 3)
            for option, kind in zip(options, (1, 8)):
                trigger = one(children(option, "trigger"))
                self.assertEqual(fields(one(children(trigger, "check_variable"))),
                                 {"which": NS+f"ui_arm_{j}_kind", "value": str(kind)})
                self.assertEqual(fields(option)["localization_key"], NS+f"kind{kind}_icon")
            self.assertEqual(fields(options[-1])["localization_key"], "BLANK_STRING")

    def test_template_icon(self):
        path = MOD / "common/ship_sizes" / (NS+"orders.txt")
        hulls = parsed(read(path), path.name)
        self.assertEqual({h[1] for h in hulls}, {NS+f"template_{n:02}" for n in range(1,31)})
        self.assertEqual({fields(h)["ship_class_icon_frame"] for h in hulls}, {"71"})

        path = MOD / "interface" / ("zz_"+NS+"ship_classes.gfx")
        sprites = {fields(n)["name"]: fields(n) for n in walk(parsed(read(path), path.name))
                   if n[1] == "spriteType"}
        self.assertEqual(set(sprites), {"GFX_ship_class_medium", "GFX_ship_class_small"})
        # Pixel digests for Proper 4K UI frames 1-70 and the approved SSM station
        # frame, respectively. Snapshot for Stellaris 4.6.2, 2026-12-30.
        for size, w, h, original, station in (
            ("medium", 58, 65, "54d7a8c60d992d902447bda3de52912795fc773b759f0573424d67926219fde0",
             "cc122079868785383997eb2a238d0cf3421c91b7cdd2b8881e0bff7333638138"),
            ("small", 43, 49, "69545efb80836e28ce48d2cf1b7f73c59af3a4c84ac96ecfc0cba2e9b6bef9ea",
             "859e9f846e0e21b1c8376dcd1787d5233c3e69d9d7c29f94e487257765b336ac"),
        ):
            sprite = sprites["GFX_ship_class_"+size]
            self.assertEqual(sprite["noofframes"], "71")
            self.assertEqual(sprite["texturefile"], f"gfx/interface/icons/{NS}classes_{size}.dds")
            data = (MOD / sprite["texturefile"]).read_bytes()
            pitch = 71*w*4
            self.assertEqual(data[:4], b"DDS ")
            self.assertEqual(unpack_from("<III", data, 12), (h, 71*w, pitch))
            self.assertEqual(len(data), 128+h*pitch)
            rows = [data[i:i+pitch] for i in range(128, len(data), pitch)]
            self.assertEqual(sha256(b"".join(row[:-w*4] for row in rows)).hexdigest(), original)
            self.assertEqual(sha256(b"".join(row[-w*4:] for row in rows)).hexdigest(), station)

    def test_reserve_icons(self):
        gfx = MOD / "interface" / (NS+"reserve.gfx")
        sprites = [fields(n) for n in walk(parsed(read(gfx), gfx.name)) if n[1] == "spriteType"]
        resources = MOD / "common/strategic_resources" / (NS+"reserve.txt")
        names = {n[1] for n in parsed(read(resources), resources.name)}
        self.assertEqual(names, {NS+"reserve_"+str(n) for n in range(1,31)})
        root = "gfx/interface/icons/"
        expected = {prefix+n+s: f"{root}resources/{n}{s}.dds"
                    for n in names for s in ("", "_grey")
                    for prefix in ("GFX_resource_", "GFX_text_resource_", "GFX_text_")}
        for name in names:
            for variant in ("cost_add", "cost_mult", "produces_add", "produces_mult",
                            "upkeep_add", "upkeep_mult"):
                expected[f"GFX_mod_{name}_{variant}"] = f"{root}modifiers/mod_{NS}reserve_{variant}.dds"
            expected[f"GFX_mod_resource_{name}_mult"] = expected[f"GFX_mod_{name}_produces_mult"]
            expected[f"GFX_mod_{name}_logistics_mult"] = expected[f"GFX_mod_{name}_upkeep_mult"]
        self.assertEqual(len(sprites), 180 + 240)
        self.assertEqual({s["name"]:s["texturefile"] for s in sprites}, expected)
        textures = set(expected.values())
        actual = {p.relative_to(MOD).as_posix() for folder in ("resources", "modifiers")
                  for p in (MOD / root / folder).rglob("*.dds")}
        self.assertEqual(actual, textures)
        source = ROOT / "Instruments/RBG_SSM/templates/reserve"
        for suffix, variant in (("", "color"), ("_grey", "grey")):
            original = (source / (variant + ".dds")).read_bytes()
            for name in names:
                path = MOD / root / "resources" / f"{name}{suffix}.dds"
                self.assertEqual(path.read_bytes(), original, path.name)
        images = set()
        for texture in textures:
            data = (MOD / texture).read_bytes()
            size = 34 if "/resources/" in texture else 45
            self.assertEqual(data[:4], b"DDS ")
            self.assertEqual(unpack_from("<III", data, 12), (size, size, 4*size))
            self.assertEqual(len(data), 128 + size*size*4)
            self.assertEqual((min(data[131::4]), max(data[131::4])), (0, 255))
            images.add(data[128:])
        self.assertEqual(len(images), 8)

    def test_language(self):
        files = [*MOD.glob("interface/*.gui"), *MOD.glob("common/button_effects/*.txt"),
                 *MOD.glob("common/scripted_loc/*.txt"), *MOD.glob("events/*.txt")]
        texts = "\n".join(read(f) for f in files)
        labels = set(re.findall(r'(?:buttonText|text|title|custom_tooltip|localization_key) = "?(' + NS + r'\w+)',texts))
        selectors = set(re.findall(r'name = (' + NS + r'get_\w+)', texts))
        gfx = MOD / "interface" / (NS+"icons.gfx")
        parse_text(read(gfx),SYNTAX,gfx.name,role="template")
        icons = set(re.findall('name = "GFX_text_(' + NS + r'\w+)"',read(gfx)))
        self.assertIn(NS+"warning", icons)
        self.assertEqual(len(icons),130)
        self.assertIn(NS+"defense_class", icons)
        previous = None
        for lang in ("english", "russian"):
            entries = {}
            for file in (MOD / "localisation" / lang).glob("*.yml"):
                self.assertTrue(file.read_bytes().startswith(b"\xef\xbb\xbf"))
                raw = read(file).splitlines()
                self.assertEqual(raw[0], "l_"+lang+":")
                for line in raw[1:]:
                    pattern = NS + r'\w+'
                    if file.name == NS + "menu_l_" + lang + ".yml":
                        pattern += (r'|mod_shipsize_' + NS + r'template_\d\d_build_speed_mult'
                                    r'|mod_' + NS + r'order_\d\d_\w+_cost_add')
                    key, value = re.fullmatch(r' (' + pattern + r'): "(.*)"',line).groups()
                    self.assertNotIn(key,entries)
                    entries[key] = value
            if previous is not None:
                self.assertEqual(entries.keys(), previous)
            previous = entries.keys()
            for kind, frame in ((1, 27), (8, 26)):
                self.assertEqual(entries[NS+f"kind{kind}_icon"], f"£{NS}defense_class|{frame}£")
            for j in range(1, 31):
                self.assertEqual(entries[NS+f"arm{j}_icon"], f"[event_target:{NS}player.{NS}get_arm{j}_icon]")
            price_tip = entries[NS+"price_tip"]
            for key in ("BASE", "ship_components", "ship_sections"):
                self.assertIn("$"+key+"$", price_tip)
            self.assertNotIn("$STARBASE_MODULES$", price_tip)
            weight = entries[NS+"arm_weight_text"]
            self.assertIn("$MOD_STARBASE_DEFENSE_PLATFORM_CAPACITY_ADD$", weight)
            for field in ("ui_weight", "v_extra", "v_limit"):
                self.assertIn("[event_target:"+NS+"player."+NS+field+"]", weight)
            summary = entries[NS+"defense_summary_tip"]
            self.assertIn("$USED$", summary)
            self.assertIn("$"+NS+"defense_room$", summary)
            self.assertIn("$QUEUE$", entries[NS+"status_defense_mismatch"])
            for field in ("v_used", "v_limit", "v_extra"):
                self.assertIn("[event_target:"+NS+"player."+NS+field+"]", summary)
            for field in ("v_extra", "v_free"):
                self.assertIn("[event_target:"+NS+"player."+NS+field+"]", entries[NS+"status_defense_short"])
            self.assertIn("[event_target:"+NS+"player."+NS+"v_free]", entries[NS+"free_slots"])
            values = "\n".join(entries.values())
            messages = read(MOD / "common/scripted_effects" / (NS+"orders.txt"))
            variables = set(re.findall(r"type = name localization = (" + NS + r"\w+) scope =", messages))
            self.assertEqual(variables, {NS+"completed_base", NS+"order_system"})
            self.assertFalse((labels | set(re.findall(r'\$(' + NS + r'\w+)\$',values))) - entries.keys() - variables)
            self.assertEqual(icons, set(re.findall('£(' + NS + r'\w+)(?:\|[1-9]\d*)?£',values)))
            self.assertEqual(selectors, set(re.findall(r'\.(' + NS + r'get_\w+)\]',values)))


if __name__ == "__main__":
    unittest.main()

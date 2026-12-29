"""Read the editor inputs with the repository's Stellaris parser."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MOD = ROOT / "RBG_SSM/mod"
MOD_4K = ROOT / "RBG_SSM_4K/mod"
WORK = ROOT / "TMP/RBG_SSM"
WORK_4K = WORK / "4k"
PARSER = HERE.parent / "Stellaris_Parser"
sys.path[:0] = [str(PARSER), str(HERE.parent / "Document_Package")]
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.ordered_json import project
from stellaris_parser.script.syntax import load_syntax

syntax = load_syntax(*(PARSER / "stellaris_parser/config" / (key + ".json")
                       for key in ("lexical", "constructs", "logical_operators")))
PROFILE = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
GAME = Path(PROFILE["game"])
ESS_4K = PROFILE["ess_4k"]
STATIONS_VERSION = "0.4.0"


def trial_path(reserve=True, soviet=True, stations=False):
    suffix = ("" if reserve else "_plain") + ("" if soviet else "_vanilla")
    name = "stations_" + STATIONS_VERSION.replace(".", "") if stations else "refinement_030"
    return WORK_4K / (name + suffix) / "mod"


def source(path, keys=None, *, root=GAME, work=WORK):
    # Only direct fields are needed. No evaluation of game rules or scripted calls.
    raw = (root / path).read_text(encoding="utf-8-sig")
    doc = parse_text(raw, syntax, path, role="template")
    if keys:
        records = [[obj.key.raw, project(field, path)] for obj in doc.items
                   if getattr(getattr(obj, "key", None), "raw", None) in keys
                   for field in obj.value.items
                   if getattr(getattr(field, "key", None), "raw", None) == "icon"]
    else:
        records = [project(node, path) for node in doc.items]
    cache = work / "inputs" / (Path(path).name + ".json")
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    return raw, json.loads(cache.read_text(encoding="utf-8"))


def one(rows, key):
    result, = [entry for entry in rows if entry[1] == key]
    return result


def fields(entry):
    return {x[1].lower(): x[3].strip('"') for x in entry[3][1]
            if isinstance(x, list) and x[0] == "=" and isinstance(x[3], str)}


def catalog(work=WORK):
    _, data = source(PROFILE["sprites"], work=work)
    textures = {}
    for entry in one(data, "spriteTypes")[3][1]:
        obj = fields(entry)
        if "name" in obj and "texturefile" in obj:
            textures[obj["name"]] = obj["texturefile"]
    icons = {}
    for path, names in PROFILE["catalog"].items():
        _, rows = source(path, names, work=work)
        for name in names:
            icon, = [row[3].strip('"') for key, row in rows if key == name]
            if not (GAME / textures[icon]).is_file():
                raise FileNotFoundError(f"{name}: {icon}")
            icons[name] = icon
    return icons


def window(parent, name):
    found, = [row for row in parent[3][1] if row[1] == "containerWindowType"
              and fields(row).get("name") == name]
    return found


def window_parts():
    raw, entries = source(PROFILE["window"])
    base = window(one(entries, "guiTypes"), "starbase_view")
    tab = window(base, "starbase_tab")
    label = next(item for item in window(tab, "modules_info")[3][1]
                 if item[1] == "instantTextBoxType" and fields(item).get("name") == "modules_label")
    # Patch only the host's clipping, leave space for the entry and insert two groups.
    lines = raw.splitlines(keepends=True)
    def change(element, key, old, new):
        field = one(element[3][1], key)
        at = field[5] - 1
        if field[3] != old or lines[at].count(old) != 1:
            raise ValueError(f"Unexpected host field {key} at {at + 1}")
        lines[at] = lines[at].replace(old, new)
    change(base, "clipping", "yes", "no")
    lines[one(tab[3][1], "name")[5] - 1] += "\t\t\tclipping = no\n"
    change(label, "maxWidth", "270", "145")
    grid = one(window(tab, "modules_info")[3][1], "gridBoxType")[5] - 1
    end = window(base, "defenses_tab")[5] - 1
    while not lines[end - 1].strip():
        end -= 1
    if lines[end - 1].strip() != "}":
        raise ValueError("Unexpected command tab boundary")
    return "".join(lines[:grid]), "".join(lines[grid:end - 1]), "".join(lines[end - 1:])


def ess_window_parts(deep_button=""):
    """Use only ESS's main window. Its separate purchase panel stays in ESS."""
    raw, entries = source(ESS_4K["source"], root=ROOT, work=WORK_4K)
    gui = one(entries, "guiTypes")
    base = window(gui, "starbase_view")
    side = window(gui, "starbase_side_view")
    tab = window(base, "starbase_tab")
    header = window(tab, "modules_info_header")
    grid = window(tab, "modules_info")
    lines = raw.splitlines(keepends=True)

    def before_close(parent, following):
        children = parent[3][1]
        previous = children[children.index(following) - 1]
        index = following[5] - 2
        while not lines[index].strip():
            index -= 1
        if lines[index].strip() != "}" or index < previous[5]:
            raise ValueError("Unexpected ESS window boundary")
        return index

    if gui[3][1] != [base, side] or fields(base).get("clipping") != "no":
        raise ValueError("Unexpected ESS 4K host structure")
    if tab[3][1][tab[3][1].index(grid) - 1] != header:
        raise ValueError("The ESS modules header must precede the scrolling grid")
    if deep_button:
        buildings = window(tab, "buildings_info")
        if tab[3][1][tab[3][1].index(buildings)-1] != window(tab, "buildings_info_header"):
            raise ValueError("Unexpected ESS buildings header")
        index = before_close(tab, buildings)
        lines[index] = deep_button + lines[index]
    launch = before_close(tab, grid)
    end = before_close(gui, side) + 1
    return ("guiTypes = {\n" + "".join(lines[base[5]-1:launch]),
            "".join(lines[launch:end]) + "}\n")

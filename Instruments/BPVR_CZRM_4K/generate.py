"""Render the CZRM 4K release and optionally build the full personal copy."""

import argparse
import itertools
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PACKAGE = ROOT / "BPVR_CZRM_4K"
LOCAL = ROOT / "Personal" / PACKAGE.name
GUI = Path("interface/zz_bpv_planet_view.gui")
PRESETS = Path("_presets/PIF_More_Secondary_Zones_and_Building_Slots")
DEFAULT = (5, 24, 12, 20)
PERSONAL = (30, 120, 24, 60)
OPTIONS = ((3, 5, 10, 20, 30), (12, 24, 48, 96, 120), (6, 12, 18, 24), (4, 8, 20, 40, 60))


def profile_name(s, g, ms, r):
    suffix = "_default" if (s, g, ms, r) == DEFAULT else ""
    return f"S{s:02}_G{g:03}_MS{ms:03}_R{r:03}{suffix}"


def layout(s, g, ms, r):
    # Round pitches first so the final button always fits in the scroll content.
    city, secondary, lower = (g + 5) // 6, (ms + 5) // 6, (r + 3) // 4
    top = max(475, 63 + 18 + city * 94, 63 + s * (secondary * 94 + 4 + 18))
    bottom = max(504, 99 + lower * 94 + 18)
    return dict(zones=s, city_rows=city, secondary_rows=secondary, lower_rows=lower,
                main_height=top, lower_height=bottom, lower_pitch=bottom + 18,
                main_markers=(top - 306) // 18, lower_markers=(bottom - 342) // 18)


def render(template, values):
    header, body = template
    header = re.sub(r"{{(\w+)}}", lambda match: str(values[match[1]]), header)
    return (header + body).encode("utf-8")


def index_row(name, options, values):
    folder = (PRESETS / name).as_posix()
    numbers = (*options, values["city_rows"], values["secondary_rows"], values["lower_rows"],
               values["main_height"], values["lower_height"], values["lower_pitch"],
               values["main_markers"], values["lower_markers"], 3 * values["lower_pitch"])
    return f"| [`{name}`]({folder}) | " + " | ".join(map(str, numbers)) + " |"


def personal_files():
    profile = profile_name(*PERSONAL)
    descriptor = (PACKAGE / "descriptor.mod").read_bytes()
    name = re.search(rb'(?m)^name="([^"]+)"', descriptor)[1]
    custom_name = name + b" (custom)"
    for source in PACKAGE.rglob("*"):
        if not source.is_file():
            continue
        relative = source.relative_to(PACKAGE)
        if relative == GUI:
            source = PACKAGE / PRESETS / profile / GUI
        content = source.read_bytes()
        if relative == Path("descriptor.mod"):
            content = re.sub(rb"(?m)^remote_file_id=.*\n?", b"", content)
            content = content.replace(name, custom_name, 1)
        elif source.name in ("README_EN.md", "README_RU.md"):
            title, body = content.split(b"\n", 1)
            body = body.replace(b"**" + name + b"**", b"**" + custom_name + b"**")
            content = title.rstrip().replace(name, custom_name) + f" · {profile}\n".encode("utf-8") + body
        yield LOCAL / relative, content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare generated files without writing")
    parser.add_argument("--local", action="store_true", help="Also build the full mod under Personal")
    args = parser.parse_args()

    def output(path, content):
        if args.check:
            if path.read_bytes() != content:
                raise ValueError(f"Unexpected content: {path}")
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(content)

    source = (HERE / "planet_view.gui.in").read_text(encoding="utf-8")
    header, body = source.split("guiTypes = {", 1)
    template = header, "guiTypes = {" + body
    rows = []
    expected = set()
    for options in itertools.product(*OPTIONS):
        name = profile_name(*options)
        values = layout(*options)
        content = render(template, values)
        expected.add(name)
        output(PACKAGE / PRESETS / name / GUI, content)
        if options == DEFAULT:
            output(PACKAGE / GUI, content)
        rows.append(index_row(name, options, values))

    actual = {p.name for p in (PACKAGE / PRESETS).iterdir()}
    if len(expected) != 500 or expected != actual:
        raise ValueError(f"Unexpected preset set: {sorted(actual ^ expected)}")
    for language in ("RU", "EN"):
        index = f"PIF_PRESET_INDEX_{language}.md"
        heading = (HERE / (index + ".in")).read_text(encoding="utf-8").rstrip()
        output(PACKAGE / index, (heading + "\n" + "\n".join(rows) + "\n").encode("utf-8"))
    print(f"{'Checked' if args.check else 'Built'} {len(rows)} presets, two indexes, {profile_name(*DEFAULT)}")
    if args.local:
        for path, content in personal_files():
            output(path, content)
        print(f"Personal: {profile_name(*PERSONAL)} in {LOCAL}")


if __name__ == "__main__":
    main()

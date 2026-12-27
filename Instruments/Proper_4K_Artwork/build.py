"""Assemble a 4K candidate from a released mod, approved artwork and verified trait icons."""
import argparse
from pathlib import Path
import shutil

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[2]
PROJECTS = {
    "PDE": ("(Cheat/Debug) Planetary Deposits Editor", "2.2.1", "cdpd_decision_editor", "2.2.1"),
    "PCE": ("Planetary Capacity Extender", "2.0.2", "interface/pce_decision_new_tier", "2.0.2"),
    "RB_LE": ("Leader Editor", "1.1.1", "rb_le_decision_personnel_department", "1.1.1"),
}
ORIGINALS = {
    "pce_capacity_extension": "interface/pce_menu_planning_center",
    "pce_team_assembly": "interface/pce_team_assembly",
    "pce_multilayered_cities": "deposits/pce_multilayered_cities_v2",
    "pce_biosphere_layers": "deposits/pce_biosphere_layers_v2",
    "pce_modular_quarters": "deposits/pce_modular_quarters_v2",
    "pce_habitat_airlock_workshops": "deposits/pce_habitat_airlock_workshops_v3",
    "pce_habitat_brood_compartments": "deposits/pce_habitat_brood_compartments_v3",
    "pce_habitat_galleries_of_the_order": "deposits/pce_habitat_galleries_of_the_order_v3",
    "rb_le_personnel_department": "rb_le_personnel_department_intake",
    "rb_le_experience": "rb_le_experience_album_v2",
    "rb_le_veteran_traits": "rb_le_veteran_traits_v2",
    "rb_le_destiny_traits": "rb_le_destiny_traits_peacekeeper",
}
LANCZOS = Image.Resampling.LANCZOS


def texture(project, artwork, path):
    kind = path.parent.name
    if kind == "decisions":
        source = PROJECTS[project][2]
    else:
        source = ORIGINALS.get(path.stem, ("deposits/" if kind == "deposits" else "") + path.stem)
    with Image.open(artwork / (source + ".png")) as original:
        image = original.convert("RGBA")
        if kind == "event_pictures":
            if project != "PCE":
                image = image.convert("RGB")
            image.resize((810, 270), LANCZOS).save(path, "DDS")
        elif kind == "decisions":
            image.resize((81, 81), LANCZOS).save(path, "DDS")
        elif kind == "deposits":
            ImageOps.fit(image, (176, 135), LANCZOS).save(path, "DDS")
        else:
            raise ValueError(f"Unexpected texture {path}")


def assemble(project, out, traits):
    name, version, _, version_4k = PROJECTS[project]
    release = ROOT / project
    if project == "RB_LE":
        release /= "mod"
    descriptor = (release / "descriptor.mod").read_text("utf-8-sig")
    if f'version="{version}"' not in descriptor or f'name="{name}"' not in descriptor:
        raise ValueError(f"Review the source edition for {project}")
    artwork = ROOT / "docs" / project / "artwork"
    cover = ROOT / "docs" / (project + "_4K") / "artwork/workshop_cover.png"
    out.mkdir(parents=True, exist_ok=False)
    for file in sorted(release.rglob("*")):
        if not file.is_file() or file.name in ("descriptor.mod", "thumbnail.png"):
            continue
        dest = out / file.relative_to(release)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if file.parent.name == "rb_le_traits":
            shutil.copyfile(traits / file.name, dest)
        elif file.suffix != ".dds" or file.parent.name == "city_sets":
            # Proper 4K UI already scales the room with the live portrait.
            shutil.copyfile(file, dest)
        else:
            texture(project, artwork, dest)
    if project == "PCE":
        shutil.copyfile(cover, out / "thumbnail.png")
    else:
        with Image.open(cover) as image:
            image.resize((512, 512), LANCZOS).save(out / "thumbnail.png")
    (out / "descriptor.mod").write_text(f'''name="{name} 4K"
version="{version_4k}"
picture="thumbnail.png"
tags={{
    "Utilities"
}}
dependencies={{
    "UI Overhaul Dynamic"
    "UI Overhaul Dynamic - Improved Text"
    "Proper 4K UI (x1.8) for UIOD"
}}
supported_version="v4.6.*"
''', encoding="utf-8", newline="\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project", choices=PROJECTS)
    cli.add_argument("--work", type=Path, required=True, help="New candidate directory under TMP/<project>_4K")
    cli.add_argument("--traits", type=Path, help="Verified 43 px Leader Editor candidate directory")
    args = cli.parse_args()
    dest = args.work.resolve()
    if not dest.is_relative_to(ROOT / "TMP" / (args.project + "_4K")):
        cli.error("Use a new directory inside the project's TMP directory")
    traits = None
    if args.project == "RB_LE":
        if not args.traits:
            cli.error("Leader Editor requires --traits")
        traits = args.traits / "gfx/interface/icons/rb_le_traits"
        expected = ROOT / "RB_LE/mod/gfx/interface/icons/rb_le_traits"
        if {p.name for p in traits.glob("*.dds")} != {p.name for p in expected.glob("*.dds")}:
            cli.error("The trait inventory differs from the release")
        for icon in traits.glob("*.dds"):
            with Image.open(icon) as img:
                if img.size != (43, 43) or img.format != "DDS" or not img.getbbox():
                    cli.error(f"Invalid 4K icon {icon}")
    assemble(args.project, dest, traits)
    print(f"{args.project} 4K: {len(list(dest.rglob('*.dds')))} textures in {dest}")

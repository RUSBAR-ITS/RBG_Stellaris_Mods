# FEL 0.0.2 — The Artificial Star

## Contents

- [Purpose](#purpose)
- [Perk icon](#perk-icon)
- [Mod cover](#mod-cover)
- [Build and verification](#build-and-verification)

## Purpose

**Addendum to [specification 0.0.1](TZ_EN.md) approved on 22 December 2026.** [Русская версия](TZ_ARTWORK_RU.md)

Show the scientists of a young civilization creating their own artificial sun. Both illustrations frame the star between two open hands. Exclude ancient ruins, recovered artifacts and copies of alien technology.

The change is visual only. Preserve the name and text of Heirs of the Ancients, requirements, mechanics, localizations, interface layout and `supported_version="v4.6.*"`. Do not register the mod with the game or publish it.

[Icon source](artwork/fel_artificial_star.png) · [Cover source](artwork/fel_cover.png) · [Imagegen prompts](artwork/fel_artwork_prompts.json)

## Perk icon

- Two open hands wear dark technical gloves with silver details. Reflected gold light separates the fingers from the deep blue space behind them.
- An artificial star with a white core and golden-orange corona shines between the palms. Aim for a diameter of 40–45% of the icon width. Two thin magnetic confinement rings carry turquoise lights.
- Keep the hexagonal silhouette with transparent corners. Both hands, the star and the rings should be recognizable at 52×60 pixels. No lettering.
- Replace `gfx/interface/icons/ascension_perks/fel_ap_heirs_of_the_ancients.dds`. Preserve the BGRA8 format with alpha and the `GFX_fel_ap_heirs_of_the_ancients` binding.

## Mod cover

Create a square illustration for the launcher and mod page. Seen from the observation deck of an orbital complex, the artificial sun ignites for the first time inside a ring assembly. A researcher in the foreground raises both hands to the panoramic window. Perspective places the distant star between the palms. Scientists of other species watch nearby. Space and a planet appear behind the installation.

Set the gold title at the bottom in two lines. The first line reads **FALLEN EMPIRES** and the larger second line reads **LEGACY**. Deliver the cover as a 512×512 image at `FEL/mod/thumbnail.png`. Set `picture="thumbnail.png"` in `descriptor.mod` and bump the version to `0.0.2`.

## Build and verification

1. Keep permanent artwork sources outside the package. Update the build in `Instruments/FEL/` to reproduce both images without restoring the previous tower icon.
2. Inspect both compositions, the 52×60 icon and the title on a reduced cover. Check the DDS format, transparent corners, PNG dimensions, descriptor reference and package contents.
3. Repeat the build, compare outputs and run the existing FEL checks. Compare gameplay scripts and localizations to version 0.0.1. Update the changelog and instructions in both languages.
4. Once the user separately requests registration, they will check the cover in the launcher and the icon in both the available and selected perk lists. In-game verification remains pending until then.

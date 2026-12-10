# BPVR_CZRM 2.0.0 — presets for PIF_MZBS 2.0.1

## Contents

- [Profiles and active layout](#profiles-and-active-layout)
- [Lower card dimensions](#lower-card-dimensions)
- [Documentation and version](#documentation-and-version)
- [Verification](#verification)
- [Compatibility with the 4.6 series](#compatibility-with-the-46-series)

## Profiles and active layout

Approved specification. For Stellaris `v4.6.1` and UI Overhaul Dynamic, provide one visual profile per combination of the four PIF_MZBS 2.0.1 categories. Use the preset directories and their contents to identify the available settings and the `_default` option. [MZBS presets](../../PIF_MZBS/_presets/)

| Name component | Setting | Values |
|---|---|---|
| S | Secondary zones in the main district | 3, 5, 10, 20, 30 |
| G | Buildings in the government zone | 12, 24, 48, 96, 120 |
| MS | Buildings per main district secondary zone | 6, 12, 18, 24 |
| R | Buildings per resource or specialized zone | 4, 8, 20, 40, 60 |

Ship 500 profiles (5 × 5 × 4 × 5). Replace the old directories within the existing preset structure. Only the combination of all four defaults receives the `_default` suffix. Install a byte-identical copy of the `S05_G024_MS012_R020_default` GUI in the mod root. MZBS sets the gameplay limits. CZRM sizes the interface.

## Lower card dimensions

Keep six building slots per row in each upper grid, four in the lower grid, three lower cards per row and five district markers per row. Use the existing CZRM variables. The content height changes within the lower scroll viewport. Preserve the dimensions of the window and its viewports and keep the upper and lower district areas independently scrollable.

The table uses GUI units. Building rows equal `ceil(R / 4)`. The first row starts at Y = 55, with a pitch of 52 and 10 units of bottom padding. District markers start at Y = 190 with a pitch of 10. Nine full marker rows require a minimum height of 280. Card height therefore equals `max(280, 55 + 52 × building rows + 10)`. Card pitch is the card height plus 10, and full marker rows equal `floor((height − 190) / 10)`. With the standard reserve of three card rows, the scroll grid height equals three times the card pitch.

| R | Building rows | Card height | Vertical card pitch | District marker rows | Scroll grid height |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 280 | 290 | 9 | 870 |
| 8 | 2 | 280 | 290 | 9 | 870 |
| 20 | 5 | 325 | 335 | 13 | 1005 |
| 40 | 10 | 585 | 595 | 39 | 1785 |
| 60 | 15 | 845 | 855 | 65 | 2565 |

Calculate the upper card for each profile from its S, G and MS values using the existing slot pitch of 52. In the default profile the government zone takes four rows. Each of the five secondary zones takes two rows. The upper card and its scroll content are both 615 units tall and fit 44 marker rows. [Active CZRM layout](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

## Documentation and version

Update the shipped and repository CZRM guides, index of 500 combinations, variable tables, manual calculation examples and changelogs. Provide the current guides and indexes in Russian and English with `_RU` and `_EN` suffixes. Preserve navigation through the existing Markdown entry points. Identify the active profile and custom layouts in worked examples. Keep historical figures attributed to their releases in changelogs and previous specifications. Update the two PIF_MZBS preset guides to identify support for 60 buildings in CZRM 2.0.0.

Set `2.0.0` in `descriptor.mod` and the existing local `BPVR_CZRM.mod` launcher descriptor. Preserve the UI Overhaul Dynamic dependency, the `v4.6.1` game target, Workshop ID and local mod path.

## Verification

- Match all 500 profile names to the MZBS combinations. Check the GUI values and matching rows in both indexes. Verify the unique default and compare its GUI with the root file byte for byte.
- Independently verify the upper and lower grids, card heights, pitches, marker rows and scroll grid height for each profile. At viewport heights of 244 and 284, verify that the last building slot in the third row of cards can be reached, including for R = 60. Compare the shared widget layout with the previous release.
- Check descriptor versions and paths, documentation links, contents and labels for worked examples.
- In game, the user checks selection of slots 20 and 60 with the respective matching gameplay and GUI presets, scrolling to the final lower card, and access to the fifth specialization with the default profile.

## Compatibility with the 4.6 series

For CZRM 2.0.1, set `supported_version="v4.6.*"` and install an exact copy of `S05_G024_MS012_R020_default` in `BPVR_CZRM/interface/`. Keep all 500 profiles and the UI Overhaul Dynamic dependency. Cross-check the profiles against the MZBS 2.1.0 options and compare the active layout with the default. The user playtests both mods together on Stellaris v4.6.2 and publishes the default layout. Restore `S30_G120_MS024_R060` after the user confirms publication.

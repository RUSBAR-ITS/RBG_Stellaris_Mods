# RBG_SSM and RBG_SSM_4K — Expanded Starbase Slots integration

## Contents

- [Builds and dependencies](#builds-and-dependencies)
- [Starbase window](#starbase-window)
- [Launch diagnosis and effect depth](#launch-diagnosis-and-effect-depth)
- [Scope](#scope)
- [Checks](#checks)

**[ESS 4K](../RBG_SSM_4K/README_EN.md) portion implemented** · [Русский](TZ_ESS_RU.md) · [Editor 0.0.2](TZ_EDITOR_EN.md)

The user requested the 4K version. Standard version 0.0.3 remains a draft. The 0.0.2 distribution and its registration remain unchanged.

## Builds and dependencies

First integrate the editor with both ESS 1.0.0 variants for Stellaris 4.6.2 (9281), `supported_version="v4.6.*"`. Investigation of alternative name input belongs to the next stage.

| Distribution | Version | Required dependency | Load order |
|---|---|---|---|
| `RBG_SSM/mod/` | 0.0.3 | [Expanded Starbase Slots](../../RBG_ESS/mod/descriptor.mod) | UI Overhaul Dynamic → ESS → SSM |
| `RBG_SSM_4K/mod/` | 0.0.1 | [Expanded Starbase Slots 4K](../../RBG_ESS_4K/mod/descriptor.mod) | UI Overhaul Dynamic → UI Overhaul Dynamic - Improved Text → Proper 4K UI (x1.8) for UIOD → ESS 4K → SSM 4K |

Load SSM after ESS in each pair. The player chooses one pair per playset. Each SSM build ships the complete editor logic with shared `rbg_ssm_*` identifiers. The 4K variant works without standard SSM. Objects unique to the 4K build use `rbg_ssm_4k_`.

Keep the name `RBG_SSM - Space Station Manager` and call the second build `RBG_SSM_4K - Space Station Manager 4K`. Use the matching ESS name in `dependencies` in both descriptors of each build. Update the external `RBG_SSM.mod` registration and create `RBG_SSM_4K.mod` pointing to `RBG_SSM_4K/mod`. The user controls playsets and load order. Publishing is outside this task.

## Starbase window

Use the [ESS](../../RBG_ESS/mod/interface/starbase_view.gui) and [ESS 4K](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui) layouts. The shared parser identified 18 and 2 top-level definitions respectively. Derive only `starbase_view` from the corresponding ESS build. Dependencies supply `starbase_side_view`, slot templates and all other definitions. Remove the old full `interface/starbase_view.gui` replacement from SSM. Use `interface/zz_rbg_ssm_starbase_view.gui` and `interface/zz_rbg_ssm_4k_starbase_view.gui`.

| Parameter | Standard | 4K |
|---|---|---|
| Preserve ESS window size | 990 × 880 | 1782 × 1584 |
| Module and building slots | 10 per row, pitch 60 | 10 per row, pitch 108 |
| Editor size | 660 × 602 | 1188 × 1084 |
| Editor position | To the right of the window on the Command tab | Same placement at 1.8 UI scale |

Place Templates at the right of the Modules heading in `modules_info_header`, outside the scrolling grid. Use suitable margins and native fonts for each version. Preserve the Bureau button, technical upgrade cover, regular upgrades, both scrollable grids, modifiers, queue and other ESS tabs. Closing the editor returns the player to the same station. Check opening the construction list and editor in sequence in the right-hand area.

Keep access limited to owned regular starbases in single-player campaigns. Include selection via the station fleet as recorded in the local Bureau log. Hide the SSM entry on orbital rings, deep space citadels and waystations.

## Launch diagnosis and effect depth

For the Stellaris 4.6.2 launch on 2026-12-26 at 3840 × 2400, `dlc_load.json` lists both ESS 4K 1.0.0 and standard SSM 0.0.2. Their files define two versions of `starbase_view`. Only the SSM version contains the `rbg_ssm_launch` button and `rbg_ssm_panel`. The ESS 4K version contains the Bureau and ESS grids. The log does not identify which version was displayed. Verify that the Bureau and Templates are available in one window. The [RBG_SSM_4K 0.0.2 specification](TZ_PLATFORM_DESIGN_EN.md) covers Check designs, name input research in SSM and the visibility checkbox.

At 00:56:01, `error.log` reported a limit of five levels during effect initialization. The previous-record button calls `rbg_ssm_request`, `rbg_ssm_navigate`, `rbg_ssm_load`, `rbg_ssm_restore` and `rbg_ssm_copy_record`. The next and new record buttons reach the same depth, including the recalculation path through `rbg_ssm_refresh` and `rbg_ssm_scan`. The launch button reaches four levels. The log does not establish that the error hid the button.

Limit both builds to four scripted effect calls from any button. Generate the navigation request directly in the three handlers, preserving action values and confirmation of unsaved changes. Remove the redundant wrapper. Keep editor behavior and the saved record format unchanged.

## Scope

- Preserve the 0.0.2 features including six designs with native icons, ten empire records, up to 100 positions per record, five visible rows, in-template counts and current name input. Template capacity is independent of ESS slots.
- Keep ESS source files, technical hulls, tiers, events, Bureau and capacity settings in their respective dependencies. Leave both ESS projects and their external descriptors unchanged.
- Extend the [build tool](../../Instruments/RBG_SSM/README_EN.md) with both UI variants. Process the ESS and game inputs through Stellaris Parser. Separate transient JSON and trial builds for each variant under `TMP/RBG_SSM/`. Update instructions, changelogs and affected object lists for both versions in Russian and English.
- Defer changes to renaming, the keyboard and button behavior. Limit call depth changes to the above navigation paths. Purchases, installation, cost, time and automatic profile selection are outside this iteration.

## Checks

1. Build both variants from a clean working directory and check reproducibility. Verify manifests, dependencies, paths, RU and EN localization, button bindings, icons and identical shared editor logic.
2. Confirm that each distribution defines a single `starbase_view` window. Compare against its ESS source after removing the SSM insertions. Check grids, pitch, scrolling, entry position, Bureau and technical upgrade cover controls. Verify the absence of the previous vanilla override and duplicated ESS logic.
3. Run the 0.0.2 synthetic scenarios on both variants. Distinguish ESS and SSM actions when checking button handlers.
4. The player tests each pair separately in game at 100% game scale. Target 1920 × 1080 for standard and 3840 × 2160 and 3840 × 2400 for 4K. Check the Bureau, slot 11 and scrolling, ordinary construction before and after opening the editor, closing the panel, switching tabs and control overlap.
5. Build the [two-Shipyard example](TZ_EDITOR_EN.md#checks), save it, open it from another starbase and after reloading the campaign. Check slots, icons and counts. Verify unchanged capacity, equipment, queue and resources. Check other station types and `error.log`.
6. Statically check every SSM button call chain for cycles and a maximum depth of four. In game repeat previous, next and new record actions with a clean and a dirty draft. Check the fresh log for absence of `Max effects post init recursive depth` referencing SSM.

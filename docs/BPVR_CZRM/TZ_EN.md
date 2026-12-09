# BPVR_CZRM — porting Double Row updates to Stellaris 4.6

## Contents

- [Porting baseline](#porting-baseline)
- [Planet View changes](#planet-view-changes)
- [Verification](#verification)

## Porting baseline

Approved for version 1.1.1. The working baseline is `BPVR_CZRM` 1.1.0. The target is Stellaris v4.6.1 with UI Overhaul Dynamic. For each upstream Double Row change, identify its purpose and the corresponding CZRM widget. Express geometry changes through the existing `@BPV_…` settings. [CZRM layout](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

The author published a separate Double Row release for 4.3. Its relationship to the exact revision used to create CZRM still needs verification. Until the old GUI is available, differences between CZRM and current Double Row describe the two implementations. Establish their origin from the old source, current game UI and CZRM documentation. [Double Row for 4.3](https://steamcommunity.com/sharedfiles/filedetails/?id=3750735525) · [Current Double Row](https://steamcommunity.com/sharedfiles/filedetails/?id=3556222090)

## Planet View changes

| CZRM area | Agreed change |
|---|---|
| Arkship and planet actions | Port the related portrait, tab, arkship controls, decision progress and ideology widgets with their native names and bindings. |
| Population details | Update the current and wanted faction fields for 4.6. Adapt the surrounding row offsets to the statistics CZRM already displays. |
| Window geometry, resources and queue | Apply the new resolution-dependent sizes and anchors. Check the base window height of 940, the resource panel's base Y of 207 and the queue list's base height of 598. Retain CZRM's parameterized offsets. Port `alwaysTransparent = yes` on the invisible right-column background. |
| District cards | Preserve the two independently scrollable areas, vertical specialization stack and the 6 / 6 / 3 building columns. The earlier guide records the decision about `planet_district_entry_width_3`. Changes to template coverage, the number of lower card rows or the holdings tab require evidence from upstream history or a dependency in the current GUI. |

## Verification

Compare the names and hierarchy of ported widgets with Double Row and UI Overhaul Dynamic for 4.6. Check anchors for base, tall and wide windows, construction queue access and resource tooltips. Build all 500 shipped presets from the updated CZRM layout with their existing values. Check the root configuration and `S05_G024_MS012_R024_default` independently. [Preset index](../../BPVR_CZRM/PIF_PRESET_INDEX.md)

In game, check a regular colony and an arkship, faction details, and building and specialization selection after scrolling. Open the fifth specialization slot with the default MZBS preset. The user performs the in-game checks.

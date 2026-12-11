# RB_ST — boundaries between three battleship sections in the ship designer

## Contents

- [Purpose and section loadouts](#purpose-and-section-loadouts)
- [Checking the section boundaries](#checking-the-section-boundaries)
- [In-game result](#in-game-result)

## Purpose and section loadouts

Approved for RB_ST 0.0.4. Check how the Stellaris 4.6.2 ship designer with UI Overhaul Dynamic places three adjacent sections on a regular battleship when each section has 50 lower slots. This yields 150 lower slots on one ship. The upper grids contain the weapon mounts and are counted separately.

Add one RB_ST option to each of the bow, core and stern selectors, based on the artillery sections in `common/section_templates/battleship.txt`. Use their models, weapon mounts, costs and availability conditions. Give each test option a recognizable English and Russian name. The lower slot types identify each section by the letter in the corner of an empty slot.

| Section | Vanilla template | Upper grid | Lower grid |
|---|---|---|---|
| Bow | `BATTLESHIP_BOW_L2` | 2 L weapons | 50 small defensive S slots |
| Core | `BATTLESHIP_MID_L3` | 3 L weapons | 50 auxiliary A slots |
| Stern | `BATTLESHIP_STERN_L1` | 1 L weapon | 50 large defensive L slots |

## Checking the section boundaries

Verify the slot counts, the `bow`, `mid` and `stern` assignments and the original weapon mounts against the built mod files. Use the current UI Overhaul Dynamic layout and default fill order. For 50 slots, each lower grid should contain ten columns and five rows. [Designer calculation](VANILLA_CHANGES_EN.md#dimensions-and-fill-order)

In game at 3840 × 2400 and 200% UI scale, open a regular battleship. Select the test bow, core and stern in sequence, keeping the previously selected sections in place. Inspect both boundaries, S/A and A/L, in the final screenshot. Each section should have ten distinguishable columns. If cells overlap, record the boundary, how many columns are wholly or partly hidden and which section they belong to. Check whether a neighboring grid moves when a test section replaces a stock section. Record the outcome at each boundary, including the case where both grids fit.

## In-game result

Three screenshots of the same Katana battleship design show all three test sections installed. At the S/A boundary the right columns of the bow occupy the same area as the left columns of the core. At the A/L boundary the right side of the core overlaps the left side of the stern. The player observed that hovering brings the corresponding grid to the front. The screenshots show different slot letters at the same location with the same three sections selected.

At an effective resolution of 1920 × 1200, UI Overhaul Dynamic uses a cell pitch of 49 UI units, a section width of 251 and zero section spacing. Ten columns span 490 units of cell pitch. The calculated overlap is 239 units, or about five columns at each boundary. The screenshots do not establish whether a neighbor moved when sections were added individually or whether a component was saved in an overlapping cell. [Grid calculation](VANILLA_CHANGES_EN.md#dimensions-and-fill-order)

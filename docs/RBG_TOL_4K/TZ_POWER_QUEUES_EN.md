# Compact Outliner 4K 0.0.5 — power, construction queues and icon textures

## Contents

- [Scope](#scope)
- [Panel dimensions](#panel-dimensions)
- [Numeric fields](#numeric-fields)
- [Construction queues](#construction-queues)
- [Icon textures](#icon-textures)
  - [Frame dimensions](#frame-dimensions)
  - [Levels and corner badges](#levels-and-corner-badges)
  - [Bindings and build](#bindings-and-build)
- [Verification](#verification)

## Scope

Approved on 20 December 2026. [Русский](TZ_POWER_QUEUES_RU.md)

Agreed exception on 20 December 2026. Preserve game substitutions for flags, factions, situations, tabs, runtime artwork and small planet overlays. Size them through the available Outliner fields. Widen the entire field for inline icons. The template has no separate control over inline icon size.

The baseline is [version 0.0.4](TZ_WIDTH_SHIPYARD_EN.md). Widen the Outliner by 15%, enlarge numeric fields, place construction icons before progress bars and prepare textures for all Outliner icons at their actual display sizes.

After approval, update the [GUI](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui), [GFX](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx), local textures and associated shaders, both descriptors to 0.0.5 for Stellaris `v4.6.*`, the guide, changelog and Steam description in both languages. Update the bilingual inventory of affected templates and icons. Preserve dependencies, the launcher path, all 37 templates and engine bindings. Leave the playset, other mods, localisation and gameplay rules unchanged. Publishing is outside this task.

## Panel dimensions

Increase both widths by 15%, rounded to whole UI units. Keep the right edge fixed. Retain the standard row height of 44, background height of 42, group header height of 55 and current fonts. Use 40 × 40 for standalone row icons and status slots.

| Element | Below 6192 | From 6192 |
|---|---:|---:|
| Player and observer panels | 778 → 895 | 864 → 994 |
| List, background and full-row progress bar | 753 → 870 | 839 → 969 |
| Standard row container | 769 → 886 | 855 → 985 |
| Group and arkship headers | 760 → 877 | 846 → 976 |
| Settings and sorting X position | −796 → −913 | −882 → −1012 |

Keep a gap of 18 before the settings and sorting windows. Align tabs, show and hide positions, nested lists, scrolling, selection and click areas. Keep the extra labels in the wide layout and both lines of the observer row.

## Numeric fields

| Field | Current | Target |
|---|---:|---:|
| Starbase and arkship starbase power `military_power` | 102 | 132 |
| Fleet and arkship fleet power `offensive_power` | 94 | 132 |
| Fleet size and limit, including arkships `size_limit` | 106 | 170 |
| Army power `army_power` | 99 | 132 |
| Observer fleet power `fleet_power` | 118 | 132 |

Right-align power. Allow for the inline icon, spaces, separators and suffixes. Preserve the game's output, including the parenthesised value when present. At 4K keep at least 375 for the fleet name, 358 for the starbase, 345 for the shipyard and 360 for the planet. Retain all three fleet, two starbase and five planet status slots. Leave space for three army types with counters. Keep the observer's second-line values separate.

At 4K start the fleet name at X = 59. After the name field of 375 leave a gap of 3, then reserve 170 for fleet size and limit, 3 for spacing, 120 for statuses, 3 for spacing, 132 for power and 5 to the right edge of the background. Planet statuses occupy 200 and starbase statuses occupy 80. Allocate 73 per army group for an icon of 40, a gap of 2 and a counter of 31. Three groups with two gaps of 2 occupy 223. Check coordinates against the background width and account for the difference between the background and container.

## Construction queues

Follow Tiny Outliner by placing each operation's icon, a gap and its progress bar from left to right on one line. Centre them vertically. Give each icon a 40 × 40 area and fit the artwork and outline proportionally.

- Move building and army recruitment icons from above the bar in planet and arkship colony rows. On regular planets with the name starting at X = 59, reserve 239 units for three entries of 77 with gaps of 4. Allow 40 for the icon, 4 for the gap and 33 for the bar in each entry.
- In starbase rows, including those under Shipyards, enlarge shipyard, hatchery, module, building, defence platform and upgrade icons. On regular starbases with the name starting at X = 49, reserve 235 units. Plan for three groups of 75 with gaps of 5. Allow 40 for the icon, 4 for the gap and 31 for one or more progress bars. Use local bars sized for the number of concurrent jobs if necessary.
- Adjust the corresponding elements on arkship starbases, waystations and the separate shipyard row. Keep stockpile fields and independent ship queues. Avoid duplicating the icon when the engine provides multiple bars for one operation.
- Preserve `constructions`, `box`, `progress_bars`, entry order and tooltips. Use entries supplied by the game. Three groups are a layout test, with no new queue limit. Confine any compression of additional entries to the construction area and keep numbers and statuses clear. Retain the 6, 20 and 14 progress bar variants for starbases, shipyards and arkships respectively.

## Icon textures

Prepare local DDS files at final display sizes throughout the Outliner. Give each combination of artwork and size its own variant and reuse it in matching roles. At 100% UI scale each frame pixel maps to a single screen pixel. Set `scale = 1` or use the default unit scale. Prevent additional stretching through button dimensions or shaders.

**Reference case — the yellow house beside “Авангард”.** The first `GFX_outliner_status` frame currently goes from 15 × 15 in the game through 27 × 27 in Proper 4K UI to 35 × 35 at `scale = 1.2963`. Prepare all 11 statuses as a single 440 × 40 strip. Keep the door and window openings distinct, with clear roof slopes and a defined baseline.

### Frame dimensions

Use a 40 × 40 frame for standalone row icons with visible artwork measuring 36–38 on the longer side. Centre the frame at Y = 21, leaving 1 unit at the top and bottom inside the background. Preserve proportions, colour cues and highlighting. When the game selects frames by number, retain the indices, including empty and reserved positions. A fixed frame may have a standalone image if behaviour is preserved. Include arkship, civilian ship and observer rows.

| Use | Target frame and contents |
|---|---|
| Planet and starbase statuses, fleet statuses and AI debug statuses | 40 × 40. Separate sets of 11, 2 and 4 frames. The megastructure upgrade icon uses the second fleet status frame |
| Leading icons for fleets, transports and civilian ships | 40 × 40, 31 frames of `GFX_fleet_status_icon`. Retain green, blue and red states among the other variants |
| Starbases, shipyards, waystations, megastructures and network | 40 × 40, 16 station frames and a separate network. Keep visible starport artwork around 36 × 19. Provide a separate 40 × 40 frame for the station counter |
| Ship classes | 40 × 40 for the colony, observation post, shipyard and hatchery. Give the federation emblem a separate 28 × 28 frame. Check frames 14, 13, 3, 19 and 16 in the corresponding sets |
| Construction and armies | 40 × 40 for buildings, modules, upgrades, army recruitment, platforms and army types with counters. Check all 17 army frames |
| Planets, designations and terraforming | Main frame 40 × 40, including 46 planet types and 50 designations. Small icon backplates 28 × 28. Fit occupation, blockade, invasion and revolt symbols into 40 × 40 |
| Sectors | Use 40 × 40 for the header, colony cycling, disconnected sector, shortage, management and settings. Give each button 3 states and keep their centres 44 apart. Move adjacent fields to prevent hit area overlap |
| Other row icons | Observation missions, army invasions, faction support, faction icons, observer war indicators and standalone flags use 40 × 40. See the next section for corner badges |
| Situations and ideologies | Standalone icons and direction indicators use 40 × 40. Keep progress bar markers at their current dimensions, 10 × 15 for the start and 1 × 15 for the middle. Verify bindings when the engine substitutes sprites |
| Outliner controls | Settings and sorting 40 × 40 each. Keep native hit areas and states for close, toggle, arrow, observer and collapse controls. Keep the 135 × 52 tab slot and 43 × 43 notification area |

### Levels and corner badges

Prepare leader levels in **28 × 22** frames with the bright part of each digit **16** high. In the UIOD set of 50 levels at the current scale of 0.5, the bright part of “10” measures about 11 × 8.5. Align single and double digits on a common baseline. Add a thin dark outline and keep the counters in 0, 6, 8 and 9 open.

Use **28 × 28** for federation emblems, small planet type and designation icons with their backplates, and local and remote stockpile collection badges. Visible artwork should measure 24–26 on the longer side. Enlarge the symbol itself, accounting for transparent margins. Keep the different states distinguishable.

- Reserve 56 × 42 in rows with corner badges. Coordinates start at the top left of the background. Place the 40 × 40 main icon at (8, 1). Start text at X = 59 or later. Keep the reserved space when badges disappear so the name stays in place.
- On fleet rows place the federation emblem at (0, 1) and the level at (28, 19). Keep the same level position on civilian ships. On planets and arkship colonies place the level at (28, 1) and the small icon at (0, 13). On waystations and their network place the collection badge at (28, 13).
- Keep corner badges separate from each other and from the name. Avoid opaque backplates over the centre of the main symbol. Preserve row clicks and tooltip bindings. Check the badges together, individually and with both hidden.

### Bindings and build

- Check every placement in the mod's 37 templates and four inherited templates with graphics — `tabs_gridbox_entry`, `outliner_controller_window`, `outliner_options_entry_window` and `outliner_rearrange_entry_window`. Override these four templates locally if needed. Include icons without a `GFX_` prefix, references to individual frames in other sprites, tab settings and reorder buttons. Check the effective leader level set because the dependencies define the same name for 10 and 50 frames.
- For each binding, record its template, field, source, target size, frame count and final rendering method in the affected elements inventory. Supply dedicated textures for fixed icons. Provide the complete set for dynamic frame selection. When the engine substitutes an entire sprite, test local replacement while switching objects. In particular, verify flags, situation, faction, megastructure and tab icons, planet overlays and inline text icons. Preserve game data and actions. Report any binding that cannot be replaced locally and seek agreement on how to handle it. Avoid hardcoding dynamic images or replacing shared sprites across the game.
- Use original artwork consistent with the interface. Prepare clean edges from original masters at the final size. Draw fine details directly on the target grid for small symbols. Avoid further upscaling of finished Proper 4K UI frames. Preserve transparency and antialiased outlines without halos, jagged edges or neighbouring frame bleed. Remove old shader adjustments where the artwork already accounts for them. Retain hover, pressed and disabled states and button animations.
- Prefix new sprites with `GFX_rbg_tol_4k_` and place `rbg_tol_4k_*.dds` files in `gfx/rbg_tol_4k/`. Ship only graphics in use. Store original masters in the project documentation, reusable build tools and instructions under `Instruments/`, previews and reports in `TMP/RBG_TOL_4K/`. Do not redistribute original game or dependency sprite sheets. Row backgrounds, dividers and progress bars are separate from icons and follow the dimensions in the preceding sections.

## Verification

1. Check GUI, GFX, bindings, geometry and overlaps at 3840 × 2160 and 3840 × 2400 at 100% scale and across the 6191 → 6192 transition. Verify descriptors and bilingual materials.
2. Measure power samples `160.3K`, `109.9K`, `999.9M` with the icon and size samples `375/516 (375)`, `10/506`, `66/506` in Russian and English fonts. These strings are for testing only. Test the names “Станция Денеб”, “1-ая Оборонительный Флот” and “1-ый Экспериментальный флот” with all status slots filled.
3. Check empty queues, one, two, three and additional entries, 6/20/14 variants and 0%, 50% and 100% progress.
4. Cross-check the inventory against GUI, GFX and DDS headers. Verify frame dimensions, order, count, integer boundaries, 1:1 rendering and absence of neighbouring frame bleed for each set. Include every size of reused artwork. Measure visible artwork at alpha 50 of 255 or above and outlines at any nonzero alpha. Check compilation of modified shaders. Prepare comparison sheets at 100% for every group, highlighting the house, green ships, stations and construction icons.
5. The user compares the result in game against 0.0.4 at the same scale. Inspect “Авангард”, “Станция Денеб”, fleets, civilian ships, armies and available special rows. Check complete numbers, house and green icon clarity, frame changes and overlays, parallel jobs and completion of one job, tooltips, clicks, tabs, scrolling, settings, sorting, collapsing, observer mode and `logs/error.log`. Geometry and compilation checks alone cannot confirm in-game rendering.
6. Compare levels 1, 9, 10 and the highest available level, including 50 when supported. Test legibility on green, blue, red and selected icons. On a fleet with a federation emblem and a planet with both badges, check for clipping, main icon visibility, click navigation and name position after changing the leader.

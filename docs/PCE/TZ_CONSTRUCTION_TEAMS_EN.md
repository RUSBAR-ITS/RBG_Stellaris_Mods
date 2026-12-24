# Construction Teams specification for PCE and PCE 4K

## Contents

- [Scope](#scope)
- [Menus and tooltips](#menus-and-tooltips)
- [Team count and bonus](#team-count-and-bonus)
- [Ownership changes](#ownership-changes)
- [Illustration and icon](#illustration-and-icon)
- [Build and delivery](#build-and-delivery)
- [Preflight checks](#preflight-checks)
- [In-game acceptance](#in-game-acceptance)

## Scope

**Approved on 18 December 2026.** [Русский](TZ_CONSTRUCTION_TEAMS_RU.md)

Add construction team management to the existing [Colony Infrastructure Planning decision](../../PCE/common/decisions/pce_decisions.txt) in [Planetary Capacity Extender](../../PCE/descriptor.mod) and [Planetary Capacity Extender 4K](../../PCE_4K/descriptor.mod). Both editions target **2.0.2** for Stellaris `v4.6.*` upon implementation.

Players can recruit and disband teams at no cost on a colony or arkship they own. Each active team gives the selected colony one additional slot for simultaneous construction. Individual project speed, costs and the queues for starbases, shipyards and defense platforms stay unchanged.

This specification supplements the [district capacity requirements](REQUIREMENTS_EN.md) and the [4K specification](../PCE_4K/TZ_EN.md). The updated main menu and texture counts for 2.0.2 are defined below.

## Menus and tooltips

In the [main menu](../../PCE/events/pce_events.txt) `pce.1`, add “Construction teams” immediately before “Exit”. Show this option at every capacity index, including zero. Mention team management in the decision description. Keep the existing district options and their conditions.

| Screen | Available actions | Back destination |
|---|---|---|
| Construction teams | “Recruit construction teams” and, when teams are present, “Disband construction teams” | Infrastructure Planning Center |
| Recruit construction teams | `+1`, `+2`, `+3`, `+4`, `+5`, `+6`, `+7`, `+8`, `+9`, `+10` | Construction teams |
| Disband construction teams | `−1`, `−2`, `−3`, `−4`, `−5`, `−6`, `−7`, `−8`, `−9`, `−10` up to the current team count | Construction teams |

Place “Back” and “Exit” after the main actions on all three screens. Exit closes the menu. After an action, reopen the same submenu with updated values. Disbanding the last team returns the player to “Construction teams”. With three teams, only the first three amount options appear in the disband submenu. “Remove all” remains exclusive to district capacity.

All three screens explain what the teams do and display the active team count on the selected carrier and the PCE contribution to the queue. With 13 teams the description reads as follows.

> Construction teams let the colony work on several projects at once.
>
> Construction teams: **13**
>
> Build Queue Capacity: **+13**

Show zero for both values when no teams are present. Each amount tooltip previews the change. Selecting `−4` with 13 teams, for instance, leaves 9 teams and reduces the bonus from +13 to +9.

Provide Russian and English text for the screens, buttons, tooltips and feature card. Derive all figures from the current state and the projected result. Use `$MOD_PLANET_BUILDING_CAPACITY_ADD$` from the [glossary](../../Glossary/tcte_terms.json) for the modifier label and `BACK` and `EXIT` for navigation. Reuse PCE's existing amount labels. Keep the district limit delay notice on the existing screens.

## Team count and bonus

Store the active team count as the integer `pce_construction_teams` on each colony carrier. An unset variable means zero. Recruitment and disbandment immediately change the count by the selected amount. The mod imposes no overall cap. Players can use `+10` repeatedly.

| Team count N | Construction Teams feature | PCE queue bonus |
|---|---|---|
| 0 | Absent, variable cleared | 0 |
| Above 0 | Exactly one instance on the carrier | +N |

Add one dedicated deposit type for all supported colonies. Prevent random placement. Following the [existing deposit pattern](../../PCE/common/inline_scripts/pce/capacity_deposit.txt), use a `triggered_planet_modifier` block with `planet_building_capacity_add` set to 1 and `pce_construction_teams` as the multiplier. Verify the effective queue capacity once the game has recalculated it. This colony modifier also appears in [vanilla arkship modules](E:/SteamLibrary/steamapps/common/Stellaris/common/starbase_modules/00_arkship_utility_modules.txt).

The `pce_extra_districts` index and its 49 feature types remain independent. Keep the new type outside `pce_is_capacity_feature`. Team operations affect only the team deposit. A colony with 6 slots from all other sources should have 15 slots with 9 teams and return to 6 after disbanding them all. The PCE contribution shown in the menu is +9 and then 0.

When capacity falls, leave the handling of ongoing construction to the engine. PCE scripts must not cancel, complete or reorder queued projects.

## Ownership changes

**Automatically disband all construction teams when ownership changes.** Clear the counter and remove all instances of the team feature from the transferred carrier, including transfers to AI owners. Returning the carrier to its former owner must not restore the teams. Preserve the district index under the existing PCE rules.

- Handle `on_colony_transfer` independently of the `pce_has_capacity` condition in the [district refresh event](../../PCE/events/pce_refresh_events.txt). Disband teams even at zero district index. Account for loss of ownership and colony destruction so that later settlers cannot inherit the teams. Check scopes against the [game's on-actions](E:/SteamLibrary/steamapps/common/Stellaris/common/on_actions/00_on_actions.txt).
- Temporary occupation with unchanged ownership preserves teams. Retain the count across saves and reloads, terraforming, class changes and transitions between encamped and mobile arkship states under the same owner. Restore a single feature after a transformation clears deposits if the count is positive. Delayed checks must use the current state so they cannot restore disbanded teams.
- Use the [PCE session check](../../PCE/common/scripted_triggers/pce_scripted_triggers.txt) when opening menus and performing actions. Recheck ownership, the presence of a colony and sufficient teams for disbandment before applying a change. A stale command cannot modify another owner's colony or make the count negative.

## Illustration and icon

**“Construction Teams Assemble”** is a shared 3:1 panorama for the three new screens. Retain the [Infrastructure Planning Center](artwork/interface/pce_menu_planning_center.png) for the main menu and both district screens.

In the foreground of an open hangar, members of several species discuss a project on a holographic tablet. A human engineer holds the tablet. The group includes a reptilian in a heavy construction exosuit, an avian drone operator, a stocky mammalian mechanic carrying tools and a synthetic with extra manipulators. Matching workwear with orange accents fits each species' anatomy. The characters and their gestures must be legible at 450 pixels wide.

In the middle distance, other crews board transport shuttles, loaders deliver equipment and technicians prepare construction machinery. Beyond the hangar doors, show a growing city, cranes and cargo platforms. Use realistic science fiction painting, warm hangar lights and a cool blue projection. Keep the equipment civilian. Leave text and interface frames out of the image.

Prepare a separate icon for the feature card. A large construction exosuit with manipulators should stand out against unfinished structures at small sizes.

| Image | Source in the [artwork directory](artwork/) | PCE DDS | PCE 4K DDS |
|---|---|---|---|
| Construction Teams Assemble | `interface/pce_team_assembly.png` | 450 × 150 | 810 × 270 |
| Feature | `deposits/pce_construction_teams.png` | 98 × 75 | 176 × 135 |

Produce both sizes of each texture from the full-resolution original. Preserve proportions and composition and use uncompressed 32-bit DDS with alpha. Register the panorama in [pce_event_pictures.gfx](../../PCE/interface/pce_event_pictures.gfx) and the icon in [pce_icons.gfx](../../PCE/interface/pce_icons.gfx). Use the same relative DDS paths and sprite names in both editions.

## Build and delivery

Keep `common/`, `events/`, `localisation/` and `interface/` identical across editions. Use the `pce_` prefix for new game identifiers and the `pce` event namespace. Update the PCE entry and panorama source mapping in the [4K builder](../../Instruments/Proper_4K_Artwork/build.py) and its [instructions](../../Instruments/Proper_4K_Artwork/README_EN.md). Keep working materials outside the distribution.

After implementation, update versions in both internal descriptors and their corresponding external descriptors. Preserve paths, Workshop IDs, dependencies, covers and the decision icon. Update Steam descriptions, instructions, changelogs and inventories of affected vanilla functions in both languages. Leave the playset and game files unchanged. Publishing is outside the scope of this task.

## Preflight checks

1. Check references across the decision, events, actions, tooltips, deposit properties and RU/EN localization. Verify Back destinations, Exit behavior and disband availability. Check for duplicate identifiers.
2. Check amount calculations with 0, 1, 3, 9, 10, 11 and 20 teams. Verify independence from the district index, transfer handling and the guard against restoration at zero.
3. Compare the shared directories of both editions byte for byte. Verify versions, dependencies and reproducibility of the 4K build from source. Expect 50 feature types, 49 feature icons, 2 panoramas and 1 decision icon per edition, for a total of 52 DDS files. Check paths, dimensions, alpha channels and legibility of the new artwork.

## In-game acceptance

The player tests each edition separately in Russian and English. For 4K, use the [existing load order](../PCE_4K/README_EN.md), 100% scale and 3840 × 2400, plus 3840 × 2160 where possible.

1. Open “Construction teams” on an owned planet with zero district index. Check both zero values and the absence of the disband option. Repeat on an arkship. On all three screens, check the panorama fit, text, tooltips, scrolling to the last option and navigation.
2. Given initial capacity B, apply `+10`, `+10`, `−7`, `−10`, `−3`. Expect 10, 20, 13, 3 and 0 teams. At each step, verify the feature card and, after recalculation, check that B + N projects can start simultaneously from a sufficiently long queue of eligible buildings and districts. Separately reduce capacity during construction and record how the engine handles ongoing projects. At zero teams, B slots remain.
3. Check two colonies independently and both PCE features together. Remove all extra district capacity while teams are active, then disband teams with a positive district index. Check values after a reload, a colony transformation and an arkship mode change.
4. Compare temporary occupation with actual transfer. Test transfers at both zero and positive district indices, including transfer to the AI. Check immediately and after several days. Test a previously opened menu and resettlement after colony loss. The new owner must inherit no teams.
5. Compare `error.log` with a baseline run using the same mod setup before the update. Expect no new PCE event, variable, feature, localization or graphics errors.

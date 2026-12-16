# RB_ST — Soviet hulls and the Switch to a Planned Economy edict

## Contents

- [Status and scope](#status-and-scope)
- [Edict and hull availability](#edict-and-hull-availability)
- [Hulls and sections](#hulls-and-sections)
- [Equipment](#equipment)
- [Component and modifier localization](#component-and-modifier-localization)
- [Ship upgrade time](#ship-upgrade-time)
- [Fleet limits](#fleet-limits)
- [Acceptance checks](#acceptance-checks)

## Status and scope

The base implementation shipped in RB_ST 0.0.7, followed by the localization update in 0.0.8. For 0.0.9 the user specified switching between standard and Soviet hulls with the edict. The baseline is RB_ST 0.0.6. The target for verification is Stellaris 4.6.2 with UI Overhaul Dynamic. The scope covers one toggleable edict, ten Soviet hull types, forty section variants and standard equipment for those hulls. [Русская версия](TZ_SOVIET_HULLS_RU.md)

## Edict and hull availability

Only a human player can see and toggle **Switch to a Planned Economy** (`is_ai = no`). The edict remains in the list in both states. Checking it sets the country flag `rb_st_soviet_tech` through `effect`. Unchecking it removes the flag through `on_disabled`. The vanilla `auto_hunker_down` edict in `common/edicts/00_edicts.txt` uses both handlers for an edict with indefinite duration.

| Edict state | Country flag | Hulls available when creating a new design |
|---|---|---|
| Off | Absent | Standard hulls under their original conditions |
| On | Present | Soviet variants of the ten listed hulls whose original conditions are met |

Each Soviet hull retains the original hull’s technology requirements in `prerequisites`. Add `has_country_flag = rb_st_soviet_tech` to the original conditions in `potential_country`. Copy each of the ten standard definitions under its original vanilla ID and add `NOT = { has_country_flag = rb_st_soviet_tech }` to its `potential_country` conditions. Disabling the edict restores the standard variant. Other ship classes follow their existing rules. This must also work when the player enacts the edict during a campaign after researching a hull.

## Hulls and sections

Copy the hulls listed below. Preserve section positions, models, costs, construction conditions and DLC requirements. Prefix localized hull names with “Soviet”, using the appropriate singular and plural forms, for example “Soviet Corvette” and “Soviet Ion Cannon”. Use the mod prefix for new objects and localization keys. Bind each Soviet section exclusively to its corresponding Soviet hull and position. Use the original section name and preserve its model, upper weapon mounts, hangars, special weapons and section-specific technology requirements.

The table gives the complete lower-grid loadout **per selected section**. S, M and L are defensive slots of the specified size. A denotes an auxiliary slot. Each variant listed together on a row receives the full loadout shown.

| Source hull | Soviet section variants | Variants | Lower slots per section |
|---|---|---:|---|
| Corvette | Interceptor, Picket Ship | 2 | 10 S + 60 A |
| Frigate | Torpedo Boat | 1 | 10 S + 60 A |
| Destroyer | Gunship Bow, Picket Ship Bow, Artillery Bow | 3 | 15 S |
| Destroyer | Picket Ship Stern, Interceptor Ship Stern, Gunship Stern | 3 | 60 A |
| Cruiser | Artillery Bow, Torpedo Bow, Broadside Bow | 3 | 10 M |
| Cruiser | Hangar Core, Artillery Core, Broadside Core, Torpedo Core | 4 | 10 M |
| Cruiser | Broadside Stern, Gunship Stern | 2 | 60 A |
| Battleship | Broadside Bow, Artillery Bow, Hangar Bow, Spinal Mount Bow | 4 | 10 L |
| Battleship | Broadside Core, Artillery Core, Hangar Core, Carrier Core | 4 | 10 L |
| Battleship | Artillery Stern, Broadside Stern | 2 | 60 A |
| Titan | Titan Bow, Titan Core | 2 | 15 L |
| Titan | Titan Stern | 1 | 60 A |
| Juggernaut | Juggernaut | 1 | 35 L + 60 A |
| Defense Platform | Light, Point-Defense, Medium, Missile, Heavy and Hangar Station Sections | 6 | 10 M + 60 A |
| Ion Cannon | Ion Cannon Core | 1 | 15 L + 60 A |
| Colossus | Colossus | 1 | 15 L |

Count the two sides of a defense platform separately. Two installed Soviet sections give the platform 20 M + 120 A. Update the existing RB_ST interceptor and three test battleship sections to their entries in the table and bind them to Soviet hulls. The three Deep Space Citadel stages have a [separate specification addendum](TZ_DEEP_SPACE_CITADELS_EN.md).

## Equipment

Create RB_ST copies of reactors and other hull-restricted standard equipment at the tiers available to the source hull. Restrict each copy to the corresponding Soviet hulls. Every Soviet reactor, including each biological variant, must generate twice the energy (`power`) of its vanilla counterpart for the same hull and tier. Use the source component’s other stats, costs, upkeep and unlock requirements. Link upgrades to the next Soviet variant. For example, the Soviet corvette gets its own fission reactor with `tech_fission_power` and can upgrade to a Soviet fusion reactor when its original technology is available.

Use the original vanilla component definitions, compatibility rules and ship limits without overrides. During the in-game check, record how the limits count Soviet Titans, Juggernauts and Colossi.

## Component and modifier localization

Supply Russian and English modifier labels for the ten Soviet hulls. Cover the keys reported by Stellaris 4.6.2 in `setup.log` and its `shipsize_*` modifier registry. Each label identifies the Soviet hull and the affected property.

Prefix the stock names of all 278 hull-specific components with the appropriate Russian form of “Soviet” or the English “Soviet”. Preserve grammatical gender and number in Russian, capitalization of proper nouns, quotation marks and role qualifiers. Keep the original localization references for component descriptions and section names.

Verify resolved names in both languages, registry coverage and the five startup lookup keys per hull. In game, check component lists and tooltips and inspect the new `setup.log` after restart.

## Ship upgrade time

Set the global `NEconomy.FLEET_UPGRADE_TIME_COST_MULT` to `0.01`. In game, compare the upgrade duration for one ship and the same target design at `0.50` and `0.01`, with an idle shipyard and sufficient resources.

## Fleet limits

Set the maximum command limit of a single fleet to `COMMAND_LIMIT_MAX = 5000` and the maximum naval capacity of one empire to `NAVAL_CAPACITY_MAX = 40000` in `NGameplay`. Both values apply to all empires whether the edict is active or inactive. The standard rules determine starting values.

For the in-game check, use an empire with sufficient bonuses. Confirm that available fleet command limit can exceed 1,000 and empire naval capacity can exceed 9,999. With additional bonuses, check that the two values cap at 5,000 and 40,000 respectively.

## Acceptance checks

**File checks after implementation.** Compare the ten hull types and forty sections with the vanilla templates and the table. Verify hull and section technologies, weapon mounts, lower slot types and counts, component bindings and upgrade chains. Check both edict handlers, English and Russian names and mutual exclusion for all ten pairs in both flag states. Compare each standard hull with vanilla after removing only the added flag check. Ship limits use the game's definitions.

**In-game checks after implementation.** The user runs these checks.

1. With the edict off, save a standard corvette design, build one ship and queue another. Check the player’s list of new designs and confirm that only a human player has access to the edict.
2. Enable the edict in the same campaign. Check the tick mark and the country flag. The Soviet corvette should replace the standard corvette when choosing a hull for a new design. Fit a Soviet reactor, save the design and order a Soviet corvette. Record when the designer and shipyard update: immediately, on reopening the window or after a game day. Switching must work without reloading the save.
3. Disable the edict and enable it again. Check that disabling the edict restores the standard corvette and enabling it again restores the Soviet corvette. Check that the selected set matches the edict after reloading a save. Record what happens to existing designs, built ships and queued orders. Verify that a second empire without the flag has the standard selection.
4. Research another hull while the edict is on. Check a section with its own requirement, such as the cruiser Torpedo Bow before and after researching torpedoes. Check manual selection and auto-design, then verify that the next Soviet reactor tier unlocks and fits only the appropriate Soviet hull.
5. Check equipment and design saving for all ten hull types, both sides of a defense platform and access to the outer slots of a Juggernaut with 95 lower slots. Check selection and use of a Colossus weapon, the standard Ion Cannon weapon and operation of the Juggernaut’s mobile shipyard.
6. Compare fission reactor output in the standard and Soviet corvette component tooltips. In Stellaris 4.6.2 the expected values are 75 and 150 respectively. Repeat for the biological variant.

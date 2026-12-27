# RBG_SSM 0.0.2 — starbase template editor

## Contents

- [Editor window](#editor-window)
- [Object icons and images](#object-icons-and-images)
- [Template data](#template-data)
- [Name input](#name-input)
- [Build scope](#build-scope)
- [Checks](#checks)

**Approved specification** · [Русский](TZ_EDITOR_RU.md) · [Main specification](TZ_EN.md#1-template-editor) · [Build test](README_EN.md)

## Editor window

![Template 01 “Northern Frontier 7” with three modules and two buildings](EDITOR_EN.svg)

[View the full-size mockup](EDITOR_EN.svg). This static design shows the six component icons from the installed Stellaris 4.6.2 files. The buttons in the drawing are inactive.

Proposed entry point — **owned starbase → Command → Templates**. The editor displays the selected starbase, the template number and its custom name. In the example, “01 / 10” identifies the selected number out of ten possible slots. The arrows switch between saved templates. New opens an empty draft while a number is available.

The six designs in the mockup are sufficient for the first test. They form a sample of vanilla modules and buildings. Filtering by technology and installation requirements belongs to [section 2](TZ_EN.md#2-finding-available-modules-and-buildings).

**Agreed.** Each template holds up to 100 positions across modules and buildings combined. Each instance uses one row. In the Template header, show positions used and the limit alongside separate module and building totals.

**Quantities in the Template panel.** For each repeatable module or building, show its count across the entire draft in the “Total of type” column. In the catalogs, show only a + button for repeatable components and a checkbox for unique ones.

- The + button in the catalog or a template row appends one instance. The proposed − button beside the counter removes the last occurrence of that design in the current order. Removing the only instance also removes its row and counter.
- Every row of a design shows the same total. Shipyards in rows 1 and 4 both show 2, and the Anchorage in row 3 shows 1. Count occupied positions by row, giving 5 / 100 with the two buildings. Refresh counters when editing the contents, switching templates or canceling edits. Reordering preserves quantities.
- At 100 / 100, disable + in both catalogs and in the template, along with unchecked boxes. Clearing checkboxes, removing, reordering, renaming and saving remain available. Enable additions again when a position is freed.
- In the lower panel, arrows move an individual row one position. The × button removes the selected instance. Disable moves past the first and last rows.
- A single list determines order. Calculate slot numbers separately for each component type. Starbase capacity never limits saving or causes warnings. The editor excludes starbase level and copying a starbase's equipment.

## Object icons and images

Use each game object's native icon and any other artwork supplied by the game. The six entries in the mockup use the `icon` field in `common/starbase_modules/00_starbase_modules.txt` and `common/starbase_buildings/00_starbase_buildings.txt`. The texture mapping is defined in `interface/icons.gfx`. Sprite identifiers cannot be inferred reliably from object names.

| Component | Stellaris object | Game sprite reference |
|---|---|---|
| Shipyard | `shipyard` | `GFX_starbase_shipyard` |
| Anchorage | `anchorage` | `GFX_starbase_anchorage` |
| Trade Hub | `trading_hub` | `GFX_starbase_trading_hub` |
| Fleet Academy | `fleet_academy` | `GFX_spaceport_module_fleet_academy` |
| Crew Quarters | `crew_quarters` | `GFX_spaceport_module_crew_quarters` |
| Hydroponics Bay | `hydroponics_bay` | `GFX_spaceport_module_hydroponic_farms` |

Reference the game sprites by their `GFX_*` identifiers in the interface. A single catalog entry supplies the icon for every instance of a component. Reordering moves the icon with the component. If a reference cannot be resolved, record the object and missing resource for review. Keep custom substitutes and copies of game textures out of the mod.

## Template data

The experiment uses an RBG_SSM record in the empire's data. It contains a stable number, a custom name and an ordered list of component codes with duplicates. The number identifies which record to open and where to save changes. Renaming preserves that number. This record has no built-in engine command for renaming.

| Action | Draft | Saved record |
|---|---|---|
| Open | Load the selected number's name and rows | Unchanged |
| Rename | Change only the name | Unchanged |
| Add, move or remove a row | Update contents, slot numbers and counters while keeping the typed name | Unchanged |
| Save | Return to the starbase | Write the name and contents together, clearing trailing characters and rows after shortening |
| Cancel or click the close button | Discard edits and return to the starbase | Unchanged |

If edits are pending before switching numbers or creating another template, offer to save, discard or stay in the current draft. Renaming remains available when all ten numbers are occupied.

## Name input

Clicking the name or Rename starts editing at the top of the window. The contents remain visible. Input changes this draft's data. Reopening reads the name from the saved record for the selected number.

Version 0.0.1 found no way to pass arbitrary text from an `editBoxType` field to a script. The proposal is to test character input in rename mode. Each key invokes an action with a character code. Test Russian and English layouts, letter case, digits, spaces and deleting the last character within the editor. Key bindings apply only while editing a name. Check which keys reach the window without triggering map commands.

Store the length and character codes in numeric country variables with the `rbg_ssm_` prefix. Assemble the displayed name from the codes via `defined_text` and `check_variable`. This is a technical hypothesis. Start by writing, reading and changing a short name on one template. Check reopening and reloading the campaign before expanding to all ten numbers. If input or display fails, record the precise failure. A fixed label or button confirmation does not establish that the name was saved.

## Build scope

After approval, replace the 0.0.1 experiment in `RBG_SSM/mod/` with the editor. Remove the test edict, leader creation and renaming, references to leaders and the previous result window. Use a clean copy of a campaign without objects from the old test. Leave existing leaders, equipment, resources, starbase queues and playsets unchanged.

Target Stellaris 4.6.2 (9281), `supported_version="v4.6.*"`. Provide RU and EN localization and update the guide, changelog and list of affected vanilla objects. Purchasing, cost and time calculations, installation and other station types remain outside 0.0.2.

## Checks

Before launch, check script structure, button actions, matching RU and EN keys, isolation of ten records from each other and the draft, removal of stale data, numbering of repeated items and absence of the old leader operations.

Compare all six `icon` fields with the game definitions and resolve each reference in `interface/icons.gfx`. In game, compare both catalogs with the native construction menu. Check the icons in all five template rows, including both Shipyards, before and after reordering and reloading.

The user checks the following scenarios in game.

1. Assemble the five rows shown above. Enter a name of your choice with Cyrillic letters, a space and a digit. Save and reopen from another starbase. The two Shipyards should remain in rows 1 and 4, occupying module slots 1 and 3.
2. Change the name and move the second Shipyard up one row. Check that reordering retains the typed name. Cancel the changes. Reopen and verify the original name and order.
3. Use a different composition for another number. In the first template, replace the long name with a shorter Latin name including a digit of your choice. Save and reload the campaign. Check both names and both lists. The first name must contain no trailing characters from the previous value.
4. Fill all ten numbers and rename one template. Check the other nine. Verify the New button and normal keyboard shortcuts after leaving name entry.
5. Compare resources, queue, equipment and the leader list before and after the test. Successful input requires the exact name typed by the player to reappear for that template number after reloading the campaign.
6. Verify that the catalogs have no counters. Click − beside the Shipyard in row 1. Row 4 should disappear. Verify a count of 1 in the first row and 4 / 100 in the header. Click + on the remaining Shipyard. A new Shipyard should follow Crew Quarters. Verify that both rows show the same total of 2. Click × on row 1 and check that only the last Shipyard remains with a count of 1. Remove it, then add it again from the catalog.
7. Fill the draft to 99 positions and add the 100th. Verify that the + buttons in the catalog and template and an unchecked box cannot add a 101st position. Verify 100 / 100, scrolling and the ability to save. Remove one row, add a different design and check counters after reloading the campaign.

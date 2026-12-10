# Planetary Deposits Editor generator

## Contents

- [Scope](#scope)
- [Inputs and generation](#inputs-and-generation)
- [Acceptance](#acceptance)

## Scope

Approved on 9 December 2026. Move generation of PDE's main game content to `Instruments/PDE_Build_Support/`. Provide one documented invocation from the repository root for a specified game installation. Use PDE 2.1.2 as the behavior baseline. Historical materials in `TMP/PDE/` inform the migration. Each subsequent run obtains its own game data. [PDE distribution layout](../../docs/PDE/PROJECT_LAYOUT_EN.md) · [Tooltip requirements](../../docs/PDE/TZ_TOOLTIP_EFFECTS_EN.md)

## Inputs and generation

1. The tool owns a profile identifying the sources and artifacts needed for analysis. For PDE these include deposits and their categories, body classes, game scripts that place, remove or test deposits, building, district and specialization conditions, and Russian and English localization. The profile covers newly added files within these groups. The tool invokes `Stellaris_Parser` and loads the current run's JSON from the paths defined by the profile. The parser owns the document format, script expansion and dictionary preparation. [Parser commands](../Stellaris_Parser/README_EN.md)
2. Join definitions to their uses by game ID. For each reference, consider the operation, scope and conditions. For example, a building's fumarole check means that the feature satisfies one construction prerequisite. The completed building supplies its own bonus. Retain the vanilla source reference from the parser data so the interpretation can be checked.
3. Persistent project inputs include the approved PDE classification, menu order, manual placement and removal rules, story warnings, templates and authored wording. Reuse the existing sources of these rules. Generate the catalog, actions, visibility conditions, menus and both localizations from those rules and the game JSON. Use the project's existing manually maintained presentation and artwork. [Classification](../../docs/PDE/DEPOSIT_CLASSIFICATION_EN.md) · [Menu](../../docs/PDE/MENU_STRUCTURE_EN.md) · [Story warnings](../../docs/PDE/QUEST_TOOLTIP_WARNINGS_EN.md)
4. Write parser JSON, a candidate and a report identifying the game version under `TMP/PDE/`. Report new and removed IDs and changes to conditions or references that affect the editor. When a case falls outside the approved rules, identify the ID, source and decision needed. When JSON lacks required game information, record the limitation with a specific example.

## Acceptance

- Run against 4.6.2 from an empty work directory with historical `TMP/PDE/` directories unavailable. Check data preparation, candidate generation and the report. Regenerating from identical JSON and rules must yield identical game content.
- For the 4.6.2 snapshot, check 593 definitions including the `d_null_deposit` placeholder, 529 types available for placement and 592 for removal. These counts apply to the reference snapshot. Add a test ID to the parser inputs and verify it appears in the report without editing an ID list.
- Check detection of external references when the deposit definition itself stays the same, using `d_volcanic_fumarole` and `d_volcanic_stifling_atmosphere`. Verify conditions, single-instance placement or removal, menu navigation and Russian and English localization references. Trace differences from the 2.1.2 distribution to a game source or authored rule.
- The user tests the candidate in game. Check both tooltips, placement and removal on the selected body, and availability of the associated object when the other game conditions are satisfied.

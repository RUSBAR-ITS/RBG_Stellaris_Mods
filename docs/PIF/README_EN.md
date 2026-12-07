# Planetary Infrastructure Framework 2.0.0

## Contents

- [Using PIF in a playset](#using-pif-in-a-playset)
- [Changing one building](#changing-one-building)
- [How PIF is built](#how-pif-is-built)

## Using PIF in a playset

PIF targets **Stellaris v4.6.1**. Enable PIF and place it before mods that depend on it. The framework provides extension points for districts, zones, zone slots, buildings and jobs. Its default settings are based on vanilla. To check whether another mod replaces an object covered by PIF, look up the object’s game identifier in the inventory. [Affected files and objects](AFFECTED_VANILLA_FILES_EN.md) · [Changelog](CHANGELOG_EN.md)

## Changing one building

For example, the research lab definition (`building_research_lab_1`) contains the variable that sets its base construction time and calls separate scripts for its economy, jobs, availability and other behavior. Follow the paths in the definition to find the part your add-on needs. [Research lab definition](../../PIF/common/buildings/pif_05_research_buildings_building_research_lab_1.txt)

**Change a setting.** The base construction time is 360 days. To set it to 240, put the following line in your add-on’s `common/scripted_variables/000_my_lab_settings.txt`. The filename sorts before the PIF defaults. Include just the settings your mod changes. [Building variable defaults](../../PIF/common/scripted_variables/pif_buildings_variables.txt)

```txt
@pif_buildings_building_research_lab_1_base_buildtime = 240
```

**Change the jobs the lab provides.** Copy the lab’s `jobs.txt` into your add-on at the same relative path, `common/inline_scripts/pif/buildings/building_research_lab_1/jobs.txt`. Edit the relevant block and keep the conditions for the empire types you still want to support. The game loads that file as a whole. Another mod can change the construction time independently, but two add-ons replacing this same jobs file need to reconcile their edits. [Lab jobs script](../../PIF/common/inline_scripts/pif/buildings/building_research_lab_1/jobs.txt)

**Add logic to an empty script.** The same lab already calls `planet_state.txt`. In PIF 2.0.0 this file contains only a comment. An add-on can supply a planet modifier at that path without changing the building definition or the lab’s jobs. [Lab planet modifiers](../../PIF/common/inline_scripts/pif/buildings/building_research_lab_1/planet_state.txt)

## How PIF is built

The builder reads vanilla with the repository’s Stellaris Parser. Each object family has rules for the fields kept in the definition and the fields assigned to each inline script. Shared rules control which values become `@pif_` variables. Unknown or ambiguous fields are recorded with their source file and object for review. [Build configuration](../../Instruments/PIF_Build_Support/config)

The validator expands the generated scripts, resolves their variables and compares the result with vanilla under the documented transformation rules. It also tests the extension points and variable bindings. For PIF 2.0.0 these checks covered 1,214 objects, 10,277 inline scripts and 18,604 variables. The build instructions include a command for checking an existing copy of PIF. [Build and verification instructions](../../Instruments/PIF_Build_Support/docs/PIF_TOOLS_REFERENCE_EN.md#build-for-stellaris-v461) · [Build specification](../../Instruments/PIF_Build_Support/docs/TZ_PIF_BUILD_EN.md)

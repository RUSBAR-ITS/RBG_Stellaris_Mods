# Leader Editor and Leader Editor 4K startup memory

## Contents

- [Observations](#observations)
- [Scope](#scope)
- [Checks](#checks)

**Specification 1.1.1 · Approved** · [Русский](TZ_MEMORY_RU.md) · [Build](../../Instruments/RB_LE_Build_Support/README_EN.md) · [4K edition](../RB_LE_4K/TZ_EN.md)

## Observations

A separate report for Workshop item 3852124885 also mentions 15 GB with only Leader Editor enabled. The three reported file sizes match local version 1.1.0. The 31,494 appearances in `rb_le_appearances.txt` correspond to 31,494 distinct `PORTRAIT` and `INDEX` pairs in `rb_le_portrait_choices.txt`. Static expansion reaches the lookup in `rb_le_portrait_lookup.txt` once. All three files remain unchanged. Their contribution to memory use is still unknown.

The player reports that Stellaris uses about 15 GB with Leader Editor. Measuring the mod's contribution requires matched runs with identical dependencies. Confirming a leak requires evidence of sustained growth after loading stabilizes.

All 72 shipped `.txt` files match byte for byte between `RB_LE` and `RB_LE_4K` 1.1.0. Static expansion without sharing repeats trait eligibility and menu return checks. For example, `rb_le_has_veteran` occurs 783 times and 797 options call `rb_le_reopen_removable`. The portrait menu passes different arguments to 31,494 calls of `rb_le_paint_portrait`. Call counts do not measure bytes.

## Scope

- Enable native sharing with `optimize_memory` for repeated parameterless scripted effects and triggers in both Stellaris 4.6.2 editions, `supported_version="v4.6.*"`. See `common/scripted_effects/99_advanced_documentation.txt`. Log messages may give less precise call locations.
- Prioritize return paths and trait branch and individual trait eligibility. Apply the same approach to occupations and portraits only where identical calls recur. Keep distinct parameters. Preserve catalogs, eligibility rules, action order, events, game identifiers, graphics and localization.
- Update authored sources and generators according to file ownership. Keep game logic byte-identical across both editions. Update both builds and the existing `RB_LE.mod` and `RB_LE_4K.mod` registrations to 1.1.1 while preserving paths, dependencies and Workshop ID ownership. Playsets and publishing are outside scope.

## Checks

1. Compare the script trees to 1.1.0 after excluding the directive. Check coverage of repeated calls. Compare node counts under full expansion and single storage of marked definitions. Document counting assumptions separately.
2. Check reproducibility, both distributions and descriptors, page boundaries, eligibility, trait grants and removal, occupation selection and portrait preview and application. Confirm that graphics and localization remain unchanged within each edition. Update both changelogs and vanilla function inventories in both languages.
3. The player tests each edition separately with a full game restart between measurements. For each edition compare identical mod lists with and without the editor, retaining UI dependencies. Record Stellaris private memory after the main menu stabilizes, after loading the same save copy and after two sets of ten open and close cycles in the trait and portrait menus. Check return after a trait change, occupation, portrait persistence and the new `error.log`. If the game hangs while memory grows rapidly, stop the test before exhausting available memory.

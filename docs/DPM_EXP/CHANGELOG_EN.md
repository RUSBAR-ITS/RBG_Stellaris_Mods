# DPM_EXP — Changelog

## Contents

- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)
- [Version 0.0.1 checks](#version-001-checks)

## Version 0.0.2

20 December 2026 · Stellaris 4.6.2 (`v4.6.*`) · [Русская версия](CHANGELOG_RU.md)

- Added two saved design targets under [specification 0.0.2](TZ_0_0_2_EN.md). The previous flags are no longer used and remain untouched in saves.
- Assignment and swapping validate the temporary pair first and compare both saved references with the expected designs after writing. The menu distinguishes an empty reference, an ineligible type, a missing current design, ambiguous matches and a shared target. Clearing also verifies the result.
- Six global RU/EN strings probe `This`, `Root` and `From` independently. Conflicting labels produce `D!` or `S!`. Updated both descriptors, the [instructions](README_EN.md) and the [inventory of affected objects](VANILLA_CHANGES_EN.md). Preserved the ESS 4K layout.

Verified 11 package files, both descriptors, 46 keys per language and six original strings. A script model passed 399 initial reference combinations and 40,500 substitution cases. Separate checks covered failed selection, a lost reference, an ignored write and incomplete clearing.

Observations from the player's feedback, the 0.0.2 screenshot, logs and test save dated 2203.04.03

- After assignment and a click on Swap labels, the save contains two distinct `design` targets. Label (12) points to Admiral Nakhimov and (8) to General Rodimtsev. Both are current designs. A single post-swap snapshot cannot establish the exchange, reloading or retention after editing.
- The design list shows `A/C.C.C`. Both `This` and `Root` yielded a country. The log reports `Unknown promotion` for `From`, so the third position is unreliable. The row yielded no design object.
- At Deneb the upper upgrade field displayed `F/` and the literal expression `[This.dpm_exp_label]`. The lower field displayed a platform name without a prefix. The seven Nakhimov platforms use a different design revision from the upgrade target. Checking a ship's current design cannot identify the upgrade target.
- Of the 80 manual orders in Proteema's Black Hole, seven match (12) and four match (8). The player reported that labels also failed to appear in the new construction queue. The log does not identify the localization key or scopes supplied to that row.
- Before an action was selected, the log recorded an undefined temporary target `dpm_exp_next_12` in `dpm_exp_choose_pair`. This needs separate verification.

The save contains both references. The substitutions tested in 0.0.2 failed to display distinct labels in the standard design list, new platform queue or upgrade rows. Checking the visible effects of swapping and clearing labels in those rows requires the numbers to appear first.

## Version 0.0.1

20 December 2026 · Stellaris 4.6.2 (`v4.6.*`) · [Русская версия](CHANGELOG_RU.md)

- Created the DPM_EXP local experiment with a separate launcher descriptor and an Expanded Starbase Slots 4K dependency.
- Added a Labels button on the Defenses tab. The menu shows a design total and two label counts. It offers assign, check, swap, clear and close actions.
- Used `dpm_exp_label_12` and `dpm_exp_label_8` on two distinct designs. Assignment and swapping check the current design set first.
- Added three test prefixes and dynamic flag lookup directly or through a platform. Added Russian and English strings, [instructions](README_EN.md) and an [inventory of affected objects](VANILLA_CHANGES_EN.md).

## Version 0.0.1 checks

Verified descriptors, package contents, ESS 4K layout, encodings, 28 keys per language and the original substitutions. A model exercised 341 starting states with 0–4 platform designs and one additional design of another type. Checks covered actions, refusals, reopening and dynamic text outcomes.

The in-game list showed `A/?` and visible upgrades at Deneb lacked `U/`. Only the global flag for (12) appeared in the test save. These observations prompted the next experiment.

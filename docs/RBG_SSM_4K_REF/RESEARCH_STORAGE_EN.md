# REF catalog storage and record access

## Contents

- [Recommendation](#recommendation)
- [Source findings](#source-findings)
- [Shipped data](#shipped-data)
- [Two access paths](#two-access-paths)
- [Composition and installation order](#composition-and-installation-order)
- [Data lifetime](#data-lifetime)
- [Model checks](#model-checks)
- [In-game checks](#in-game-checks)

[Русский](RESEARCH_STORAGE_RU.md) · [Consolidated specification](TZ_EDITOR_LAYOUT_EN.md) · Stellaris 4.6.2 · **Rationale for the approved storage layout**

## Recommendation

The mod needs one record per component C and two ordered lists of display codes. For each selected C the saved template stores only its position and target quantity. For example, `s1_pos4=2` and `s1_qty4=1` put one academy in second place. The purchase check knows both field names even with the editor closed. Row numbers work well in the draft because the player rearranges rows.

This study explains the [field layout](TZ_DATA_EN.md). The choice of ESS 4K is agreed. The study left distribution files unchanged. Later [test bench results](TZ_EDITOR_LAYOUT_EN.md#test-bench-results) confirmed access to two cards from an effect and a trigger. The dictionary format and editor storage layout were approved on 29 December 2026 as part of the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md#approved-decisions).

## Source findings

Paths under `common/` in this table refer to the installed game. Log line numbers refer to the local `logs/script_documentation/` export.

| Observation | Evidence | Application to REF |
|---|---|---|
| A single list serves multiple operations | `common/scripted_effects/forceofwill_scripted_effects.txt`, 2183–2234, and `common/council_agendas/05_council_agendas_forceofwill.txt`, 103–111 | `jubilee_for_each_modifier` passes nine entries through `$EFFECT$`. Three call sites specify different handlers. |
| A parameter can form part of a name | `common/scripted_effects/grand_archive_effects.txt`, 1734, and `common/script_values/05_script_values_grand_archive.txt`, 92–99 | `$CATEGORY$_specimen_count` forms a name. `cutholoid_spawn_scale` tests and reads a variable named by a parameter. [Developer diary 240](https://store.steampowered.com/news/posts/?enddate=1643883369&feed=steam_community_announcements) describes parameter substitution in numeric expressions. |
| Shared fragments accept known keys | `common/script_values/09_script_values_forceofwill.txt`, 516–521, `common/inline_scripts/trait/subtitle/council_yes.txt` and `common/inline_scripts/scripted_actions/harvest_resources_from_deposit.txt`, 33 | Vanilla passes keys, substitutes parameters in nested `inline_script` paths and uses a parameter in place of an effect name. Their combination in REF readers needs testing. |
| Names and numeric values play distinct roles | `effects.log`, 546–558, `triggers.log`, 1301–1312, [0.4.0 traversal](../../Instruments/RBG_SSM/records.py#L22) | In `set_variable`, `which` specifies a name. `value` can refer to another variable. No evidence was found that the number in `pass_code` automatically becomes part of a field name or component key. In 0.4.0 a cursor selects a literal binding. |
| References are cleared separately from numbers | `effects.log`, 740–752, [REF target cleanup](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref.txt#L1) | `save_global_event_target_as` supports a scope-qualified name. Its counterpart is `clear_global_event_target`. `clear_variables` matches a substring of variable names. |
| Installation accepts a key and a slot number | `effects.log`, 1929–1935, [0.4.0 installation](../../Instruments/RBG_SSM/orders.py#L466) | For `set_starbase_module` and `set_starbase_building` select a literal key by C and use a shared slot selector for each kind. |

## Shipped data

The dictionaries use named fragments under `common/inline_scripts/rbg_ssm_4k_ref/`. Parameters are substituted at script expansion. Runtime operations neither read JSON nor open files by variable value. The names below are relative to this directory.

| Dataset | File content | Reader |
|---|---|---|
| `equipment/c4.txt` and other C entries | One record with literal arguments from the [catalog generation rules](TZ_GENERATION_EN.md#catalog-generation-rules). Conditional parts retain rule references, scope, order and values. | The shared procedure receives, for instance, `fleet_academy`, C=4, 360 days, 100 alloys, a reference to T=29 and prerequisite C=1. |
| `order/modules.txt`, `order/buildings.txt` | Two sequences of record references in fixed order by Russian category and component names. | On column fill the handler filters C, starts a section at the first visible entry and assigns P. |
| `technology/t29.txt` and other T entries | One technology key per T. Records 4 and 40 share `tech_interstellar_fleet_traditions`. | Owner check. The reverse T→C list supports dependency checks during data preparation. |
| `levels/`, `defense/` | Levels, hulls, capacity, weights and base durations. | Defense calculation. The price of a specific revision comes from the registry or H override. |

A record may pass fixed field values to a reader supplied as a parameter. A list may reference records. Filtering, variable access, branching, applying conditions, buttons, localization, purchase and fulfillment belong to separately authored code. Pass repeated fields such as costs as ordered entries with rule keys. Keep executable condition logic out of the generator. An unknown rule stops preparation.

A single record on disk can expand into multiple copies. Measure expanded references and call depth before scaling up. Keep the full list outside individual buttons, template slots and rows.

## Two access paths

1. **Sequential traversal.** Read both sequences on opening. Each call has a literal C at expansion time. The game evaluates whether C passes the filter. The resulting `cat_m{P}` and `cat_b{P}` store only C. Folding hides the components in a section and moves subsequent rows up inside the fixed container. Calculations for a saved template still read selected codes hidden from the visible column.
2. **Single lookup.** An equipment button identifies its column and start cell Y. Check the session and bounds, verify that the two halves agree and look up their positive C in that column to obtain P. Check that the section is open and pass C to the shared handler in `pass_code`. A single hand-written range selector could translate a number to a literal record. At each step compare the integer code to the midpoint of the remaining range within 1…113 until only one C remains. Each leaf only references its record with the specified reader. Reject out-of-range, fractional or missing values. The same principle applies to I, N and R within their own limits.

The second path is needed only to translate numbers into names. Pass known codes directly. For instance, the hull identifies N and dictionary traversal supplies C. The same `allowed_{C}` check can read `s{N}_` fields at purchase or `pass_` fields in preview. The prefix is known at the call site. The purchase trigger is read-only and independent of the editor. Preserve the exact station and owner context across scope transitions.

The [REF experiment](TZ_VISIBLE_CATALOG_EN.md) sets a limit of four nested scripted effect calls. Keep range branches inside a single procedure. A separate effect call at every split would exceed the limit. When comparing with a simple chain during dictionary preparation, include expanded size. The generator does not build the selector.

## Composition and installation order

| Option | Fields for g active groups excluding the count | Check by C with editor closed |
|---|---|---|
| Pairs of `gear{I}` and `qty{I}` | 2g | Find I by C. The temporary index from the previous calculation is already gone. |
| Pairs of `pos{C}` and `qty{C}` | 2g | Both names are known during traversal by C. Positions determine order and allow prerequisite checks. |
| Both directions persisted | 3g with one copy of quantity | Adds one field per group and a consistency check for both directions. |

The specification uses the second option. Field names follow the [prefix convention](TZ_DATA_EN.md#reading-the-names).

- **Load.** For each selected C read position I from `s{N}_pos{C}` and quantity from `s{N}_qty{C}`. Write C into `d_gear{I}` and quantity into `d_qty{I}`. Stop on integrity failure before using the damaged composition.
- **Edit.** Move pairs within the draft. For preview and save validation reconstruct `pass_pos{C}` and `pass_qty{C}` from active I rows. Positions must cover 1…g exactly once. Also check kind, family, unique C, positive integer quantities and limits.
- **Save.** Once the whole plan is valid, replace only the composition fields for the affected slot. Remove both parts of deleted pairs. Update the revision once under the [save rules](TZ_PROCESSES_EN.md#saving).
- **Refresh and purchase.** Read both fields directly by C. Absence of both means unselected. A single missing field is an error. Prerequisites compare selected group positions and take installed equipment into account. Recheck current conditions and compare with the station quote at purchase.
- **Install.** Before fulfillment reconstruct `job_gear{I}` on the station from positions, validate order and freeze `job_due{C}`. Walk I in ascending order and resolve each literal key by C. Separate module and building cursors account for installed equipment. Catalog order has no role in installation.

Defense retains `s{N}_reg{J}` and `s{N}_goal{J}` pairs. Purchase resolves the exact revision by saved R. In the catalog, kind B and position P in the reversed column resolve to the original K, then H and the exact design reference. Access a template row by H without searching the visible list. H=31…60 is meaningful only in the current draft. On save, resolve H→R before changing references. Compare revisions directly. Names and display positions have no part in equality.

## Data lifetime

| Scope | Creation | Cleanup |
|---|---|---|
| `country`, `pass_tech{T}` | One ten-slot refresh, only identical repeated checks of the same owner | Refresh releases the cache after the batch. Templates keeps it through initial catalog fill in the same command, then releases it. Release immediately on failure. |
| `country`, `pass_pos{C}`, `pass_qty{C}`, `pass_cursor`, `pass_code`, `pass_count`, `pass_slot` | Temporary draft index and transfer of one group through shared handlers | Clear used fields before the next composition. Release `pass_` on exit from the entire operation. |
| `country`, `save` | Common save validation | On success or refusal. Preserve the draft and its edits on refusal. |
| `country`, `cat`, `use`, `d_`, `v_` | Loading the selected slot | On navigation after resolving edits or on close. Keep K and its reference while H is in use. `ui_fold_m_{G}` and `ui_fold_b_{G}` survive slot changes. |
| `country`, `ui_`, `open` and session targets | Opening the window | On close and before reopening after load. Refreshing another station leaves the window intact. |
| `starbase`, `job_` | One order completion | On every installation exit, including failure. |

For group cleanup pass a full unique name prefix. For instance, `rbg_ssm_4k_ref_s1_pos` and `rbg_ssm_4k_ref_s1_qty` preserve the revision, display flag, defense and slots 10–19. For individual overlapping names use an exact `clear_variable`. Release flags and targets individually in the original scope. Preserve permanent registry entries, reserves and protected `q{N}_` quotes.

## Model checks

An in-memory numeric model used actual codes and catalog order from the [reference snapshot](CATALOG_462_EN.md). The checks cover data structure. Game execution time was not measured.

- The base, ring and remote citadel have 77, 63 and 18 distinct C entries. For every length from zero through the limit, take a prefix of forward and reverse order. All 322 compositions preserved order and quantities through I→C→I, for a total of 10,380 groups. Each length of at least two also detected a repeated position and an incomplete pair separately. These tests exclude technology availability and legality of individual combinations.
- Range selection returned each of the 113 integer codes correctly. The maximum was seven splits after input checks. Rejected 0, 114, −1, a fraction and an absent value. Tested six family columns intact and with one C removed at a time, 164 cases in all.
- Tested substring cleanup on 17 names including adjacent slots and the technology cache. The check modeled cleanup masks. The snapshot has 81 direct references to 60 distinct technologies. Twenty-one keys occur twice. Sharing also requires identical scope and test semantics.

## In-game checks

The initial experiment plan used shipyard C=1 and academy C=4 at a base without an installed shipyard. The editing effect and a trigger with the editor closed should read the same card. The table lists expectations. On the test bench an event trigger in `.102` stood in for the purchase check without spending resources or building anything.

| Action | Expected result |
|---|---|
| Select the academy after filtering out neighboring rows. Read it through the purchase check as well. | Both paths return C=4, `fleet_academy`, 100 alloys, 360 days and prerequisite C=1. With all other conditions met save eligibility depends on order. |
| Add two shipyards and an academy, swap the groups, then restore their order. | Order 1, 4 is valid. Order 4, 1 blocks saving. After correction and commit `s1_pos1=1`, `s1_pos4=2`. |
| Close the editor and reload. Test eligibility and reopen the slot. | The check works without `pass_` or `d_`. The draft again has two groups with targets 2 and 1. |
| Remove the academy, save, and repeat with validation failure before writing. | Success removes both C=4 variables. On failure saved data remains intact. Neighboring slots and their revisions are unchanged. |

When extending coverage to 113 components, verify both read paths, `game.log`, `error.log`, call depth, expanded record count and cleanup of scratch fields.

The [results of `.101` and `.102`](archive/0.0.21/README_EN.md#results) confirmed rejection of invalid order, reading the saved record again and removal of both academy fields in one game session. A separate save reload was skipped. The [editor end-to-end check](TZ_GENERATION_EN.md#end-to-end-check) connects the saved composition with purchase and installation.

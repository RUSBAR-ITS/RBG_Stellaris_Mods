# REF — equipment names and icons using country variables

## Contents

- [Decision](#decision)
- [Two halves of a row](#two-halves-of-a-row)
- [Name and icon](#name-and-icon)
- [Binding counts](#binding-counts)
- [Model checks](#model-checks)

[Русский](RESEARCH_COUNTRY_LABELS_RU.md) · [Data layout](TZ_DATA_EN.md) · [Generation scope](TZ_GENERATION_EN.md)

## Decision

**Agreed design.** Store the layout of the two upper equipment columns on the player country. Rows need no references to systems, stars or other galaxy objects. The open editor retains a single country context. The selected station participates in filtering and eligibility checks. Galaxy size does not affect row capacity.

Calculations use the [4.6.2 snapshot](CATALOG_462_EN.md). The [amendment for `.104`](TZ_EDITOR_PROBE_EN.md#amendment-for-104) is approved and implemented in [REF 0.0.14](archive/0.0.21/README_EN.md).

## Two halves of a row

After filtering, `cat_m{P}` and `cat_b{P}` hold codes C. P counts components only, including those in collapsed sections. Use temporary country variables `ui_m{Y}` and `ui_b{Y}` for display. The prefix `rbg_ssm_4k_ref_` is omitted. Y starts at 1 from the top of the column content in steps of 56. The limits are 48 cells for modules and 117 for buildings.

- A nonempty section header takes one cell. Store the negative category number from the dictionary, for example −3 for `sm_defense_cat` and −5 for `sm_utility_cat`. This number stays with key G regardless of filtered position. Fold flags still use the column and G.
- For each component in an expanded section, write C **twice in succession**. A row of height 112 starts at Y only if fields Y and Y+1 both exist and hold the same positive C. Each C occurs once in a column's catalog. The second half therefore cannot create an extra row.
- Folding rebuilds only that column's layout from the existing catalog. Clear the old tail. Discard the entire layout on close. Native scrolling writes nothing.

The dictionary assigns these header numbers for 4.6.2. They identify G on click and have no effect on sorting.

| Value | −1 | −2 | −3 | −4 | −5 | −6 | −7 |
|---|---|---|---|---|---|---|---|
| G | `sm_enclave_cat` | `sm_aura_cat` | `sm_defense_cat` | `sm_colony_cat` | `sm_utility_cat` | `sm_naval_support_cat` | `sm_economy_cat` |

Example with two remaining starbase modules. Brackets show the sequence of country field values.

| State | Layout | Start of C=25 |
|---|---|---|
| Both sections expanded | `[-3, 55, 55, -5, 25, 25]` | Y=5 |
| First collapsed | `[-3, -5, 25, 25]` | Y=3 |
| First removed by filtering | `[-5, 25, 25]` | Y=2 |

**Shared cell.** Rows starting at 2 and 3 share cell 3. Rows starting at 4 and 5 share cell 5. The two alternatives cannot appear simultaneously. One pair of name and icon rules reading the odd cell covers both starts. The last two examples both use `ui_m3`. The binding fixes the index in advance, so localization requires neither arithmetic nor computed variable names.

Click bindings retain the exact start Y. Before acting, recheck the pair, find C in the current column `cat_m{P}` or `cat_b{P}`, verify that the section is expanded and apply the usual edit guards. Reject invalid input. For headers, check the header cell and section key. Composition and preview read C from their draft row independently of catalog visibility.

## Name and icon

1. REF already uses [`buttonText`](archive/0.0.21/mod/interface/rbg_ssm_4k_ref_probe12_cards.gui#L73) → [country localization key](archive/0.0.21/mod/localisation/english/rbg_ssm_4k_ref_probe12_l_english.yml#L7) → [`defined_text`](archive/0.0.21/mod/common/scripted_loc/rbg_ssm_4k_ref_probe12_cards.txt#L2). See the community guides to [interface modding](https://tagamegames.github.io/stellaris-wiki-ja/wiki/interface-modding/) and [scripted localization](https://tagamegames.github.io/stellaris-wiki-ja/wiki/dynamic-modding/).
2. Use separate name and icon fields for alignment and wrapping long names. Both rules use `random = no` and compare the same variable through `check_variable`. For C=1 the name comes from `sm_shipyard` and the icon from `£rbg_ssm_4k_ref_icon_1_0£`. Sprite `GFX_text_rbg_ssm_4k_ref_icon_1_0` references the game's `gfx/interface/icons/modules/sb_shipyard.dds`. The tooltip reuses the name key. The [0.4.0 example](../../Instruments/RBG_SSM/panel.py#L44) uses this display method through the station owner.
3. For C=70…74 resolve the variant from the card rules when preparing the window, including items in the composition hidden from the catalog. Store the choice in `ui_variant{C}`. One pair of rules for that C reads the same variant for name and icon across all rows. A missing half, unknown C or missing required variant prevents selection. Rendering never writes to a shared current-row variable.
4. **Special case C=34.** Key `sm_ideology_beacon_built` in `forceofwill_l_russian.yml` uses `[owner.Ideology.GetName&gen]`, with `[owner.Ideology.GetName]` in English. In `localizations.log` the `Country` scope lists `Ideology` but omits `Owner`. Keep the vanilla substitution. The user removed the separate test with an active ideology from the plan. See the [test results](archive/0.0.21/README_EN.md#results).

## Binding counts

The available examples show no way to pass a field number from `buttonText` to a single shared `defined_text`. The layout stays handwritten. Repetitive bindings can use a single pattern with a literal field name. A dedicated tool reads the prepared REF catalog, rules and position ranges. Vanilla data feeds only the dictionaries. Moving the pattern to an `inline_script` alone does not reduce the expanded condition count.

| Column | Possible starts Y | Odd cells for selection | Start and C pairs | Odd cell and C pairs |
|---|---:|---:|---:|---:|
| Modules | 45 | 23 | 628 | 435 |
| Buildings | 111 | 58 | 3,764 | 2,014 |
| Total | 156 | 81 | 4,392 | 2,449 |

Start at length zero for each station family and column. A section can disappear, occupy one cell when collapsed or occupy 1 + 2k cells with k remaining components. For each C consider all possible counts of retained predecessors in its section. Take the union across the three families. Allow any order-preserving filter to obtain an upper bound without simulating technologies.

Two separate fields require 4,898 comparisons with C across all definitions, down from 8,784. Headers have another 385 possible cell and category pairs. Counts exclude variant, visibility and click checks. The tradeoff is a second copy of C in the other half of a row. A fully expanded starbase uses 165 numeric layout fields compared with 88 when storing only starts and headers. These estimates describe data and script structure. Runtime and game memory have not been measured.

## Model checks

- Checked 113 components, their categories and station families against parsed vanilla files. The 118 variants use 91 distinct 58 × 58 textures and 114 distinct name keys. Including seven headers, 121 keys were checked in each installed game language under review. Only C=34 retained a scope reference after expanding nested keys.
- Checked 6,012 individual column layouts in memory, including every fold combination on full sets and sets without the two end items, single items, removal of each C, sampled filter combinations and empty columns. All 72,001 displayed rows matched the expected C in their odd cell. Removing either half prevented the pair from resolving. Reference starbase building heights were 6,552, 5,320 and 392.
- The study did not run Stellaris. Later, in [experiment `.104`](archive/0.0.21/README_EN.md#results), the player checked selection after filtering, a change in start parity, switching lure visuals and independent scrolling in four areas. The model covered a missing row half. The container height is fixed. Folding closes gaps between rows and the scrollbar may remain visible. [Defense order](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry) is covered separately.

# REF — variable dictionary

## Contents

- [Reading the names](#reading-the-names)
- [Empire and templates](#empire-and-templates)
- [Empire registry](#empire-registry)
- [Session and catalogs](#session-and-catalogs)
- [Draft and save validation](#draft-and-save-validation)
- [Calculation and order](#calculation-and-order)
- [Scratch fields and cleanup](#scratch-fields-and-cleanup)
- [Reference record](#reference-record)

[Русский](TZ_DATA_RU.md) · **Approved on 29 December 2026 as part of the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md)** · Stellaris `v4.6.*`

## Reading the names

The [consolidated specification](TZ_EDITOR_LAYOUT_EN.md#data-storage) sets out ownership and meaning. This section defines the physical layout for REF, the field names used in the draft and the allocation of temporary keys H. Existing references include [numbering](../../Instruments/RBG_SSM/families.py), [copying](../../Instruments/RBG_SSM/records.py), [orders](../../Instruments/RBG_SSM/economy.py) and [reserves](../../Instruments/RBG_SSM/reserve.py). There is no migration of old saves. The [storage study](RESEARCH_STORAGE_EN.md) explains the field choices and model coverage.

Prefix every field, flag, resource, effect or target in the tables with `rbg_ssm_4k_ref_`. Braces denote an index within a family of names in this document. Each combination has a literal name. The mod implements access to it. Indices use no leading zeros except hull label `ID`. For example, `s{N}_pos{C}` with N=11 and C=40 gives `rbg_ssm_4k_ref_s11_pos40`.

| Index | Meaning and range |
|---|---|
| `F, L, N, ID` | Family 0 starbase, 1 ring, 2 deep space citadel. Display slot L=1…10. Global slot N=10×F+L, 1…30. ID is two-digit N. |
| `C, I, J` | Equipment code C in the [catalog](CATALOG_462_EN.md), currently 1…113. Composition row I=1…77/63/18 by family, defense row J=1…30. |
| `R, K, H` | R=1…30 is a registry slot. K=1…`cat_shown` is the ordinal among the first 30 matches in the [shared traversal](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry) before splitting and reversing. H is the numeric key of a revision in the draft. |
| `B, A, P` | Defense kind B=1 for `military_station_small`, 8 for `ion_cannon`. The `kind=2` code for a cannon in the `.105` log is specific to the test bench. Totals group A=`module`, `building`, `unit`, `cannon`. P is a one-based position within its own column. In defense, assign P after reversal. |
| `G` | Top-level equipment category key from `group`, for example `sm_naval_support_cat`. The same G can identify independent sections in different columns. |
| `U, X` | U is a manual price key in button order below. X is U or `influence` for the combined order. |

U keys numbered 1…10 in order — `alloys`, `minerals`, `rare_crystals`, `volatile_motes`, `exotic_gases`, `sr_dark_matter`, `sr_living_metal`, `sr_zro`, `nanites`, `minor_artifacts`. Influence comes exclusively from equipment. Reserve accounting is separate.

Numeric fields are Stellaris variables. Counts, codes, targets and manual prices use integers, indicators use 0/1. Sums, rates, fractional times and modifiers retain engine precision. A reference is an `event_target`. Long-lived references use `save_global_event_target_as` scoped to their owner. The notation `@country` or `@starbase` identifies the binding object, for example `payer_11@this` at the station and `payer_11@prev` from its owner. Check `this/prev` at each scope transition. Check `exists` before accessing or clearing a target. Check `is_variable_set` before reading a variable. A missing required field invalidates an active record.

## Empire and templates

Persistent `country` data. Opening an unused slot gives two empty lists and an unchecked box. Store occupied rows only. All ten slots remain selectable regardless of use.

| Field | Value, write and cleanup |
|---|---|
| `last{F}` | Last selected L, initially 1. Only successful selection changes it. Refresh leaves it intact. |
| `s{N}_show` | 1 lists in construction, 0 hides. Written on shared save. Empty contents cannot be purchased. |
| `s{N}_rev` | Monotonic revision, initially 0. Increment once per save changing contents, order, target, design revision or its price. Retain on emptying so an old quote cannot revive. If only the visibility flag changed, read it directly and retain the version. |
| `s{N}_n`, `s{N}_pos{C}`, `s{N}_qty{C}` | Group count g, position I and target of selected C. Positions cover 1…g without gaps or duplicates. Module 1…300, building 1. Total up to 300. Both variables are absent for unselected C. An incomplete pair is an error. |
| `s{N}_arms`, `s{N}_reg{J}`, `s{N}_goal{J}` | Revision count, R and target ≥1. In insertion order. Each R occurs once. The limit of 30 applies to rows. Count units separately. |
| `reserve_issued`, `reserve_{N}` | Persistent country flag and a distinct country resource for every N, initial stock 1,000,000. Issue once. Stock below the cap locks writes to that template. |

**Decision based on the [comparison](RESEARCH_STORAGE_EN.md#composition-and-installation-order).** Saved field names contain C. Position I preserves player order. The purchase check reads quantity and position by C without creating scratch variables. Load places the pairs into draft rows by I. Convert back by C before commit. A composition of g groups takes 2g numeric fields in addition to the count. This avoids persisting a second copy by I or initializing all 113 pairs to zero.

## Empire registry

| Country field | Rule |
|---|---|
| `r{R}_kind` | 1 or 8. Presence marks an occupied slot even if the reference was lost. Absence marks a free slot. |
| `r{R}_design@country` | Event target for an exact `ship_design`. Check kind, membership and `is_same_value` against the full collection. Losing the reference does not free a slot used by a template. |
| `r{R}_price_{U}` | Ten integers ≥0 per unit before discounts. Initialize to zero on creation. Ten zeros mean unset. Release clears all ten fields, reference and kind. |

Usage counts distinct N referring to R. Names, catalog positions, design flags, built units and weights do not establish identity. A zero-use record survives with a current revision and nonzero price. Reclamation checks the projected state on save. There is no template zero.

## Session and catalogs

Temporary country state. Only one editor session is active. All targets are bound to the country. The separate Refresh action uses the station in its call context without overwriting session state.

| Name | Contents |
|---|---|
| `open`, `player`, `focus`, `planet` | Country session flag and direct targets for the single window. The country must own the selected station. Check the planet for rings and clear its target for other families. [0.0.25](TZ_EDITOR_FIXES_EN.md) |
| `ui_family`, `ui_slot`, `ui_tab`, `ui_next` | F, L, tab 0 equipment / 1 defense, pending L or 0. Show navigation prompt when `ui_next` is nonzero. |
| `ui_rebind`, `ui_price`, `ui_resource` | Source R in rebind mode, H in price window, U number. 0 closes the respective mode. The initial resource when opening the price window is `ui_resource=1` (U=`alloys`). |
| `ui_reason`, `ui_priority`, `ui_side`, `ui_row` | Selected reason, priority 1…4, tab 0/1 and row or 0 for general causes. Other reasons come from check results. |
| `cat_m_n`, `cat_b_n`, `cat_m{P}`, `cat_b{P}` | Column lengths and C codes in [catalog order](TZ_EDITOR_LAYOUT_EN.md#list-order) after family and visibility filters. P numbers components only. A header takes G from the section's first component. Collapsing preserves all positions and lengths. Clear tails on refill. |
| `ui_m{Y}`, `ui_b{Y}` | [Agreed display layout](RESEARCH_COUNTRY_LABELS_EN.md). On the player country Y=1…48 or 1…117 in steps of 56 pixels. A header occupies one cell with the negative of the dictionary number assigned to key G. A component occupies two adjacent cells holding the same positive C. Reject actions if either half is missing or the halves differ. Unused fields are absent. Folding rebuilds only the affected column from existing P entries. Clear on close. |
| `ui_variant{C}` | For C=70…74. 0 selects the full variant, 1 the generic one. Prepare on the country from the card conditions when populating the window, including composition and preview. The name and icon read the same variant. Clear on close. |
| `ui_fold_m_{G}`, `ui_fold_b_{G}` | Separate flags for modules and buildings keyed by G. Alphabetical position has no effect on the flag. Set only for collapsed sections. Keep across template and tab switches during a session and clear on close. Exclude from templates and calculations. |
| `cat_total`, `cat_shown`, `cat_{B}_n`, `cat_{B}_{P}` | Total matching revisions, selected count, length of column B and original K at its position P. Column lengths sum to `cat_shown` = `min(30, cat_total)`. Within a kind, K strictly decreases as P increases and may have gaps. |
| `cat{K}_key`, `cat{K}_design@country` | H and the displayed revision reference. H=R for an exact registry match and H=30+K for a new design. Actions use the reference bound at fill time. |
| `use{R}_count`, `use{R}_busy`, `use{R}_state` | Distinct template count, any affected lock, state 1 current / 2 obsolete with reference / 3 missing reference. Rebuild at open, on change validation and before writing. |

Keep K and H tied to their revisions for the lifetime of the draft. Revalidate the same references against the full collection. Never transfer an unsaved price to another design when K becomes vacant or names match. Rebuild the selection when loading a slot anew. H=31…60 exists only in the draft. For example, H=31 identifies a new revision at K=1. The thirty-first match gets no catalog row. A persistent row accepts only R=1…30.

## Draft and save validation

| Country name | Meaning |
|---|---|
| `d_rev`, `d_show`, `d_n`, `d_gear{I}`, `d_qty{I}`, `d_arms`, `d_key{J}`, `d_goal{J}` | Draft with original revision. Store C and target at I. Move together, shift pairs on removal and clear the tail. In defense H=R on load. Edits remain local to the session. |
| `d_dirty`, `d_price{H}_set`, `d_price{H}_{U}` | Tracks content, visibility, price or rebind changes. On first edit copy all ten values or ten zeros and set the override flag. While set, read all ten draft values including explicit zeros. Drop the override on full restoration. |
| `d_replace{R}` | Pending global rebind from source R to H. Absence means no rebind. Display H in the current row and keep the map until the entire draft is resolved. |
| `save{N}_touch`, `save{N}_key{J}` | Temporary change marker and projected row handles. Use the draft for selected N and saved rows with the replacement map for others. |
| `save{H}_uses`, `save{H}_dest`, `save{R}_free`, `save_error` | Final use count, assigned R or 0, releasable slot, refusal reason or 0. Compute the entire plan before writing. Clear after every attempt. |

Use the same reason keys `reason_{code}` in the interface and the log. 0 no error, 1 session, 2 lock, 3 contents, 4 dependency, 5 duplicate, 6 lost replacement, 7 registry overflow, 8 obsolete revision, 9 missing price, 10 local skip, 11 capacity, 12 stale quote, 13 queue, 14 speed, 15 stock, 16 catalog overflow, 17 dirty, 18 empty, 19 already met, 20 ready, 21 technology, 22 conflict, 23 unavailable order design. Use [status priority](TZ_EDITOR_LAYOUT_EN.md#status-bar) independently of numeric order.

## Calculation and order

Country `v_` holds the preview. Station `q{N}_` holds a saved slot quote. Substitute one of these prefixes including its underscore for `Z` below. The same procedure fills both groups. For example, `rbg_ssm_4k_ref_q11_due84` exists for a target of code 84 in ring slot 01.

| Field | Value |
|---|---|
| `{Z}rev`, `{Z}ok`, `{Z}reason`, `{Z}priced` | Source revision, quote ready for purchase checks, reason, complete pricing. Preview `ok` is informative only. Clear an empty slot's previous quote. |
| `{Z}have{C}`, `{Z}due{C}`, `{Z}why{C}` | Installed, outstanding and reason for selected C. No fields for a zero target. Explicit zero outstanding for met or skipped targets. |
| `{Z}key{J}`, `{Z}have_d{J}`, `{Z}due_d{J}`, `{Z}why_d{J}` | H for preview, R for station. Exact revision count, due and cause. Omit due on an obsolete row and have on a lost reference. Display a dash. |
| `{Z}used`, `{Z}limit`, `{Z}fraction`, `{Z}extra`, `{Z}n{B}`, `{Z}rate{B}` | Occupied defense slots, limit, engine fraction, additional slots, units and speed per kind. |
| `q{N}_arms`, `q{N}_goal{J}`, `q{N}_count{R}`, `q{N}_hull` | Defense row count and target per row, exact revision count by registry key, and base hull capacity at refresh. |
| `q{N}_installed{C}`, `q{N}_ring_bonus`, `q{N}_crystal_cost`, `q{N}_{A}_time`, `q{N}_{A}_speed` | Installed sources of slots, ring bonus condition, crystal cost condition and time and speed factors for modules and buildings. Used by the read-only check. |
| `v_free`, `v_short`, `v_mismatch` | Free slots based on the fleet, absent if the native reading disagrees. Flags for insufficient space and uncertain occupancy apply only when additional defenses are required. Both flags reset on recalculation. |
| `{Z}{A}_base_{X}`, `{Z}{A}_factor_{X}`, `{Z}{A}_net_{X}` | Base, factor and adjusted amount per economic group and resource. Pairs absent from the dictionary contribute zero. |
| `{Z}{A}_days`, `{Z}{A}_work`, `{Z}base_{X}`, `{Z}net_{X}`, `{Z}base_days`, `{Z}work`, `{Z}days` | Base and fractional group days by slot or defense kind, combined costs, base days, fractional and rounded total. Sum the tab's two groups for its totals. |
| `q{N}_class`, `q{N}_speed`, `payer_{N}@starbase` | Station holds class factor, hull speed adjustment and payer target. Mirror displayed counts, reasons, costs and times only to its `ship` under the same names. Checks read the station. |
| `cost_{ID}_{X}`, `speed_{ID}`, `processed` | Station modifiers for nonzero costs and speed adjustment. The service ship flag prevents replay. |

## Scratch fields and cleanup

- In the country `pass_tech{T}` caches 0/1 for an identical owner check during a batch only. `pass_pos{C}` and `pass_qty{C}` hold draft position and target by C. `pass_cursor`, `pass_code`, `pass_count` and `pass_slot` transfer the current position, C, quantity and N. Before the next composition clear the index and transfer fields. The technology cache lasts through the command, including catalog fill when opening the window. Clear `pass_` on every exit from the whole operation. Outside the batch check current conditions.
- Station `job_gear{I}`, `job_due{C}`, `job_paid{C}`, `job_index`, `job_module`, `job_building` and `job_failed` hold the code at each installation position, frozen amounts, paid unique position, group number, two slot cursors and failure. Validate position coverage before the first change to installed equipment. Clear on every installation exit.
- After resolving edits on navigation clear `d_`, `v_`, `cat`, `use` and selection modes. Closing also releases `ui_`, `open`, `focus`, `planet` and temporary targets. Clear only owned keys with the correct delimiter, especially `s1_` versus `s10_`. Release event targets separately from variables. Reopening after load clears leftover session data first. Preserve saved records, reserves and protected quotes. [Cleanup masks and lifetime](RESEARCH_STORAGE_EN.md#data-lifetime) account for substring matching.

## Reference record

Starbase 01 and ring 01 share platform R=7. This yields `s1_reg1=7`, `s1_goal1=20`, `s11_reg1=7`, `s11_goal1=12`, `r7_kind=1`, `r7_price_alloys=2324`, `use7_count=2` and one `r7_design@country` reference. Setting `d_price7_alloys=0` with `d_price7_set=1` overrides 2324. Other stations see 2324 until save. Cancel clears both temporary fields. Saving the price change increments both revisions. Changing only the starbase target increments `s1_rev` alone. [Write order and checks](TZ_PROCESSES_EN.md#saving).

# REF — editor procedures and order lifecycle

## Contents

- [Entry points](#entry-points)
- [Open and refresh](#open-and-refresh)
- [Editing and navigation](#editing-and-navigation)
- [Saving](#saving)
- [Outstanding work and cost](#outstanding-work-and-cost)
- [Queue and fulfillment](#queue-and-fulfillment)
- [Editor checks](#editor-checks)

[Русский](TZ_PROCESSES_RU.md) · **Approved on 29 December 2026 as part of the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md)** · Stellaris `v4.6.*`

## Entry points

The following specifies target behavior. Procedure names take the `rbg_ssm_4k_ref_` prefix. The [dictionary](TZ_DATA_EN.md) defines parameters and fields. The mod implements the procedures and reads the [internal dictionaries and catalogs](TZ_GENERATION_EN.md#runtime-use). Payment and delivery describe the interface to the existing 0.4.0 mechanism. Designing a new payment system is outside scope.

| Event | Procedure and scope | State changes |
|---|---|---|
| Templates | `resolve → prepare → refresh → load` | One station, ten N of its type, then one owner draft. |
| Refresh | `resolve → prepare → refresh` | Selected station quotes and necessary owner service definitions only. |
| Tab, scroll, tooltip | `render` | Display current results. No template write or ten-slot refresh. |
| Edit, price, rebind | `edit → preview` | Draft, preliminary validation, numbers and status. |
| Save including navigation | `validate → commit → refresh` | Registry and affected N only after validation. Refresh here. |
| Cancel | `discard` | Discard transient data without committing. |
| Purchase | `visible → purchase` | Checks in `starbase`. Native queue charges once. |
| Completion | `on_ship_built → finish → install` | Service ship, its `fleet.starbase` and original payer. |

## Open and refresh

1. `resolve`. Resolve the exact station from the button. For `ship` or `fleet` verify the reverse station link and ship or fleet identity. Check ownership, single-player mode, family, level, fleet, ship and ring planet. A system alone is insufficient. Fail without writes. Outposts allow planning only.
2. `prepare`. Initialize the owner's 30 reserves once. [Grant missing service designs](../../Instruments/RBG_SSM/orders.py#L346) only for the family's ten hulls. Require exactly one design per hull. A duplicate or failed registration blocks that order. Never top up occupied reserves.
3. `refresh`. Read common owner and station conditions and match registry references against the full collection. Resolve N once for each L from 1 to 10. Check paid quote protection before clearing. Skip protected N entirely including ship copy, modifiers and payer. Clear previous results for the rest and calculate saved state including hidden templates. Never retain a purchasable old quote for an empty or corrupt record. Release scratch composition indices. Keep `pass_tech{T}` through the end of this command.
4. Refresh ends here. Templates also opens a session bound to this station. `load` uses `last{F}` or 1, reconstructs draft equipment rows from positions `s{N}_pos{C}` and quantities `s{N}_qty{C}`, fills catalogs and calls `preview`. An active order for N leaves the slot viewable. A map selection change cannot redirect an open draft. Loss of owner or station prevents writing. Release `pass_` at the end of either command or on failure. Subsequent navigation has no access to the previous cache.

**Equipment capacity agreed.** For each station and each of `module` and `building`, read [`rbg_ess_capacity`](../../RBG_ESS_4K/mod/common/script_values/rbg_ess_capacity.txt#L63) with parameter `KIND`. As in the [0.4.0 plan](../../RBG_SSM_4K/mod/common/script_values/rbg_ssm_4k_plan.txt#L2778), cap at 300 and round down. Read [`rbg_ess_count_committed`](../../RBG_ESS_4K/mod/common/script_values/rbg_ess_capacity.txt#L96) with `COUNT` set to `count_starbase_modules` or `count_starbase_buildings` and subtract installed items of the same kind. The difference indicates construction in that row. When more items of this kind are required, require zero difference and enough space for installed and outstanding items together. Read current values again before purchase. Defense capacity uses hull and modifiers separately.

## Editing and navigation

- Equipment. Traverse each column's C codes in [fixed catalog order](TZ_EDITOR_LAYOUT_EN.md#list-order). Append C once for the matching family and active variant when `open_{C}` succeeds. Show one header before the first component of the column and whenever G changes. A visible component blocked for addition still counts toward section membership. Under the [agreed scheme](RESEARCH_COUNTRY_LABELS_EN.md), populate country cells from the existing P entries. On click compare both halves, find C in that column’s catalog, verify the section is expanded and check session, lock, addition rules, bound and dependencies. Repeating a module increments its existing target. Building toggle adds or removes one row. Arrows swap adjacent groups. A move or deletion may temporarily break order. Allow repairs and block both save paths until valid.
- Collapsing a section. Clicking a header toggles only the flag for its column and G. Rebuild the column layout from existing P entries, clear unused cells and calculate the height occupied by the rows. The fixed-height container handles scrolling. Keep the selection of C, template calculations and draft unchanged.
- Defense. In the [shared traversal](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry) with `every_owned_design` count all matching revisions of both kinds and assign K to the first 30. Split them by kind and reverse each column independently. For addition and replacement, resolve B and P to the original K, then to H and the reference. During traversal compare all available R references using `is_same_value`, including matches beyond the selection. Check `exists` before accessing or clearing a target. From the template use H even for an active design outside the catalog. Keep decrement, deletion and rebinding available on obsolete rows. At quantity 1, minus removes the row on either tab. Editing leaves the actual station unchanged.
- Price. The button on any active row opens a separate window for the same key H. Select alloys on opening (`ui_resource=1`). Locks allow viewing. Otherwise apply one of the nine [price actions](TZ_MANUAL_PRICE_EN.md#price-panel) to the selected amount, clamping subtraction at zero. Update preview totals without writing the registry. Closing the subwindow returns to the same draft. A price-only change outside the composition also triggers navigation confirmation.
- Rebind. Show the distinct affected N count before selection. Restrict to the same kind. Check locks and duplicates across all affected templates. Back leaves selection mode. Selection replaces H without adding a unit, preserves target and order, sets `d_replace{R}`. No separate confirmation. The old name and price do not transfer.
- After each edit update dirty state, causes and both tab previews. Display the active tab. A price-only edit outside the composition leaves its total unchanged. Apply [status precedence](TZ_EDITOR_LAYOUT_EN.md#status-bar). Scrolling and drawing must not repeat design enumeration or calculations.
- Arrows cycle L with 01↔10 wrapping. Without edits load the neighbor. Otherwise set `ui_next`. Stay clears only navigation, Discard drops the draft and loads the neighbor. Save runs the common write first. Only success changes L. General cancellation exits without saving. The close button and Esc return to the draft from the price window. In the main window they discard all unsaved changes and close the editor.

## Saving

Both commands use the same sequence. Only temporary writes are allowed through step 5. Repeat validation on activation even if the UI enabled the button.

1. Verify session, N, original revision, edited slot lock, lengths and row pairs, C eligibility, compatibility and order. Read live designs and reserves again. Retained obsolete rows can be saved. New bindings require current revisions. Build temporary `pass_pos{C}` and `pass_qty{C}` pairs from I. Reject duplicate C, missing positions, unknown codes and incomplete pairs before writing.
2. Project all 30 N using the selected draft and other saved records. For each pending rebind verify source R, same kind, current H and no second row of the revision in every affected template. Check collisions between multiple pending replacements as well. Reject duplicates without summing. An unrelated template may already use the destination.
3. Resolve prices per H. Prefer the draft including explicit zeros, then that same revision's price, then ten zeros. Determine affected N from original and projected references. Any locked template requiring global replacement or using an edited price rejects the entire save. A local target change in a free N leaves locked N intact.
4. Count projected uses. Retain all referenced records including obsolete ones and all current nonzero prices with zero uses. Keep existing indices for matching revisions. Reuse the released source R for a new replacement. If a new revision replaces several source entries, use the lowest R among the slots they free. Assign other new records free R in ascending order. Count distinct final records after reclamation. Reject more than 30.
5. Verify each H mapping, kind and all affected records. On failure discard the write plan, keep the slot, tab and draft and display the cause. Leave saved data, revisions and quotes untouched. An unset price alone is no reason to refuse.
6. Write the final registry and rows from the prepared map without delay or an intervening user event. Write position and quantity pairs by C for the selected N from the validated index. Remove deleted pairs, tails and freed records. Increment the version once for each N whose contents, order, target, revision or price changed, including a replacement retaining R. For a visibility-only edit, retain the version and read the flag directly. An unreferenced price affects no revision. Clear the temporary plan. Refresh only the selected station. Normal save closes the editor. Navigation loads the neighboring slot from the committed state.

## Outstanding work and cost

`preview` reads the draft index `pass_pos{C}`, `pass_qty{C}` and H overrides. `refresh` takes position and target by C directly from saved N and defense by R. Shared rules receive the known source prefix. At purchase they read saved data without a temporary index or writes. Equal inputs yield equal results. Reset accumulators for each calculation. Scrolling does not affect cost or duration.

1. Count installed C including surplus. Record 0 if met. Otherwise check local skips then mandatory requirements. For skips record 0 with cause. For a failed requirement display the shortage, block ordering and exclude it from payment. Otherwise `due = max(0, target − have)`. Separately check row construction and capacity for applicable work. Existing installations are never charged.
2. For defense compare `ship.design` in the station fleet to the exact revision. Obsolete rows block the order. A level-ineligible cannon skips with zero. Outstanding eligible cannons require `tech_titans`. Positive outstanding work with ten zeros marks pricing incomplete and blocks purchase. Check `extra = n1 + 8×n8`, occupancy of all real designs of both kinds and current limit `ceil(max(0, (hull + installed bonuses + owner_add) × (1 + owner_mult)))`. Exclude future installation bonuses. Defense orders require consistent engine fraction and occupancy and enough capacity.
3. [Equipment](../../Instruments/RBG_SSM/economy.py#L21). Per X sum `due × amount` for all matching conditions within an economic category. Multiply by the owner's `max(0, 1 + category_cost_mult + category_X_cost_mult)`. Group duration by slot kind. Sum `due × construction_days`, multiply by `1 + build_time_mult` and divide by `1 + build_speed_mult` for that kind on the owner.
4. [Defense](../../Instruments/RBG_SSM/defense.py#L216). For each B and U sum `due × price` across revisions. Start the factor at 1. Add `shipclass_military_station_build_cost_mult` from owner and station ship, owner's general and resource-specific `starbase_defenses_build` modifiers, also `ship_military_station_small` for platforms. Clamp at zero and apply once. Speed is 1 plus `shipclass_military_station_build_speed_mult` and `shipsize_<kind>_build_speed_mult` from owner and station ship. For each B divide unit days by speed and multiply by `n{B}`.
5. Sum the four adjusted amounts per X without rounding. Sum fractional times and round up once. Block purchase before division if required work has a nonpositive time factor or speed. A full discount is valid. No applicable work means no order. The [layout example](TZ_EDITOR_LAYOUT_EN.md#tab-and-order-totals) gives 18,948.6 alloys, 67.5 gases and 990 days.

## Queue and fulfillment

1. Publication. For a valid quote write payer and `q{N}_` and mirror tooltip fields to the ship. Apply nonzero absolute costs and the service hull time adjustment per the [0.4.0 formula](../../Instruments/RBG_SSM/economy.py#L242). With base 21,600, positive class factor Kc and whole D days calculate W=21,600/Kc and V=W/D. If V×D < W add 0.00001 to V. Speed modifier equals V−Kc. Remove a zero modifier. Avoid double discounts.
2. Before purchase. Visibility depends on family, saved checkbox and one service design. Eligibility requires a valid station quote, matching version and composition, live conditions, revisions, counts, limits, time, amounts and modifiers. Missing `due` for a selected C or present `due` for a removed C makes the quote stale. Require room for the service hull. Check stock for each positive amount across 11 resources. Prompt for refresh on mismatch. The draft and ship copy cannot authorize purchase.
3. After purchase. The queue charges the price and one reserve unit for N. [Refresh protection](../../Instruments/RBG_SSM/reserve.py#L115) preserves the quote when its duration and payer exist, that payer's reserve N is occupied and `fraction × limit − used ≥ 0.5` at this station. This indirect signal cannot identify a queue slot. Test potential overwrites or unrelated freezes on two stations. Native cancellation returns the reserve without a second mod credit.
4. Completion. Identify the hull, set `processed` before delivery. Verify station, family, payer and owner. Recheck revision, plan, counts and designs. The service hull affects the fraction on completion, so verify the real fleet. Stop on rejection and report the reason. Skip a unique building if the empire limit became occupied after purchase. A freed limit cannot authorize previously skipped unpaid work.
5. Before installation reconstruct `job_gear{I}` from saved positions, check for duplicates and gaps, and freeze `job_due{C}`. Walk groups in template order with separate module and building cursors. [0.4.0](../../Instruments/RBG_SSM/orders.py#L466) starts at installed count plus one. Gaps may cause an occupied slot to be replaced, so preserve the pre-purchase warning. Create paid defense units from exact R references in the station fleet. Compare actual counts and report shortfalls. Announce success only after verification.
6. On completion including rejection, return one unit to the verified payer up to the cap, clear working fields and remove only the service ship. If the payer cannot be identified, log the error and avoid crediting a different owner. Keep the lock if another order for N remains. Full refunds after paid rejection and partial installation rollback are not guaranteed.

## Editor checks

After implementation run the [shared window](TZ_EDITOR_LAYOUT_EN.md#checks), [defense](TZ_DEFENSE_CATALOG_EN.md#checks) and [price](TZ_MANUAL_PRICE_EN.md#checks) checks. Compare initial and final dictionary values in the model.

| Scenario | Expected result |
|---|---|
| R=7 in N=1 and 11, price edited, N=11 locked before commit | No changes to either revision, price or composition. After release one save increments both revisions. |
| Full registry, obsolete R=7, new replacement | Keep R=7 with new reference and new price or zeros. Reuse R=9 if the destination exists there. One affected N with a duplicate rejects the whole change. |
| 31 current designs, last one referenced | Show 30 of 31. The last remains current. Verify an unbound price through use counts 0→1→2→1→0. |
| Two stations, two paid orders for N, cancellation and completion in either order | Reserve 999,998→999,999→1,000,000. Test save, load, refresh and single charging in game. |

**Integration checks in the completed editor.** Use the [test bench results](TZ_EDITOR_LAYOUT_EN.md#test-bench-results) as reference cases. Acceptance does not require rerunning the individual experiments.

1. In `custom_gui` show two active designs, an obsolete revision and a lost reference together. Compare the name and revision across the row, tooltip and price window. If the name is lost, retain the kind, marker, target and template count. Compare by reference. Check logs and look for leftover empty fleets after closing while paused, saving and reloading.
2. On all three station types compare actual visibility conditions, icon, name, tooltip and the C added to the draft. Include edge rows, a 56-pixel shift after filtering and [lure variants](TZ_GENERATION_EN.md#runtime-use) based on encountered species. Model missing and mismatched row halves.
3. Collapse a section near the end, change tab and slot, return and expand it. Check state retention by column and G, access to the last row and the button's code after reflow. Sections start expanded in a new session. Space after the content is acceptable.
4. Follow the [defense scenarios](TZ_DEFENSE_CATALOG_EN.md#checks) to compare platforms and cannons separately with purchase and replacement lists. Check the 30-of-31 cutoff and access from the template to an active revision outside the selection.

The [end-to-end check](TZ_GENERATION_EN.md#end-to-end-check) covers card use from selection to purchase and installation. See [approved decisions](TZ_EDITOR_LAYOUT_EN.md#approved-decisions) for storage, navigation and window behavior.

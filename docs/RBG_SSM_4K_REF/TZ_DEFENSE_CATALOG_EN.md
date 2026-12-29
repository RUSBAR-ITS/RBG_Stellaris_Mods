# RBG_SSM_4K_REF — shared defense catalog and design rebinding

## Contents

- [Scope](#scope)
- [Catalog and registry](#catalog-and-registry)
- [Global rebinding](#global-rebinding)
- [Saving and cancelling](#saving-and-cancelling)
- [Checks](#checks)

[Русский](TZ_DEFENSE_CATALOG_RU.md) · **Approved on 29 December 2026 as part of the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md)** · Stellaris `v4.6.*`

Related sections cover [registry fields](TZ_DATA_EN.md#empire-registry) and the [shared save procedure](TZ_PROCESSES_EN.md#saving).

## Scope

Refactor the Defense tab to share a single empire catalog across starbases, orbital rings and deep space citadels. Players use the same catalog to add designs and replace obsolete revisions. Each station type keeps its ten templates. Equipment rules, costs, build times and order execution are outside the scope of this task.

## Catalog and registry

| Data | Contents and limit |
|---|---|
| Selection catalog | Up to 30 current designs across defense platforms and ion cannons combined. Two columns display them by type. Show a warning when the limit is exceeded. |
| Shared empire registry | 30 persistent slots shared by designs used in templates and current designs with a [saved price](TZ_MANUAL_PRICE_EN.md#draft-and-saving) but no template references. Each entry holds an index, type and reference to a specific revision. An obsolete entry used in templates keeps its slot until replaced or freed after its last use. |
| Contents of one template | Up to 30 distinct designs. Each row stores a registry index and its own target quantity. Unit quantities are independent of the design limit. |

**Shared selection.** During `every_owned_design` count all of the owner's designs that pass `has_ship_owner_type = country` and have type `military_station_small` or `ion_cannon`. Assign K starting at one to the first 30 matches in traversal order. Both kinds share this limit. On overflow, show the displayed and total counts. The registry has its own limit. Replacement in a full registry requires no extra slot.

**Display order.** Split the selection by kind and reverse each column independently. P starts at 1 in each column and K decreases. Use the same sequence for replacements of that kind. For example, with four matches in the order cannon, platform, cannon, platform, the platform column shows K=4, 2 and the cannon column shows K=3, 1. With 31 matches, the thirtieth comes first in its column and the thirty-first is outside the selection.

**Evidence.** In [experiment `.105`](archive/0.0.21/README_EN.md#results) the player confirmed platform order after reversal. The native purchase window lists the two kinds separately, so it supports comparisons within each kind only. It cannot establish a common chronology. The `every_owned_design` entry in `script_documentation/effects.log` specifies no sequence. The [copy experiment](archive/0.0.11/README_EN.md#L158) describes save file order. Do not sort by date, name, ID, registry index or time of addition to the template.

**Registry validation.** Compare available references with the owner's entire collection using `is_same_value`, including revisions beyond the first 30. Check `exists` before accessing or clearing a target. A matching name does not transfer a binding. If a revision leaves the collection, mark it obsolete and show its previous name while available. If the reference is lost, retain the marker, kind, target quantity and template count. The [old name experiment](archive/0.0.11/README_EN.md#obsolete-design-name) covered an event. In `custom_gui`, [experiment `.103`](archive/0.0.21/README_EN.md#results) confirmed the names of two active revisions when switching between price windows.

## Global rebinding

1. Before the player selects a replacement, show the number of distinct templates using the original entry in the row. Count templates with the same number under different station types separately. Omit the separate confirmation dialog and template list.
2. When the player chooses Rebind, offer current designs of the same type from the shared catalog. Explain why the action or a particular replacement is unavailable before the player tries to apply it.
3. Check the [order lock](../RBG_SSM_4K/README_EN.md#L34) for each affected combination of station type and template number. An active order for any of them blocks the entire operation. The [current check](../../RBG_SSM_4K/mod/common/scripted_triggers/rbg_ssm_4k_reserve.txt#L2) uses the selected combination. Preserve the player's selection during the scan.
4. If any affected template already contains the selected revision in another row, reject that replacement everywhere. Keep both rows and all quantities unchanged. The player can choose another design. Adding another unit of a selected design through the regular add action still increases its quantity.
5. Allow a replacement used only in templates that do not reference the original entry. Leave those templates unchanged.

## Saving and cancelling

Until the player saves, show the replacement only in the draft. [Cancel](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_editor.txt#L16) discards the pending rebinding along with other edits. The registry and all saved templates remain unchanged.

When the player clicks the editor's [Save](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_editor.txt#L21) button, recheck the replacement's availability and type, locks and duplicates across all affected templates. If any check fails, leave all bindings unchanged. If all checks pass, apply the replacement to every affected row, preserving row order and target quantities.

| Registry state | Action on save |
|---|---|
| The replacement already has an entry, even if no template uses it | Point affected rows to the replacement's existing index. Free the original slot when no saved template references it. |
| No entry for the replacement | For one source, update the reference in place and retain its index in the templates. Store a new revision selected for several sources only once. [Choose the lowest R](TZ_PROCESSES_EN.md#saving) among the slots freed by those source entries. |

## Checks

- Model 0, 29, 30 and 31 matches, alternating kinds, a single kind and unrelated designs in the traversal. Check membership of the first 30 before reversal, decreasing K as P increases and the same order for replacements. Cover a valid reference outside the list, a full registry, release of the last slot, two revisions with identical names and a lost reference.
- In the completed editor, compare each column with the corresponding purchase category using the same set of designs. Include several cannons and platforms created while paused. After copying, editing, deleting and reloading, compare the refreshed catalog and replacement list. With 31 designs, verify that a previously bound active revision outside the selection remains accessible from the template and is never marked obsolete.
- Use design A in starbase 01 and ring 01 with targets of 20 and 12. The row should report two templates. If the ring also contains B, replacing A with B is unavailable in both templates. Verify that the starbase target remains 20. Check that an order on the ring alone blocks rebinding and that the lock clears after the last order ends.
- In separate runs, select design C with no registry entry and design D used only by citadel 05. In each run click Cancel and compare the registry and templates with the baseline. Select the replacement again and click Save. After reloading, C should have the original index of A in the first run. In the second run, all three templates should reference the existing index of D. The starbase and ring targets remain 20 and 12, and the citadel template stays unchanged.
- After selecting a replacement, lock one affected template before saving. Verify that the final check rejects the replacement in every template and leaves the registry unchanged.
- In game, check labels in both columns and template rows, the template count, overflow warning, explanations for blocked actions and selection without additional confirmation. Compare `game.log`, `error.log` and saves. Run these checks after implementation.

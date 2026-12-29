# RBG_SSM_4K_REF — catalog scrolling

## Contents

- [Goal](#goal)
- [List length modes](#list-length-modes)
- [Catalog and rows](#catalog-and-rows)
- [Checks](#checks)

[Русский](TZ_SCROLL_CATALOG_RU.md)

**Deferred draft.** The scenarios remain available without a target version. The [defense design flag specification](TZ_DESIGN_FLAG_EN.md) was approved for 0.0.5.

## Goal

Test whether Stellaris `v4.6.*` updates the scroll range when the number of populated rows changes in an open window. The viewport always fits four complete rows. Use the native `right_vertical_slider` in a `containerWindowType` for wheel scrolling and thumb dragging. No scroll buttons or scripted scroll offset are needed.

## List length modes

The `event rbg_ssm_4k_ref.1` command opens the full catalog with a limit of 2. A single selector outside the scrollable area shows the current limit and cycles through **2 → 3 → 4 → 8 → 10 → 2** without reopening the window.

| Limit | Rows in the full catalog | Expected scrollbar | Rows at the bottom |
|---|---|---|---|
| 2 | 2 | Hidden | 1–2 |
| 3 | 3 | Hidden | 1–3 |
| 4 | 4 | Hidden | 1–4 |
| 8 | 8 | Visible | 5–8 |
| 10 | 10 | Visible | 7–10 |

Keep the separate full catalog and visibility toggle from the [previous test](TZ_VISIBLE_CATALOG_EN.md). Full mode shows the first N entries. Filtered mode shows the first N entries that pass `potential`, or all eligible entries if fewer are available. Changing the filter preserves the limit.

## Catalog and rows

Keep the first four modules in their existing order. Append `trading_hub`, `starbase_laser_battery`, `starbase_mass_driver_battery`, `starbase_hangar_bay`, `detection_array` and `archaeo_rampart`. Use vanilla names and icons.

One pass fills consecutive positions among ten rows up to the selected limit. All modes share a container and the same name and icon functions. Hide unused positions including their frames. Keep the checks on the player's regular capital system starbase, cleanup on close and a maximum call depth of four scripted effects. Log the mode, limit and populated positions.

Changes apply only to REF and its launcher descriptor. Templates, adding components, construction and the working 0.4.0 release are outside this test.

## Checks

- Check parsing, references, both localizations, dimensions, ordering, all five limits in both filter modes, cleanup and call depth synthetically.
- In game, cycle through all five settings while paused. Test the wheel and thumb at 8 and 10 entries. Scroll to the bottom of 10 entries and switch to 2. Verify that rows 1 and 2 appear, the scrollbar disappears and no blank space can be scrolled into view.
- In TEST-1 or TEST-2 with limit 10, switch from full to filtered mode at the bottom. Expect 9 entries with rows 6–9 at the bottom. Check the return to full mode, closing, reopening and logs. If the game retains excess space or an invalid offset, record the behavior for discussion.

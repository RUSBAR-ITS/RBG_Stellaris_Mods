# REF equipment editor and warnings

## Contents

- [Mockups and scope](#mockups-and-scope)
- [Catalog and contents](#catalog-and-contents)
- [Preview and reasons](#preview-and-reasons)
- [Footer](#footer)
- [Acceptance checks](#acceptance-checks)

## Mockups and scope

**Approved 29 December 2026 · option A, cross aligned with arrows** · [Русский](TZ_EDITOR_UI_RU.md)

Addendum to the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md) for REF 0.0.27 and Stellaris `v4.6.*`. The seven requests cover the Equipment tab, including explanations for skipped items. Keep the 1440 × 1944 window, four independent scroll areas, draggable title and [session safeguards](TZ_EDITOR_FIXES_EN.md). Composition rules, calculations, saving and the queue stay unchanged. Defense remains disabled.

[Full window](EDITOR_UI_PROPOSAL_EN.svg) · [Two remove button positions and tooltips](EDITOR_UI_DETAILS_EN.svg)

![Editor proposal with a disabled beastport and a skipped refinery](EDITOR_UI_PROPOSAL_EN.svg)

Icons are schematic. Keep the original equipment art in game. Figures illustrate the layout. The table shows items 2–5, with the first item scrolled out of view. The tooltip sheet also shows a separate example with two skipped items.

## Catalog and contents

1. **Checkboxes.** Replace the parentheses and text cross with a separate square with checked and unchecked states. Put it to the right of the building name and before the Show in the construction menu label. Follow the [SSM 4K 0.4.0](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui) pattern using the `GFX_tiles_frame_button` frame and the native `TRIGGER_PASS` mark. Clicking anywhere on an enabled row toggles it exactly once.
2. **Padding.** In both columns leave 18 units between the icon cell and the text, matching the contents list. The icon cell spans 112 units. Text starts 130 units from the left edge. Reserve separate space for the checkbox and long labels. Align wrapped lines with the start of the first line. Show the full name on hover.
3. **Unavailable additions.** Keep visible items that cannot be added in place. Dim their icons, names and controls. Explain the specific restriction on hover. Apply the same compatibility, dependency, quantity and new group limits as the [selection action](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_editor.txt). Refresh immediately after edits. A selected building offers removal. Restrictions on additions must allow the player to remove a selected building from an editable template.
4. **Group removal.** Use a red graphical cross in a square matching the arrow buttons in visible size and style. **Option A** aligns the three controls. **Option B** separates removal from the arrows in the top right corner of the row. Option A is approved. Option B is shown for comparison only. Both hit areas stay within their row. The window close button stays unchanged.

![Two removal options and tooltips](EDITOR_UI_DETAILS_EN.svg)

## Preview and reasons

**5. Table.** Pin column headers above four visible rows of 51 units each. Use thin row and column separators. Dimensions use window coordinates. The scrollbar occupies a separate area on the right.

| Field | Start X | Width | Alignment |
|---|---:|---:|---|
| Preview | 22 | 646 | Name on the left with 18 units of padding |
| Goal | 668 | 78 | Centered, up to three digits |
| Have | 746 | 78 | Centered, up to three digits |
| Build | 824 | 78 | Centered, with a “To build” tooltip |
| Status | 902 | 470 | Icon and brief explanation on the left |

Total width is 1350. Values from 0 to 300 must fit their columns. Use neutral numbers for a normal shortfall. Green means construction, gray indicates a met target and red indicates a blocking condition. Use light purple `§U` (`#CCB3FF` from `interface/fonts.gfx`) and a warning symbol for warnings both in the table and on the status line. Keep the explanation visible alongside the color.

**Unavailable additions and local skips.** A beastport is disabled when the template includes a shipyard. Name the shipyard in the template when that is the reason. If the restriction comes from the station or system, identify that source. A template can include a Nebula Refinery outside a nebula. If one is needed, show “Skipped — outside a nebula” and zero to build. Exclude it from cost and time. If the goal has been met, show “Already present”.

**Three levels of explanation.**

- Show a short reason for each skip directly in the table. For a blocked order, identify the unmet requirement.
- On status hover, explain the condition and how to meet it. For compound conditions identify the part that failed.
- When the status line reports skipped items, show their count. Its tooltip lists each skipped item once in template order with its name and reason. Keep the list in the tooltip when a higher priority restriction occupies the line. Preserve [message priorities](TZ_EDITOR_LAYOUT_EN.md#status-bar).

The [projection](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_presentation.txt) in 0.0.27 stored `ui_why` per row and a shared `ui_skipped` flag. Code 10 denotes a local skip, 19 a met goal. Count rows with code 10. Use the result of the corresponding [station check](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_local.txt) for the reason. If needed, keep further detail in the preview for the session. Do not repeat the calculation or resolve the station in localization. Clear obsolete explanations on changes to order, quantity, slot and contents.

## Footer

**6. Height.** The visibility control on the left spans 120 units. Cancel and Save on the right each span 58 units with a 4 unit gap. The block starts at 1724 and ends at 1844. Check the visible border and the full list item pitch.

**7. Width.** Both totals, the actions and the status line share edges at 22 and 1418. The visibility control spans 796 units, the gap 20 and each right button 580. The [layout](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_editor.gui) in 0.0.27 reserved 580 for the list while the option template and button each spanned 540. Align both visible buttons accounting for list margins.

## Acceptance checks

**Before launching the game.** Check both languages for layout, checkbox bindings, button bounds, long labels and the numbers 0, 9, 10, 100 and 300. Compare the enabled state of each visible item to the actual operation. Cover shipyard and beastport, deselecting a building at the limit, single and multiple skips, clearing skips on edit, a concurrent blocking condition, reordering and switching slots. Use the [catalog](CATALOG_462_EN.md) to check explanation coverage for all local conditions. Keep `optimize_memory` and the [group size guard](../../Instruments/RBG_SSM/ref_ui/tests/test_ui.py) below 1024 by the project estimate. Avoid duplicating the full catalog for every row and reason.

**In game after implementation.** The user opens the editor at a station outside a nebula. In one session check the boxes, the beastport explanation, the refinery status and tooltips, alignment during scrolling and the selected removal layout. No separate repeat of previous template storage or ship list tests is needed.

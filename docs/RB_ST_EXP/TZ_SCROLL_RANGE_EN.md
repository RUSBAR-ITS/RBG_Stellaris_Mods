# RB_ST_EXP 0.0.7 — Testing the scroll range

## Contents

- [Goal](#goal)
- [Two control windows](#two-control-windows)
- [Checks and interpretation](#checks-and-interpretation)

## Goal

Deferred draft for Stellaris 4.6.2 (`v4.6.*`). Neither window was added. The [comparison with construction queues](VANILLA_CHANGES_EN.md#how-dragging-works) showed that both windows use the same handler and retain the coordinate mismatch at 200% scale. [Русская версия](TZ_SCROLL_RANGE_RU.md) · [Results for 0.0.6](VANILLA_CHANGES_EN.md#centering-and-scrolling)

Check whether the same thumb can be dragged outside the section that gets rebuilt and whether content extending past the left edge affects dragging. In UI Overhaul Dynamic, the astral action rows in `interface/discoveries_view.gui` start to the right of the left edge. In the designer, a wide grid extends beyond both edges. The role of this difference remains unknown.

## Two control windows

Temporarily add two `containerWindowType` children directly inside `ship_designer` in the [designer](../../RB_ST_EXP/mod/interface/ship_designer.gui), over the ship model and outside `sections`. Both use the unchanged [0.0.6 scrollbar](VANILLA_CHANGES_EN.md#centering-and-scrolling) through `horizontalScrollbar = "rb_st_exp_section_scrollbar"`, with `clipping = yes` and `smooth_scrolling = no`. Each window measures 294 × 64. Both contain the same six distinct markers spaced 147 units apart, spanning 882 units. Markers pass mouse input through. Use game sprites without adding textures or labels.

| Window | Position | Row origin X | Estimated range |
|---|---|---:|---:|
| Left `rb_st_exp_scroll_left` | 400, 356 | 0 | 0…588 |
| Right `rb_st_exp_scroll_center` | 718, 356 | −294 | −294…294 |

Keep `section_instance_entry`, live slots, styles, game settings and dependencies intact. The experiment does not introduce a shared scrollbar for the ship. Update both descriptors, the changelog and the list of affected objects at build time. The control windows are for this experiment only.

## Checks and interpretation

Before launch, verify GUI syntax, scope, three bindings to the same scrollbar, equal row widths and placement between the live grids. With an 86-unit thumb, estimated travel is 208 units in each window.

In game, open a Soviet corvette. In each window and in the live section, test the wheel, then grab the middle of the thumb and drag right and left. Record movement while holding, after release and after double-clicking. Move all three scrollbars away from the start and install a component. Compare positions and check `error.log`.

- Only the left control works — investigate the negative lower bound. First check whether both ends of each row are reachable.
- Both controls work and the section fails — investigate input handling inside the section list.
- Neither control allows dragging — the failure also occurs outside the section. Check the container's own input handling separately.
- Only the section loses its position after installation — this is consistent with rebuilding the section. It does not explain the drag failure.

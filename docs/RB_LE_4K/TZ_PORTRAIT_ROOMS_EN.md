# Leader Editor 4K 0.0.2 — portrait room specification addendum

## Contents

- [Cause](#cause)
- [Change](#change)
- [Verification](#verification)

## Cause

Approved on 17 December 2026. [Русский](TZ_PORTRAIT_ROOMS_RU.md)

The gender change screen shows the lower left portion of the operating room. The table and overhead lamp fall outside the frame. In `diplomacy_event_view.gui`, Proper 4K UI already scales the portrait and room together by 1.8. It uses the original 952 × 340 `diplomacy_portrait_mask.dds`. The 1714 × 612 dimensions in the [original specification](TZ_EN.md#portrait-backgrounds) correspond to the result of scaling.

## Change

Replace the build requirement for the three backgrounds. The [builder](../../Instruments/Proper_4K_Artwork/build.py) must copy the [released DDS files from RB_LE 1.1.0](../../RB_LE/mod/gfx/portraits/city_sets/) byte for byte into `RB_LE_4K/mod/gfx/portraits/city_sets/`. Preserve 952 × 340, BC3 (DXT5) and ten levels down to 1 × 1. Remove the extra room resizing and encoding step.

Update only Leader Editor 4K to 0.0.2 in the builder and both descriptors. Update the documentation and changelog. Preserve the frame, mask, leader scale and position, events, other images and playset. Leave standard RB_LE, PDE_4K and PCE_4K unchanged.

## Verification

Before launching the game, compare the three DDS files with the originals, decode all 30 levels and compare two builds. Of the 1718 distributed files, only the three rooms and `descriptor.mod` may differ from 0.0.1.

In game at 100% UI scale the user checks [five screens](../RB_LE/PORTRAIT_ROOMS_0_2_3_EN.md). The office (`rb_le.29`, `rb_le.60`) shows the full composition. The operating room (`rb_le.50`) shows the table, manipulators and overhead lamp. The salon (`rb_le.25`, `rb_le.26`) shows the chair and mirror on the right. There are no empty strips along the frame. Cycling appearances and returning to the leader preserve the background and portrait positions.

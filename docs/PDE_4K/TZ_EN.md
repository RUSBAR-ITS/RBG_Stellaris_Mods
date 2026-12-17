# (Cheat/Debug) Planetary Deposits Editor 4K specification

## Contents

- [Edition scope](#edition-scope)
- [Event illustrations](#event-illustrations)
- [Decision icon](#decision-icon)
- [Cover and documentation](#cover-and-documentation)
- [Preflight checks](#preflight-checks)
- [In-game acceptance](#in-game-acceptance)

## Edition scope

Approved on 17 December 2026. [Русский](TZ_RU.md)

Prepare a standalone 4K edition of [`PDE 2.2.1`](../../PDE/descriptor.mod) for Stellaris `v4.6.*` at **100% (1.0)** UI scale. The player selects one edition per playset. Leave the regular edition and its launcher entry unchanged.

Load order

[UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360) → [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776) → [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463) → **(Cheat/Debug) Planetary Deposits Editor 4K**

| Setting | Value |
|---|---|
| Launcher and Steam title | `(Cheat/Debug) Planetary Deposits Editor 4K` |
| Distribution directory | `PDE_4K/` |
| Local launcher entry | `PDE_4K.mod` → `PDE_4K/` |
| First build | `version="0.0.1"`, `supported_version="v4.6.*"`, `Utilities` |

List the first three dependencies in the order above and set `picture="thumbnail.png"` in both `descriptor.mod` and the external `.mod`. Omit the original Workshop ID (`remote_file_id` of `3736776523`). Set `path` to the distribution directory only in the external file. Leave the playset untouched and the build unpublished.

Keep `common/`, `events/`, `localisation/` and `interface/` byte-identical to `PDE/`. Preserve all game identifiers and texture paths. Reserve `cdpd_4k_` for any new custom identifiers. Leave shared windows and fonts to the dependencies. Bottom padding in event descriptions remains [a separate task, UI-4K-001](../../TO_DO_EN.md#ui-4k-001--bottom-padding-in-event-windows).

## Event illustrations

The illustration in `CDPD.2` fills only the middle of the frame. All 599 DDS files under `gfx/event_pictures/` in the installed Proper 4K UI 0.1 measure 810 × 270. The `event_picture` widget in `interface/eventwindow.gui` retains `scale = 1.5`. The old 450 × 150 texture renders at about 675 × 225. The target is 1215 × 405 before masking, matching standard events.

Use [cdpd_event_pictures.gfx](../../PDE/interface/cdpd_event_pictures.gfx) as the inventory. For each of the 27 paths, take the [matching 2172 × 724 PNG](../PDE/artwork/) and export an uncompressed RGB24 DDS at 810 × 270 directly from that original. Keep the entire composition and the standard `gfx/interface/situation_log/event_mask.dds` mask. The window applies the 1.5 scale.

| Screen | Artwork binding |
|---|---|
| [Main menu](../../PDE/events/cdpd_menu_events.txt) `CDPD.2` | [Filling the basin](../PDE/artwork/cdpd_main_menu_basin.png) |
| [Add screens](../../PDE/events/cdpd_add_events.txt), 268 visible events | Keep the section image or its closest illustrated ancestor according to the [artwork map](../PDE/TZ_EVENT_PANEL_EN.md). Retain the image when paging. |
| [Removal](../../PDE/events/cdpd_remove_events.txt) `CDPD.4` | [Remove deposits](../PDE/artwork/cdpd_remove_deposits.png) |

All 27 original DDS files matched their `*_450x150.png` previews pixel for pixel. Use the previews to verify image selection.

## Decision icon

Keep `icon = decision_cdpd_editor` in the [decision](../../PDE/common/decisions/cdpd_decisions.txt). Export the [1254 × 1254 instrument artwork](../PDE/artwork/cdpd_decision_editor.png) to `gfx/interface/icons/decisions/decision_cdpd_editor.dds` at 81 × 81 with alpha. This matches `decisions/default.dds` in Proper 4K UI. Keep standard lookup by name without registering an extra sprite.

The 45 × 45 icon already fills its slot in the original screenshot. Compare its bounds in game before and after replacement at the same scale. Aim for sharper detail with the same footprint. If its displayed size changes, record the result before considering changes to the shared interface.

## Cover and documentation

Append `4K` to the title on the [PDE cover](../PDE/artwork/cdpd_workshop_cover.png). Preserve the composition of the [current cover](../../PDE/thumbnail.png) and the 512 × 512 `thumbnail.png` size.

Under `docs/PDE_4K/` prepare a guide, changelog, list of affected vanilla files and functions and [Steam description](../PDE/WORKSHOP_DESCRIPTION_EN.txt) in Russian and English. Explain the Proper 4K UI requirement, load order, 100% scale and choice of one edition. Keep existing credits and thank vexo following [ESS 4K](../RBG_ESS_4K/WORKSHOP_DESCRIPTION_EN.txt). Keep test output under `TMP/PDE_4K/` outside the distribution.

## Preflight checks

1. Verify both descriptors, cover and distribution contents. Compare all unchanged directories against PDE 2.2.1 by path and file contents. Exclude duplicate files, working PNGs and shared GUI files.
2. Decode all 28 DDS files. Check dimensions, format, icon transparency and correspondence with the chosen originals. Compare each of the 270 visible events’ `id` and `picture` pairs with the source edition and resolve each reference to one file. Confirm all 27 sprites are used and all 272 hidden events remain picture-free.

## In-game acceptance

The player tests at 3840 × 2400 and, where possible, 3840 × 2160 at 100% with Russian and English text.

1. Open the editor through the decision on an owned colony and an uncolonized body inside the empire. Compare the icon with adjacent decisions and the banner with a vanilla event. The image should fit the frame without wide empty margins, displacement or clipping of the main subject.
2. Visit planetary and orbital deposits, blockers and removal. Check inherited artwork in a nested section and [wraparound paging](../PDE/TZ_NAVIGATION_EN.md) in both directions. Go back and reopen on another body.
3. In a test game, add and remove an available feature and verify the target and result. Compare `error.log` with a run using the same mods and regular PDE. Expect no new event, sprite or texture loading errors.

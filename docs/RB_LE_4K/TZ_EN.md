# Leader Editor 4K specification

## Contents

- [Edition scope](#edition-scope)
- [Event illustrations and decision](#event-illustrations-and-decision)
- [Portrait backgrounds](#portrait-backgrounds)
- [Trait icons](#trait-icons)
- [Cover and documentation](#cover-and-documentation)
- [Preflight checks](#preflight-checks)
- [In-game acceptance](#in-game-acceptance)

## Edition scope

Approved on 17 December 2026. [Русский](TZ_RU.md)

Prepare a standalone 4K edition of [`RB_LE 1.1.0`](../../RB_LE/mod/descriptor.mod) for Stellaris `v4.6.*` at **100% (1.0)** UI scale. The player selects one edition per playset. Leave the regular edition and its launcher entry unchanged.

Load order

[UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360) → [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776) → [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463) → **Leader Editor 4K**

| Setting | Value |
|---|---|
| Launcher and Steam title | `Leader Editor 4K` |
| Distribution directory | `RB_LE_4K/mod/` |
| Local launcher entry | `RB_LE_4K.mod` → `RB_LE_4K/mod/` |
| First build | `version="0.0.1"`, `supported_version="v4.6.*"`, `Utilities` |

List the first three dependencies in the order above and set `picture="thumbnail.png"` in both `descriptor.mod` and the external `.mod`. Omit the original Workshop ID (`remote_file_id` of `3852124885`). Set `path` to the distribution directory only in the external file. Leave the playset untouched and the build unpublished.

Keep `common/`, `events/`, `localisation/` and `interface/` byte-identical to `RB_LE/mod/`. Preserve all game identifiers and texture paths. Reserve `rb_le_4k_` for any new custom identifiers. Leave shared windows and fonts to the dependencies. Bottom padding in event descriptions remains [a separate task, UI-4K-001](../../TO_DO_EN.md#ui-4k-001--bottom-padding-in-event-windows).

## Event illustrations and decision

Preserve [sprite registrations](../../RB_LE/mod/interface/rb_le_artwork.gfx) and the [mapping of 15 illustrations to 69 screens](../RB_LE/ARTWORK_INTEGRATION_0_2_1_EN.md). Export the [2172 × 724 originals](../RB_LE/artwork/) as uncompressed **810 × 270** RGB24 DDS files in `gfx/event_pictures/`. Keep the entire composition and the standard `gfx/interface/situation_log/event_mask.dds` mask. Proper 4K UI 0.1 applies a 1.5 scale in `eventwindow.gui`. The expected size before masking is 1215 × 405.

Use the matching PNG basename for 11 images. The four exceptions were identified by comparing the pixels of the RB_LE 1.1.0 DDS files with the approved `*_450x150.png` previews.

| DDS basename | Approved PNG |
|---|---|
| `rb_le_personnel_department` | [rb_le_personnel_department_intake.png](../RB_LE/artwork/rb_le_personnel_department_intake.png) |
| `rb_le_experience` | [rb_le_experience_album_v2.png](../RB_LE/artwork/rb_le_experience_album_v2.png) |
| `rb_le_veteran_traits` | [rb_le_veteran_traits_v2.png](../RB_LE/artwork/rb_le_veteran_traits_v2.png) |
| `rb_le_destiny_traits` | [rb_le_destiny_traits_peacekeeper.png](../RB_LE/artwork/rb_le_destiny_traits_peacekeeper.png) |

For the [Personnel Department decision](../../RB_LE/mod/common/decisions/rb_le_personnel.txt), use the [1254 × 1254 original](../RB_LE/artwork/rb_le_decision_personnel_department.png). Export `gfx/interface/icons/decisions/rb_le_decision_personnel_department.dds` at 81 × 81 with alpha, matching `decisions/default.dds` in Proper 4K UI. Verify the displayed icon bounds in game.

## Portrait backgrounds

As of 0.0.2, the [portrait room addendum](TZ_PORTRAIT_ROOMS_EN.md) supersedes the size and build requirements in the next paragraph. Use the three existing 952 × 340 DDS files with ten levels from the regular edition. The screen assignments in the table still apply.

Keep `picture_event_data.room` and the live portrait for the [five portrait screens](../RB_LE/PORTRAIT_ROOMS_0_2_3_EN.md). Export three matching DDS files under `gfx/portraits/city_sets/` from 2098 × 749 PNGs. Target **1714 × 612**, matching `caravaneer_galatron_room.dds` in Proper 4K UI. Keep the original RB_LE BC3 (DXT5) format. A full chain of 11 mip levels including the base ends at 1 × 1. Verify framing in game because a reference texture’s dimensions alone cannot establish the character’s position.

| Events in `rb_le` | Source | Display |
|---|---|---|
| 29, 60 | [Interview room](../RB_LE/artwork/rb_le_interview_room.png) | Personal Details and Background, selected leader |
| 50 | [Operating room](../RB_LE/artwork/rb_le_operating_room.png) | Change Gender, selected leader |
| 25, 26 | [Beauty salon](../RB_LE/artwork/rb_le_beauty_salon_room.png) | Portrait and variant selection, preview appearance |

Preserve the [selected leader](../../RB_LE/mod/common/inline_scripts/rb_le/selected_leader_screen.txt) and [preview](../../RB_LE/mod/common/inline_scripts/rb_le/portrait_screen.txt) bindings and all files in `gfx/portraits/asset_selectors/` and `gfx/portraits/portraits/`. Event 28 retains its personnel file illustration.

## Trait icons

The [registry](../../RB_LE/mod/interface/rb_le_trait_texticons.gfx) contains 1619 unique text sprites. Use **43 × 43** in the first 4K build, up from 24 × 24. This matches 24 × 1.8 rounded to the nearest pixel and comparable Proper 4K UI assets such as `gfx/interface/icons/agenda.dds`. The `event_window_option_entry` row is 58 pixels tall at both target resolutions. Verify actual text and icon bounds in game.

Use the [RB_LE build process](../../Instruments/RB_LE_Build_Support/README_EN.md) and the existing [layer compositor](../../Instruments/RB_LE_Basic_Traits/icons.py). Render 4K icons from the original layers before the regular 24 × 24 reduction. Preserve centering, layer order, tints, frames, transparency, variant conditions and reuse of identical combinations. Retain existing filenames and 32-bit DDS with alpha in `gfx/interface/icons/rb_le_traits/`.

Allow size selection during icon generation and [validation](../../Instruments/RB_LE_Basic_Traits/verify.py). The default build and its checks must still require 24 × 24. Require exactly 43 × 43 in 4K mode. Keep the shared parser and catalog rules. Exclude regenerated gameplay logic from the distribution. Document reproduction steps in both languages alongside the tool.

## Cover and documentation

Append `4K` to the title on the [Leader Editor cover](../RB_LE/artwork/rb_le_workshop_cover.png). Preserve the [current thumbnail](../RB_LE/artwork/thumbnail.png) composition and the 512 × 512 `thumbnail.png` size.

Under `docs/RB_LE_4K/` prepare a guide, changelog, list of affected vanilla files and functions and [Steam description](../RB_LE/WORKSHOP_DESCRIPTION_EN.txt) in Russian and English. Explain the Proper 4K UI requirement, load order, 100% scale and choice of one edition. Keep existing credits and thank vexo following [ESS 4K](../RBG_ESS_4K/WORKSHOP_DESCRIPTION_EN.txt). Keep test output under `TMP/RB_LE_4K/` outside the distribution.

## Preflight checks

1. Verify the descriptors, cover and distribution contents. Compare unchanged directories with RB_LE 1.1.0. After expanding templates, check 69 illustrated events, five portrait screens and four hidden events 20, 27, 62 and 90.
2. Decode all 1638 DDS files. Check 15 illustrations, one decision icon, three backgrounds with their mip chains and 1619 nonempty trait icons. Cross-check both localizations, the registry and the files for missing or duplicate entries.
3. In separate working directories, verify standard 24 × 24 and 4K 43 × 43 output. Compare file lists, identifiers and variants. Repeated runs with the same inputs must reproduce the same results. Exclude intermediate images and reports from the distribution.

## In-game acceptance

The player tests at 100% on 3840 × 2400 and, where possible, 3840 × 2160 with Russian and English text.

1. Open Personnel Department on an owned colony and compare the icon with adjacent decisions. Check all four leader lists, the personnel file, experience and illustration changes. Compare frame coverage with a vanilla event.
2. Visit all five portrait screens. Check the character on the left and objects on the right, cycle variants, cancel and return to the selected leader. Expect no blank margins, displacement or stretching.
3. Check basic, veteran, destiny and negative traits, removal, rank changes, ruler and regular leader icon variants, long labels and paging. The whole icon must fit its row without overlapping text or neighboring buttons. Compare `error.log` against regular RB_LE under the same conditions. Expect no new graphics, portrait or event errors.

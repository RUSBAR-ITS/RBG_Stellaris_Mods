# Leader Editor 0.2.1 artwork integration

## Contents

- [Release assets](#release-assets)
- [Event illustration mapping](#event-illustration-mapping)
- [Portrait screens](#portrait-screens)
- [Verification](#verification)

## Release assets

This specification is approved. Version 0.2.1 for Stellaris `v4.6.*` will use the 17 approved images. The distribution root is `RB_LE/mod/`.

- Copy the 512 × 512 [Workshop cover](artwork/thumbnail.png) to the distribution root as `thumbnail.png` and reference it in the mod descriptor.
- For the `rb_le_personnel_department` decision, use the 45 × 45 [personnel dossier icon](artwork/rb_le_decision_personnel_department_45x45.png). Save the DDS under `gfx/interface/icons/decisions/` and reference it through the decision’s `icon` field.
- For the 15 event illustrations, use the approved 450 × 150 PNGs listed below. Save each DDS at the same size under `gfx/event_pictures/`. Register `GFX_rb_le_evt_*` sprites using the vanilla `gfx/interface/situation_log/event_mask.dds` mask, following the `GFX_evt_galactic_senate` definition.

## Event illustration mapping

The table lists event numbers in the `rb_le` namespace. Each branch keeps its illustration when paging or opening its subcategories.

| Events | Screen | Approved illustration |
| --- | --- | --- |
| 1 | Personnel Department | [personnel_department_intake](artwork/rb_le_personnel_department_intake_450x150.png) |
| 2 | Ruler register | [ruler_dossier](artwork/rb_le_ruler_dossier_450x150.png) |
| 3 | Commander register | [commander_dossiers](artwork/rb_le_commander_dossiers_450x150.png) |
| 4 | Official register | [official_dossiers](artwork/rb_le_official_dossiers_450x150.png) |
| 5 | Scientist register | [scientist_dossiers](artwork/rb_le_scientist_dossiers_450x150.png) |
| 12, 28 | Personnel file and unconfirmed portrait-change message | [personal_dossier](artwork/rb_le_personal_dossier_450x150.png) |
| 21 | Change personal ethic | [personal_ethic](artwork/rb_le_personal_ethic_450x150.png) |
| 22–24 | Change age, rejuvenate and age | [change_age](artwork/rb_le_change_age_450x150.png) |
| 61 | Former occupation list, all pages | [former_occupation](artwork/rb_le_former_occupation_450x150.png) |
| 40–43 | Experience and level, including granting XP, removing XP and lowering the level | [experience_album_v2](artwork/rb_le_experience_album_v2_450x150.png) |
| 30–32 | Traits, the Add Traits landing page and the removal list | [traits](artwork/rb_le_traits_450x150.png) |
| 100–136 | Basic Traits and all subcategories | [basic_traits](artwork/rb_le_basic_traits_450x150.png) |
| 33–34 | Veteran class and Veteran Traits | [veteran_traits_v2](artwork/rb_le_veteran_traits_v2_450x150.png) |
| 35–39 | Destiny Traits and all subcategories | [destiny_traits_peacekeeper](artwork/rb_le_destiny_traits_peacekeeper_450x150.png) |
| 200–205 | Negative Traits and all subcategories | [negative_traits](artwork/rb_le_negative_traits_450x150.png) |

Pass the sprite to the shared `register_events` and `editor_screen` templates. Record trait catalogue mappings in `Instruments/RB_LE_Basic_Traits/build.py` so subsequent builds reproduce them.

## Portrait screens

Personal Details (29), Change Gender (50) and Background (60) display the selected leader through `selected_leader_screen`. Portrait editing and variant selection (25, 26) display the current preview through `portrait_screen`. Event 28 uses a standard window to report an unconfirmed change and gets the personnel file illustration. Hidden events 20, 27, 62 and 90 run without a window.

## Verification

- Decode and check the dimensions of the 16 DDS files. Verify that each texture exists and each sprite reference resolves uniquely. Compare the distributed cover PNG with the approved copy.
- Expand the templates and check all 69 illustrated events against the table, as well as the five portrait screens and four hidden events. Verify the mappings after regenerating the trait catalogues.
- In game, check the decision icon, all four registers, opening a dossier, paging a long catalogue, all four trait branches and the live portrait preview. Check the cover in the launcher. Review the game log for RB_LE graphics loading errors after launch.

# Leader Editor 0.2.2 — Personnel Department interview room

## Contents

- [Artwork and event mapping](#artwork-and-event-mapping)
- [Verification](#verification)

## Artwork and event mapping

The five live portrait screens share a Personnel Department interview room. A quiet wall on the left frames the character. A terminal on the right displays an open personnel file. The room is the eighteenth image in the set. [Source artwork](artwork/rb_le_interview_room.png)

The `selected_leader_screen` template displays the selected leader in Personal Details (29), Change Gender (50) and Background (60). The `portrait_screen` template displays the appearance preview in events 25 and 26. Both use `rb_le_interview_room` from `gfx/portraits/city_sets/`. The texture matches the 952 × 340 dimensions of vanilla `ethic_spaceship_room.dds`.

## Verification

Decode the DDS and verify both template references across all five events. In game, open Personal Details and Change Portrait, browse an appearance variant and return to the selected leader. Check portrait placement and terminal visibility in both windows.

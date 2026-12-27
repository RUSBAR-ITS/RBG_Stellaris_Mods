# RBG_SSM_4K — plan after 0.2.0

## Contents

- [Next version](#next-version)
- [Scope and effect checks](#scope-and-effect-checks)
- [Other decisions](#other-decisions)

[Русский](PLAN_RU.md) · [Current version](README_EN.md) · [Consolidated 0.2.1 specification](TZ_021_EN.md)

## Next version

Trial 0.2.1 removes the `finish_pending` restriction for 13 components across all ten templates. The player-tested 0.2.0 remains in `RBG_SSM_4K/mod`.

- Remove the preview-only label and the purchase and installation restrictions triggered by the presence of `on_finished` for these components.
- Retain technology, local eligibility, compatibility, limit, queue and stock checks. Continue to charge only for eligible shortfalls. Installed and skipped items remain excluded.
- Install through `set_starbase_module` and `set_starbase_building`. Leave `on_finished` to the engine. Invoking the effects again manually could duplicate events.
- [Tab subtotals and combined order totals](TZ_TAB_TOTALS_EN.md) are included in the trial.

## Scope and effect checks

| Components | In-game evidence |
|---|---|
| Beastport (`beastport`) | Installing the first module at Khamkad in `TEST-2.sav` set the construction type to `starbase_beastport`. |
| Five Voidlures (`voidlure_tiyanki`, `voidlure_space_amoeba`, `voidlure_crystalline_entity`, `voidlure_voidworm`, `voidlure_cutholoid`) | In `TEST-3.sav` the Voidworm lure in slot 18 left the previous 17 buildings intact. The owner received a flag and starbase 177 received two timed flags and one `grand_archive.7003` event delayed by 1 800 days. All five use `grand_archive/voidlure`. The other four and the eventual firing of the event remain untested. |
| Shroud Beacon (`shroud_beacon`), Zroni Storm Caster (`zroni_storm_caster`), Nanite Harvester (`nanite_harvester`), Cordyceptic Reanimation Facility (`cordyceptic_reanimation_facility`), Storm Attraction Array (`storm_attraction_computer`), Storm Repulsion Array (`storm_repelling_computer`), Psionic Projector (`aura_emitter`) | These seven components have not been tested individually in game. The decision to lift the restriction covers them as well. |

Both trials used direct console installation. During implementation test eligibility for all 13 components and retain normal rejections and skips in synthetic checks. In game repeat both trials through a paid template and check for duplicate deliveries and events.

## Other decisions

In 0.2.1 the window has its own “Template editor” heading. The [lock, shortage and pricing specification](TZ_REFINEMENTS_EN.md) is part of the consolidated specification.

- Lock editing of a template number throughout the empire from payment until the last order finishes or is cancelled. The [native queue investigation](RESEARCH_TEMPLATE_LOCK_EN.md) found no direct script query for the number. A refundable reserve trial has been agreed for 01 and 02. Extension to 03–10 depends on in-game results.
- In the shortage tooltip show only the missing amount of each scarce resource for the full order after bonuses.
- Once `rb_st_soviet_technology` is researched, apply the Soviet rate to all designs of each type. Count 4 shields, 4 armor and 12 hull plating components per platform, and 4, 4 and 7 per ion cannon. Count up to 75 auxiliaries once per complete design. Determine the maximum separately for each resource.

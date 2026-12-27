# RBG_SSM_4K — manually saved defense designs

## Contents

- [Goal](#goal)
- [Current evidence](#current-evidence)
- [Procedure](#procedure)
- [Checks and outcome](#checks-and-outcome)

**Approved specification** · [Русский](TZ_MANUAL_DESIGN_RU.md) · [In-game test](RESEARCH_MANUAL_DESIGN_EN.md) · [Cost research](RESEARCH_DEFENSE_COST_EN.md)

## Goal

In Stellaris 4.6.2 (`v4.6.*`), test whether saving a design manually in the Ship Designer can expose its name and complete loadout to SSM for later retrieval. Start with a regular defense platform (`military_station_small`), then repeat for an ion cannon (`ion_cannon`). The design must be accessible before the first unit is built.

The test must leave the native save operation and component definitions intact. It must create no ships, fleets or construction orders. Automatic design, pricing, SSM editor changes and defense purchases are outside this test. Consider a manual-only requirement after a separate test of automatic designs.

## Current evidence

- The entry for `on_ship_designed` in `common/on_actions/00_on_actions.txt` identifies the owner. Both handlers in `events/tutorial_events.txt` operate on the country. Whether the event also supplies the saved design needs verification.
- In vanilla `interface/ship_designer.gui` and Proper 4K UI, `save_button` and `component_slot_button` use `buttonType`. Neither declares a component list passed to script. The [Ship Designer research](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md) covers the internal save command.
- The game stores the name, hull, sections, occupied slots and required components. In `TEST.sav` dated 2210.06.17, «Адмирал Ушаков» has 20 instances each of `REACTOR_BOOSTER_3` and `AUTO_REPAIR`. The snapshot serves as an independent check. The mod does not read save files.
- The game documents `set_design_flag` and `save_global_event_target_as` for `design`. Numbers can be stored with `set_variable` on the owner. The documented scopes for `has_component` are `ship` and `ship_growth_stage`. The game lists `GetDesignName` and `GetDesignNamePersistent` under ships. Reading the name and iterating over slots directly from the design remain unverified.

## Procedure

1. Prepare a separate diagnostic build in `TMP/RBG_SSM/` using the `rbg_ssm_4k_` prefix. Preserve the working 0.1.5 distribution. Point the external `RBG_SSM_4K.mod` at the test build for the check and back at the working build afterwards, leaving playsets untouched.
2. Before the first save, record the owner's existing design references via `every_owned_design`. In the `on_ship_designed` handler, log the invocation, date and available scopes. Check whether `FROM` and `last_created_design` exist, have the right type and match a current design owned by the player. Compare the lists before and after with `is_same_value`. Skip ambiguous matches and report the cause. List order cannot establish identity.
3. Once the design is identified, test access to its name, hull, section positions and templates, slot and component pairs, and required equipment separately. Check the Ship Designer and the saved `design`. Document the source or limitation for each group. Detecting the presence of a component does not establish its count.
4. Store the design reference and available data for the owner. Test whether the exact name can be displayed again without a built ship. Distinguish a stored string, a name resolved through a reference and a one-time log entry. Repeat the read after closing the designer and after reloading the game. Reject stale references. If the loadout is inaccessible, stop at diagnostics and describe the missing interface.

## Checks and outcome

Before launch, check syntax, scopes, unique identifiers and the absence of changes to fleets, resources and queues. Check the handling of two distinct references, repeated saves and ambiguous results. The user runs the game checks on a copy of a single-player save.

| In-game action | Evidence to check |
|---|---|
| While paused, manually save a new platform with a unique Russian name. Reopen the designer and cancel the next edit | Event timing relative to saving and unpausing. Cancelling leaves the record unchanged |
| Save a second design of the same hull. Across four identical slots use the same two weapons in ratios of 3 + 1 and 1 + 3 | Separate names and references. Both layouts and the direction of the swap must be identified exactly |
| Edit one design under its existing name, save a copy under a different name and delete the copy | Track the reference and flags. The other design stays intact. The next check excludes the deleted design |
| Manually save a cannon and an unrelated ship class as a control | The cannon is identified separately. The unrelated ship stays out of the defense catalog |
| Close the designer, save and reload the game | Read the data again, compare with the designer and save snapshot, and check `game.log` and `error.log` |

Full success requires an exact match for name, hull, sections, occupied slots, repeated components and required equipment on both control designs and the cannon. List any partial results separately. Never substitute zeros, estimates or data from the save file for missing values.

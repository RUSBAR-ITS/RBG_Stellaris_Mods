# RBG_SSM_4K_REF 0.0.11 — obsolete design name

## Contents

- [Goal](#goal)
- [Old and new revisions](#old-and-new-revisions)
- [Design with no built platforms](#design-with-no-built-platforms)
- [Safeguards and diagnostics](#safeguards-and-diagnostics)
- [Checks](#checks)

[Русский](TZ_STALE_DESIGN_RU.md) · **Approved specification** · Stellaris `v4.6.*`, build 4.6.2

## Goal

Determine whether the original defense platform name can be shown once the design leaves the player's catalog. Separately check whether a reference survives a manual edit and reload when no platform uses that design. Limit the test to REF. Leave the editor, templates and rebinding unchanged.

## Old and new revisions

On a copy of [REF-COPY](archive/0.0.11/README_EN.md#L149), run `event rbg_ssm_4k_ref.30` immediately after loading while paused. Take A from the player's active probe reference `rbg_ssm_4k_ref_probe_original`. Verify its platform type and absence from the catalog. Leave the original probe unchanged.

**Approved amendment for 0.0.11.** In `.30` select B as the player's only current `military_station_small` revision without a built instance of that revision. Compare references with `is_same_value`. Remove the dependency on `last_created_design`. For zero or multiple distinct candidates, report the reason in a window and the log, then stop without substituting names or creating fleets. Check both failures and independence from catalog order and the last created design. Keep the second test branch unchanged.

Display A and B together. Expect Marshal Pokryshkin and Marshal Kuryshkin, respectively. IDs `83891952` and `9411` and both names are external checks only. Never use them to select designs in script. The source of B applies only to this control save.

## Design with no built platforms

Use a separate copy of [REF-COPY-2](archive/0.0.11/README_EN.md#L158). The only eligible design is Marshal Kryshkin (`9411` in this branch). The baseline contains no built instances of this revision, `upgrade` assignments, construction or upgrade orders, or saved event targets pointing to it. Exclude `REF-NAME-BEFORE` from the lifetime test. Its three otherwise eligible revisions have 112, 84 and 56 upgrade orders. These external references could affect the outcome. Run all commands while paused.

1. `event rbg_ssm_4k_ref.31` selects the player's first current `military_station_small` design with no built ship of that revision. Store the owner and design in separate global targets, mark the test active on the owner and display original name A. Repeated starts must preserve the selection. If no sample qualifies, leave no test state.
2. The player changes the selected design's equipment under its existing name without building platforms. `event rbg_ssm_4k_ref.32` checks the original reference, catalog membership and built instances. Resolve A's name again from the original object if available. If the reference is lost, display “Obsolete design” without accessing the missing object or substituting a design with the same name.
3. Close the window, save under a new name, reload that copy and repeat `event rbg_ssm_4k_ref.32`. Both checks preserve the original binding. Compare the name before editing, after editing and after loading. If the original remains in the catalog or any instances were built, the test conditions have not been met.
4. `event rbg_ssm_4k_ref.33` ends the second test and clears only its own targets and flag. Allow repeated cleanup and cleanup after the design is lost. Prevent cleanup by a different owner.

## Safeguards and diagnostics

- Human single-player only. Recheck console invocations. Prefix new state with `rbg_ssm_4k_ref_stale_`. Do not flag designs. Preserve the catalog, designs and existing probes.
- Use the [tested method](TZ_DESIGN_NAME_EN.md#cleanup-and-isolation) with a separate empty helper fleet for each available row, copying the name from the design and requesting guarded deletion before display. Do not retain fleets across checks. Account for the known change to `last_created_fleet`. Use copies.
- Log the command, date, reference status, catalog membership, built instances, readout or failure reason to `game.log`. Distinguish a lost reference, a missing catalog entry and a display failure. Empty text, a control name or an unresolved substitution counts as failure.

## Checks

- Before launch, check script parsing, unique events, both localizations, versions and document links. Cross-check selection against saves. Cover lost references, repeated starts, owner mismatch, missing samples and repeated cleanup.
- In game, the player checks the windows, `game.log`, `error.log` and saves. The first branch needs two correct, distinct names. In the second, successful retrieval requires the original reference to resolve outside the catalog, no built instances and the correct old name after loading. A lost reference with a correct fallback leaves name persistence unconfirmed. Evaluate the branches independently.

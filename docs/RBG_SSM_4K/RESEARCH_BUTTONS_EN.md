# SSM 4K 0.4.0 — shared interface handlers

## Contents

- [Conclusion](#conclusion)
- [Bindings in the game](#bindings-in-the-game)
- [Measurements](#measurements)
- [Checks](#checks)

[Русский](RESEARCH_BUTTONS_RU.md) · [Release 0.4.0](README_EN.md#stations-040) · [Earlier optimization](TZ_OPTIMIZATION_EN.md#shared-functions)

## Conclusion

The [button effects file](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt) can drop 774 duplicate definitions while keeping all 2,592 SSM controls. Share handlers only between controls without click actions and only when `potential`, `allow` and `effect` match in full, including `custom_tooltip`. The 1,696 eligible controls would use 922 handlers. The other 896 controls have click actions and retain separate bindings.

For example, [equipment row one](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L9428) has a background, number, icon and slot that can share `rbg_ssm_v1_strip` with the [preview counts](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L15860). The two names have the same visibility and display the `rbg_ssm_row1_name_text` tooltip. They can share a second handler. Row two has its own conditions. Repeating this pattern across 77 equipment and 73 defense rows accounts for 750 of the 774 duplicates.

## Bindings in the game

In the [SSM interface](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui#L13132), `name` identifies the control and `effect` references a definition in `common/button_effects`. The [Stellaris Custom GUI Editor guide](https://github.com/PegSkyWalf/Stellaris-Custom-GUI-Editor/blob/main/docs/user_guide_EN.md) describes these two fields. Two installed examples illustrate the distinction.

- Stellaris 4.6.2 uses `grow_up_button_effect` at lines 719 and 1796 of `interface/fleet_view.gui`. Both buttons are named `grow_button_effect`.
- [Ultimate Automation](https://steamcommunity.com/sharedfiles/filedetails/?id=2250100617) for `v4.6.*` uses `lazy_automation_dynamic_background_timer` for three differently named controls in one container. See `interface/main_lazy_buttons.gui` lines 65, 73 and 83 and `common/button_effects/lazy_button_effects.txt` line 94. These controls display the background, icon and text of a timer.

## Measurements

Snapshot dated 27 December 2026. The analysis grouped complete 0.4.0 definition bodies in memory, excluding their outer names. Each group used its first name in generation order. Only `effect` references changed in the GUI copy. All control names, text, sprites, coordinates and line formatting were retained. There were 305 groups containing multiple controls.

| Contents | Before | After | Removed |
|---|---:|---:|---:|
| Empty effect | 1,084 | 463 | 621 |
| Tooltip only | 612 | 459 | 153 |
| Row actions | 604 | 604 | 0 |
| Other actions | 292 | 292 | 0 |
| Total | 2,592 | 1,818 | 774 |

| Main build scenario | File lines | File bytes | Bytes saved including GUI |
|---|---:|---:|---:|
| Original | 17,376 | 662,522 | 0 |
| Empty effects only | 13,650 | 591,537 | 71,356 |
| Empty effects and identical tooltips | 12,732 | 567,499 | 95,777 |

The last scenario reduces line count by 26.7% and file size by 14.3%. Of the total 95,777 bytes saved, 95,023 come from handlers and 754 from shorter GUI references. This is 0.37% of the main distribution. Both reserve-free variants save the same number of bytes. All 456 shared conditions remain in use. Scroll lists keep the same number of controls. Process memory and frame rate were not measured.

## Checks

The repository parser read the original and simulated versions of the main build and both reserve-free builds. For each named control the comparison checked its parent container, GUI properties and full handler contents resolved via `effect`. All 2,592 controls in each build resolved to equivalent script bodies. The 896 controls with click actions retained their original references. No dangling references or unused definitions were found. The `rbg_ssm_4k_columns` localization key remains in both languages independently of its handler name.

Implementation would require the [generator](../../Instruments/RBG_SSM/build.py#L151) to map control names to handler names. The [GUI checks](../../Instruments/RBG_SSM/check.py#L82) and the [station model](../../Instruments/RBG_SSM/check_stations.py#L106) currently assume matching names. Check `name` for uniqueness and resolve handlers through `effect`. Compare tooltip keys before translation. Keep naming deterministic across builds.

The study left the build unchanged. In-game checks remain for both languages, visibility after switching tabs and templates, the first and last rows while scrolling, list and preview tooltips, editing locks and quantity controls. Cover all three station types, including the empty module list on deep space citadels.

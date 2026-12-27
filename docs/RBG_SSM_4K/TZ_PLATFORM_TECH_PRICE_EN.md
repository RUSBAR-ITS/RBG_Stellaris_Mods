# RBG_SSM_4K 0.1.8 — defense platform pricing by technology

## Contents

- [Purpose](#purpose)
- [Unit price](#unit-price)
- [When to update the price](#when-to-update-the-price)
- [Starbase and template](#starbase-and-template)
- [Reference cases](#reference-cases)
- [Acceptance checks](#acceptance-checks)

**Approved** · [Русский](TZ_PLATFORM_TECH_PRICE_RU.md) · [Original prices and technologies](RESEARCH_PLATFORM_PRICES_EN.md) · [Previous version](TZ_DEFENSE_QUOTE_EN.md)

## Purpose

For SSM 4K on Stellaris `v4.6.*`, **price all defense platforms as standard platforms** in all ten templates. Calculate a single base price for a standard mechanical `military_station_small` platform from the owner's technologies. Apply it to every platform design in the empire, including designs with Soviet sections or galvanic equipment. Actual designer prices may differ. No platform needs to be built first.

The release baseline is 0.1.5. Copies 0.1.6 and 0.1.7 were for diagnostics. Exclude their events from 0.1.8. Ion cannons remain a separate defense type with no price estimate. Keep defense purchases disabled. Preserve equipment purchases, construction time, capacity and design contents.

## Unit price

1. At build time use `Instruments/RBG_SSM` and `Instruments/Stellaris_Parser` to obtain sections, slots, restrictions, components, technologies, construction costs and power from game definitions. Include `weapon_components.csv`, reactor boosters and mandatory equipment. The reference pool in the inspected 4.6.2 build contains 162 component variants and 112 relevant technologies. Use these figures for verification. The build must work from a clean working directory.
2. Use only standard mechanical platform sections and equipment to determine the rate. Check which sections and components the empire's technologies unlock in this model regardless of the selection of Soviet sections or special equipment. Include unconditional components. Check research with `has_technology`. A research option, extraction capability or resource stockpile alone does not qualify. For technology granted directly, use actual unlocks. Retain the previous seven levels for comparison only.
3. For each resource independently, find the maximum base cost of a valid build. Include the hull, two sections allowing repeats, components by slot count, reactor, sensors and computer. The power balance must be nonnegative. A single maximum cannot combine mutually exclusive sections or fill a slot twice. Different builds may yield the maxima for different resources.
4. The generator groups candidates by slot type in advance and prepares conditions for comparing cost and power. Discard a candidate only when an equally or more expensive eligible replacement uses no more power under all the same unlock conditions. Avoid enumerating all designs or technology subsets in game. Compare the reduced calculation against an independent slot-based reference.
5. Round the unit total after maximizing each resource, before discounts and quantity multiplication. Preserve exact multiples and zero. Apply the separate dark matter rule below.

| Resource | Base unit rate |
|---|---|
| Alloys | Round up to a multiple of 50 |
| Exotic gases, volatile motes, rare crystals | Round each up to a multiple of 5 |
| Minerals | 100 for a positive cost, otherwise 0 |
| Minor artifacts | Unrounded maximum from unlocked components |
| Nanites and Zro | Round each up to a whole unit |
| Living metal | Based on unlocked standard platform equipment. Two slots with `ARMOR_HARDENER_2` cost 2 |
| Dark matter | Add 4 for `tech_dark_matter_power_core` and 3 for `tech_dark_matter_deflector` independently |

The dynamic rule supersedes the previous full rate at the first unlock. If only some components are available, evaluate just those. Hide unverified prices when inputs are missing. A zero cost for a resource with no eligible components is a valid result.

## When to update the price

Use a single calculation for the player country. Recompute all ten amounts including zeros and write them to empire variables prefixed with `rbg_ssm_4k_`. Mark the result ready only when complete. Repeated calls must not accumulate charges. Store the base price independently of the starbase, template and draft.

| Occasion | Action |
|---|---|
| Single-player load | In `on_single_player_save_game_load` explicitly select the player country and recalculate, including on an existing save |
| First editor opening | If no price is ready, calculate immediately, including on pause and in a new campaign |
| Research | In `on_tech_increased` filter with `last_increased_tech`. Update the country's price for relevant technologies. Skip unrelated research |
| Recalculate button | Place to the right of Defense in the top row on both tabs. Force a research refresh and immediately update the open starbase estimate even when a price is already available |

When the price changes, update the open estimate and prevent stale amounts from appearing in saved templates. If refreshing requires a starbase, recompute its portion on the next access. Avoid running the full calculation from tooltips, quantity edits, template changes or viewing another base with the same owner. Keep the window open, maintain the current tab and template number and preserve unsaved edits. The button neither saves a template nor places an order.

## Starbase and template

- Calculate the remaining quantity separately by reference for each available design. Surplus units of one design cannot meet another target. Preserve existing station restrictions and availability checks. Charge only for applicable remaining platforms.
- Apply the shared rate to mixed templates and templates containing only nonstandard platforms. Special sections or equipment alone must never exclude a platform design or make the total incomplete.
- Base cost is the empire rate multiplied by the missing platform count. For adjusted cost apply the current platform modifiers of the selected starbase and owner once, then sum amounts. Keep discounts out of the base price variables. When a modifier cannot be verified, show the available base price and explicitly indicate that the adjusted price is unavailable.
- Label the estimate as technology-based in the editor and the saved template tooltip. Display base and adjusted platform costs by resource. Keep the equipment estimate separate. If any `ion_cannon` remains to be built, retain the platform amount and mark the overall total incomplete. Already fulfilled cannon targets do not prevent a full quote.
- Skipped targets must not hide other eligible costs. When nothing remains to build, show zero without leftover amounts. Leave stockpiles, queues, fleets, designs and the starbase unchanged.

## Reference cases

The external model uses the player's technology snapshot from `TEST.sav` dated 2210.06.17. Of 112 relevant technologies, 81 are researched, enabling 123 component variants. The snapshot supplies research for standard sections. The mod does not read save files. The example does not measure Soviet platform queue costs.

| Model state | Expected amount per platform before discounts |
|---|---|
| Starting pool I | 476 alloys before rounding, 500 after. No other costs |
| Player snapshot | 2,260 alloys → 2,300, gases 17.91 → 20, motes 7.04 → 10, crystals 9.69 → 10. Artifacts 520, Zro 2, living metal 2. Minerals, nanites and dark matter are 0 |
| Add only the dark matter reactor to the snapshot | 2,325 alloys → 2,350, dark matter 4. Deflectors alone give 3, both technologies give 7 |
| Remove technologies for the five conditional resources from the snapshot, restore only `tech_archaeoarmor` and `tech_nanite_autocannon` | Artifacts 120, nanites 7.04 → 8. Dark matter, Zro and living metal are 0 |
| Target 13, existing 10, rate 2,300 alloys and a single 10% discount | Build 3. Base amount 6,900, adjusted 6,210 alloys |
| Build 2 standard and 1 Soviet platform or 3 Soviet platforms at the same rate and discount | Both cases cost 6,900 alloys before the discount and 6,210 after it. The platform total is complete |

## Acceptance checks

- Before connection verify clean generation, script parsing, event scopes, names, Russian and English strings, all ten resources and all templates. Check reference cases, mixed research branches, missing and partial special technology unlocks, section availability and power and rounding boundaries. Compare the number of generated conditions with the number of branches actually evaluated.
- Check repeatability, owner changes, updates with the editor open and switching between a discounted base and an undiscounted one in both directions. For remaining platforms and cannons verify separate costs and the purchase lock. Confirm equipment-only templates still work.
- The user performs in-game tests on a single-player save copy. Check loading, opening on pause, the button with unsaved edits, relevant and unrelated research, event-granted technology, reloading, tooltips and `error.log`. Check latency and layout in Proper 4K UI. If a direct grant does not fire the action, verify manual updating separately and report the limitation.

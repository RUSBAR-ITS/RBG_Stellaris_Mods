# DPM_EXP 0.0.2 — Testing design labels

## Contents

- [Setup](#setup)
- [Label menu](#label-menu)
- [Reading the rows](#reading-the-rows)
- [In-game test](#in-game-test)
- [Documents](#documents)

## Setup

This experiment for single-player Stellaris 4.6.2 (`v4.6.*`) tests whether the game retains defense platform design references and what data each row receives. [Русская версия](README_RU.md)

1. Place **DPM_EXP - Defense Platform Design Labels** below **Expanded Starbase Slots 4K** and its dependencies in the playset. Load DPM_EXP last for this test.
2. Load a copy of `TEST.sav` and pause. Open a starbase you own and select **Defenses → Labels**. The button to the right of the heading works even with an empty queue.
3. Check the counts before assigning labels. All actions use the menu without console commands, typed IDs or debug mode.

## Label menu

The top count shows how many current defense platform designs the empire owns. Each label shows the number of matching designs and its reference status. “No reference” means the game returned no target. “Target missing from current designs” means a reference exists but none of the player's current designs matches it.

| Action | Result |
|---|---|
| Assign (12) and (8) | The game randomly selects two distinct designs. The mod validates the selection, then compares both saved references with those objects. Assigning again can change the pair. |
| Check labels | Refreshes the counts without rewriting references. Reopening the menu performs the same check. |
| Swap labels | Exchanges labels on a valid pair. After writing, the mod checks both targets against the original designs in reverse order. |
| Clear labels | Clears both 0.0.2 references. Repeating the action is safe. |
| Close | Returns to the starbase. Closing the menu retains references. |

All player starbases share the same labels. The 0.0.1 flags are ignored and left untouched. If verification fails **after writing**, record the counts before assigning again. One reference may already have changed. The mod does not automatically restore the pair.

## Reading the rows

In `A/C.D(12).?`, the prefix `A/` identifies the localization key. The three positions that follow always read `This.Root.From`. In this example `This` is a country, `Root` is a design labeled (12) and `From` has no context. The game determines the actual values.

| Prefix | Text under test |
|---|---|
| `A/` | Design class |
| `B/` | Combined title and name |
| `N/` | New order name |
| `U/` | Object being upgraded |
| `F/` | Alternative upgrade label |
| `T/` | Separate upgrade heading |

| One position | What the test found |
|---|---|
| `D(12)`, `D(8)` | A direct design reference matched one label. |
| `S(12)`, `S(8)` | A specific platform's current design matched. The target design of an upgrade order may differ. |
| `D–`, `S–` | An eligible design is accessible with no matches. |
| `D?`, `S?` | A design or ship is present but no eligible platform design is available. |
| `D!`, `S!` | Both references match the same design. The number is suppressed. |
| `C`, `B`, `F`, `X` | Country, starbase, fleet or another object, respectively. |
| `?` | The dynamic check received no accessible object. |
| Empty position or literal expression | Evaluation of this position is unconfirmed. The dots separate it from adjacent positions. |

If different positions yield different numbers, record the entire row. A missing prefix leaves use of the tested key in that field unconfirmed. The strings are global, so prefixes may appear in other windows.

## In-game test

1. Expect **12 / 0 / 0** on a fresh copy of `TEST.sav` dated 2203.04.03. Assign the pair once. Expect **12 / 1 / 1**, two different designs and a verified write. Reopen the menu at another starbase and check the counts again.
2. Compare **Defense Designs**, the queue in **Proteema's Black Hole** and upgrades at **Deneb**. The player manually placed orders for 80 platforms covering all 12 designs in the first queue. No new orders are required. Scroll to multiple names and repeated entries. Deneb may have only a subset of designs.
3. Capture the same rows before and after **Swap labels**, then after reopening the window. Record the upper title, lower name and tooltip separately. A successful test swaps numbers on two different designs and shows consistent labels on repeated orders. Order count, contents and sequence should stay unchanged.
4. Save and reload a test copy. Click **Check labels** before assigning again. If you identified a labeled design, resave it under the same name on a separate copy and repeat the check. Leave this test open if you could not identify the name.
5. Clear the labels. Expect two zero counts and an unchanged design total. Check the names, queue and removal of numbers from the same pair. Prefixes and object types remain until you disable the mod and restart the game. Review `logs/error.log` for DPM_EXP errors.

Evaluate storage, reloading, editing, the list, construction and upgrades separately. If menu counts show no matches, you can still check prefixes and object types. Queue number display remains unconfirmed in that case.

## Documents

[Specification 0.0.2](TZ_0_0_2_EN.md) · [Changelog](CHANGELOG_EN.md) · [Affected vanilla objects](VANILLA_CHANGES_EN.md)

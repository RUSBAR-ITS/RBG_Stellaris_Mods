# Expanded Starbase Slots 0.0.7 — sixth Citadel building slot

## Contents

- [Experiment](#experiment)
- [File checks](#file-checks)
- [In-game checks](#in-game-checks)
- [Deneb result](#deneb-result)

## Experiment

Approved on 9 December 2026.

Test whether the tier's slot list lets the RBG_ESS bonus unlock a fifth and sixth building slot. The test object is the final tier of a regular starbase, `starbase_level_citadel`. The sole gameplay change from 0.0.6 is to extend its `building_slots` from `{ 1 2 3 4 }` to `{ 1 2 3 4 5 6 }`. The `starbase_citadel` hull supplies 4 building slots. Use the 0.0.6 menu to grant the bonus.

## File checks

Compare the tier definition with the installed Stellaris 4.6.1 data. The difference must consist of exactly two additional building slot keys. Verify the hull's original capacity, the menu's base capacity calculation, the mod version and the descriptor's connection path.

## In-game checks

1. Restart the game and open a player-owned regular Citadel with zero bonus. Check for `base=4` and `bonus=0` in the `RBG_ESS capacity` log line. Record the number of visible slots and the state of positions five and six. Have at least one eligible building available to order.
2. Click Add 1 slot, close the menu and reopen the station window. Check whether the fifth position is available. Repeat for the sixth position, the first in the second row.
3. At `bonus=2`, click the sixth position itself and order an eligible building. A new order in the construction queue confirms that this position accepts construction. If the slot is absent, stays locked or opens but rejects the order, record the step where that happens.
4. If the order succeeds, compare a lower-tier Starport in the same run and check whether it gains slots beyond its previous display limit. To cross the vanilla maximum of four positions with a base of 1, raise its bonus to `+4` for the fifth slot or `+5` for the sixth. This tests whether the final tier affects the lower tier. A possible hull change is a separate experiment to consider after reviewing the result.

## Deneb result

9 December 2026. On the regular Citadel at Deneb, the log showed `base=4`, `used=1` and the bonus increasing from 0 to 5. At `bonus=2` the modifier was already present (`attached=1`). Reopening the menu three game days later showed `bonus=5` and `attached=1`. The screenshot shows one installed building and three empty building slots. Positions five and six did not appear, so the sixth position could not accept a construction order with this tier definition.

# RBG_SSM_4K 0.0.16 — template capacity and scrolling

## Contents

- [Templates](#templates)
- [Scrolling](#scrolling)
- [Checks](#checks)

**Specification · Approved** · [Русский](TZ_CAPACITY_RU.md) · [Previous version](TZ_GROUP_ROWS_EN.md)

## Templates

Raise the capacity of each of the ten equipment templates from 100 to 300 positions. Count modules and buildings together. Repeated modules share one row with a quantity counter. Unique buildings can still be selected once. Apply the limit to the editor in both languages, the add actions and order validation.

Use a `while` loop with an explicit `count` based on each design’s calculated shortfall. Skip groups with nothing to install. Preserve target quantities, group order, cost and time formulas, eligibility checks and the selected starbase’s free slot checks. Saving a template remains independent of the selected base’s capacity. Keep the data format and ESS 4K limits unchanged.

## Scrolling

Raise `scroll_wheel_factor` from 2 to 8 for modules, buildings, composition and the estimate. Retain independent scrollbars, auto-hide and the 0.0.15 split of graphical elements. Leave global wheel speed and the ESS interface unchanged.

The catalogs reserve 22 and 55 rows. Composition and the estimate each reserve 77. Larger quantities add no rows. No verified mechanism was found to recalculate scroll ranges from the visible subset of manually positioned conditional buttons. This version allows empty space below the last row. In-game testing will establish the actual distance per wheel tick.

## Checks

- Simulate 300 identical modules, a mixed 300-position template, rejection of position 301, decrement and re-add. Check saving and loading, the estimate, sufficient and insufficient capacity, the last slot and zero shortfall.
- Verify both localisations, the four wheel factors, row counts and graphical group sizes. Rebuild 4K, check reproducibility and run the standard SSM regression check. Update the 4K launcher entry without changing playsets.
- In game, the player checks three-digit counters, an order for over 100 identical modules on a suitable base, wheel response over each list and access to the last row. Check short and empty lists after switching templates.

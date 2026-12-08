# CCV layout check

## Contents

- [Running the check](#running-the-check)

## Running the check

Run `python -B Instruments/CCV/check_layout.py` from the repository root with Python 3.10 or later. It reads the CCV layout, descriptor and the installed UI Overhaul Dynamic in the Steam library on drive E. It uses the Python standard library.

The check compares 63 GUI definitions against the parent mod and verifies the positions of all 250 header markers. It checks equal viewport heights, the three gaps and right column bounds at 20 scaled resolutions including layout breakpoints. It also models the four insets, visible frame and button bounds, wide cards, row gaps and the final row at full scroll. Building grid checks cover pitch, the native button footprint, six slots, title bounds and the geometry for scrolling in compact cards and subsequent rows. [Colony playtest](../../docs/CCV/README_EN.md#colony-playtest)

The check requires both wide cards to directly own a `zones_grid_box` with explicit pitches. It requires four integer height declarations and checks each height against the building button and current row gap, checks hit areas and scroll viewports, places all five specializations from the standard PIF MZBS preset and checks the last frame against the footer. Rendering and clicks on specific slots require an in-game check.

The check reads all 500 combinations from `PIF_MZBS/_presets`. For each combination it checks scroll content heights, grid pitch and width, specialization frames and final cell bounds. [Preset tables](../../docs/CCV/README_EN.md#matching-mzbs-presets)

For each wide card the check verifies one column, the slot count, the pitch, the selection buttons and the sixth building in a row. The lower bound accounts for both the government zone and the specialization stack. It models vertical scrolling in the main area and scrolling within wide lower cards.

The window-width check covers the base and expanded geometry across 20 resolution cases. It checks the panorama and frame, stats background, sidebar position and the sizes and spacing of inactive and active tabs, including the ark replacement for the armies tab. It verifies a fixed top, 40 additional pixels at the bottom and 20 additional pixels per district viewport in every variant.

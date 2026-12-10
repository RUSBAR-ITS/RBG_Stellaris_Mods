# PDE — circular pagination

## Contents

- [Starting point](#starting-point)
- [Menu behaviour](#menu-behaviour)
- [Build and verification](#build-and-verification)

## Starting point

Approved on 2026-12-10 and released in PDE 2.2.1 for Stellaris 4.6.2, based on the user-tested 2.2.0 candidate.

The generator appends the navigation controls after the entries on each screen. In 2.2.0 both templates put Previous above Next. The first page hides Previous and the last hides Next. The existing page count, `cdpd_pages`, uses the entries available for the selected celestial body, with ten entries per page. [Screen generation](../../Instruments/PDE_Build_Support/menu.py) · [Page count](../../Instruments/PDE_Build_Support/rules/menu_effects.txt)

## Menu behaviour

Show available controls after the entries, from top to bottom in the order **Next → Previous → Back → Exit**. The existing Close button (`$CLOSE$`) serves as Exit. Back opens the first page of the parent section and appears only on nested screens. Close ends the session from any menu.

| Pages in the current section | Next | Previous |
| --- | --- | --- |
| 0 or 1 | Hidden | Hidden |
| 2 or more | Advance one page, wrapping from the last to the first | Go back one page, wrapping from the first to the last |

Paging keeps the current section and selected celestial body. The rule covers section listings and the add and remove menus. When a deposit action shortens a list, apply the usual bounds calculation. If the current page disappears, show the last remaining page. If a nested section becomes empty, return to an available parent section.

## Build and verification

Edit the persistent navigation templates and build the candidate with the standard generator in `Instruments/PDE_Build_Support/`. [Nested menu](../../PDE/common/inline_scripts/cdpd/menu/cdpd_navigation.txt) · [Root menu](../../PDE/common/inline_scripts/cdpd/menu/cdpd_root_navigation.txt)

- Compare the generated mod with 2.2.0. Check option order in the expanded root and nested navigation blocks and both boundaries with 0, 1, 10, 11, 20 and 21 visible entries. With three pages, also check both directions from the middle page. Verify that the catalog and reviewed deposit decisions match 2.2.0.
- In game, check wrapping in both directions, paging from a middle page and removing the only entry on the last page. Check Back in a nested section, Close in the root menu and the new error log.

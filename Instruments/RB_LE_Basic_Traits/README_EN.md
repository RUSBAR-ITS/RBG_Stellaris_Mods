# Leader Editor — trait grant and removal menu builder

## Contents

- [Build](#build)
- [Verification](#verification)

## Build

From the repository root, run `python -B Instruments/RB_LE_Basic_Traits/build.py`. The builder uses Python, Pillow with DDS support and the repository script parser. Set `--game` to the Stellaris installation directory. The default is `E:/SteamLibrary/steamapps/common/Stellaris`.

Grant conditions and folder labels come from the bilingual specification. The builder compares IDs, preceding ranks and direct opposites with the installed game. Each vanilla `icon` definition supplies layer order, colors, frames and visibility conditions. Identical stacks share a texture. The builder writes to `RB_LE/mod`. [Per-trait requirements](../../docs/RB_LE/BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md)

## Verification

`negative.py` reads family order from the five specification tables and reconciles it with vanilla IDs and rank chains. Verification covers classes and ranks per family, direct opposites and special recipients. [Negative trait catalog](../../docs/RB_LE/NEGATIVE_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

`destiny.py` reads the four branches and their display order from the specification, compares them with the vanilla `destiny` type and evaluates the conditions on the selected leader and their empire. `verify.py` checks branch visibility, regular and unique recipients, ranks and pagination. [Destiny trait requirements](../../docs/RB_LE/DESTINY_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

`basic_order.py` sets family order within the basic trait folders. Ranks follow `replace_traits`. The builder uses the same visible-group pagination for basic and veteran traits.

`veterans.py` defines the order of veteran classes, themes and mutually exclusive options. The builder follows vanilla `replace_traits` links and checks that each ID has exactly one catalog entry. Page breaks keep a group together based on the choices available to the selected leader. [Veteran trait requirements](../../docs/RB_LE/DOSSIER_MENU_REQUIREMENTS_EN.md#veteran-traits)

The removal menu uses all vanilla leader trait definitions. The verifier checks all five types, each selected leader’s held traits, the exact mutation ID and the return from an empty page. Removal tooltips share the rank-specific card and identify one-time changes that persist. [Removal specification](../../docs/RB_LE/DOSSIER_MENU_REQUIREMENTS_EN.md#trait-removal)

The page prepares the visible choices when it opens and rechecks eligibility on selection. The tooltip builder preserves the order of vanilla modifier blocks and evaluates variables for traits on the current page. Verification checks Russian and English localization references and the values for Unyielding I, Warlike II and Void Hunter I.

`python -B Instruments/RB_LE_Basic_Traits/build.py --check` compares the deployed game files with a fresh build. `python -B Instruments/RB_LE_Basic_Traits/verify.py` uses the repository parser dependencies to expand the event templates and check button bindings, grant-time guards, page boundaries, localization references and sprites. Both commands accept `--game`.

In game, compare both Planar Theorist rank icons with the native cards of an ordinary scientist and a scientist ruler. Check rank replacement, direct opposite blocking, return from an empty folder and wrapping between pages. For Elite Alumnus, compare availability with an operational and a disabled Elite Academy.

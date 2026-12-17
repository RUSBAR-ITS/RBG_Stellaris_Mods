# Leader Editor — trait grant and removal menu builder

## Contents

- [Build](#build)
- [Verification](#verification)

## Build

The full build supplies definition and localisation JSON and a separate candidate directory. JSON rules define placement, eligibility and order. Vanilla definitions supply classes, rank chains, opposites and icon layers. Identical stacks share a texture. [Running the build](../RB_LE_Build_Support/README_EN.md)

The [4K build](../RB_LE_Build_Support/README_EN.md#trait-icons-for-4k) passes `--trait-icon-size 43`. The compositor combines the original layers on the shared 40 × 40 canvas and resizes once to 43 × 43. When calling `build.py` and `verify.py` directly, pass the same size and a separate `--mod` directory to both. Without a size argument both commands expect 24 × 24.

## Verification

`negative.py` reads family order from `rules/negative.json` and reconciles it with vanilla IDs and rank chains. Verification covers classes and ranks per family, direct opposites and special recipients. [Negative trait catalog](../../docs/RB_LE/NEGATIVE_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

`destiny.py` reads the four branches and their display order from `rules/destiny.json`, compares them with the vanilla `destiny` type and evaluates the conditions on the selected leader and their empire. `verify.py` checks branch visibility, regular and unique recipients, ranks and pagination. [Destiny trait requirements](../../docs/RB_LE/DESTINY_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

`rules/basic.json` sets family order within the basic trait folders. Ranks follow `replace_traits`. The builder uses the same visible-group pagination for basic and veteran traits.

`rules/veterans.json` defines the order of veteran classes, themes and mutually exclusive options. The builder follows vanilla `replace_traits` links and checks that each ID has exactly one catalog entry. Page breaks keep a group together based on the choices available to the selected leader. [Veteran trait requirements](../../docs/RB_LE/DOSSIER_MENU_REQUIREMENTS_EN.md#veteran-traits)

The removal menu uses all vanilla leader trait definitions. The verifier checks all five types, each selected leader’s held traits, the exact mutation ID and the return from an empty page. Removal tooltips share the rank-specific card and identify one-time changes that persist. [Removal specification](../../docs/RB_LE/DOSSIER_MENU_REQUIREMENTS_EN.md#trait-removal)

The page prepares the visible choices when it opens and rechecks eligibility on selection. The tooltip builder preserves the order of vanilla modifier blocks and evaluates variables for traits on the current page. Verification checks Russian and English localization references and the values for Unyielding I, Warlike II and Void Hunter I.

The full build runs `verify.py` on the candidate. It expands templates and checks button bindings, grant-time guards, page boundaries, localisation and sprites.

In game, compare both Planar Theorist rank icons with the native cards of an ordinary scientist and a scientist ruler. Check rank replacement, direct opposite blocking, return from an empty folder and wrapping between pages. For Elite Alumnus, compare availability with an operational and a disabled Elite Academy.

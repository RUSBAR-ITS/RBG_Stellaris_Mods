# Building Leader Editor

## Contents

- [Running the build](#running-the-build)
- [Trait icons for 4K](#trait-icons-for-4k)
- [Inputs and rules](#inputs-and-rules)
- [Reviewing an update](#reviewing-an-update)
- [Checks](#checks)

## Running the build

Run from the repository root with the shared parser dependencies and a DDS-capable Pillow installation. Choose a fresh directory for each run. Omitting `--work` generates a timestamped name. Use `--game` to select a game installation. [Parser environment](../Stellaris_Parser/README_EN.md)

```powershell
python -B Instruments/RB_LE_Build_Support/build.py --work TMP/RB_LE/patch
python -B Instruments/RB_LE_Build_Support/build.py --from-json TMP/RB_LE/patch/inputs --work TMP/RB_LE/replay
```

The first command parses the installed game, expands definitions and builds the mod in `candidate/`. The second consumes the saved definitions and localisation. Replay requires the same game and DLC graphics, rules and authored files. Compare the `files` dictionaries in both copies of `package.json` to verify byte equality.

## Trait icons for 4K

The default build creates and verifies 24 × 24 icons. Pass `--trait-icon-size 43` to generate 43 × 43 icons from the same layers. The catalogue builder and checker receive the same size. This mode uses a working directory under `TMP/RB_LE_4K/`. Omit `--from-json` to prepare fresh inputs.

```powershell
python -B Instruments/RB_LE_Build_Support/build.py --trait-icon-size 43 --from-json TMP/RB_LE/patch/inputs --work TMP/RB_LE_4K/traits
```

After verification, the [artwork builder](../Proper_4K_Artwork/README_EN.md) takes only `gfx/interface/icons/rb_le_traits/` from this candidate. The 4K edition retains the original release's gameplay files, sprite registry and localisation. [Specification](../../docs/RB_LE_4K/TZ_EN.md)

## Inputs and rules

`profile.json` defines the search areas. The ordered parser trees under `inputs/definitions/` retain operators and source locations. `grant_sites.json.gz` records grant sites, conditions and the libraries of referenced scripts. Russian localisation follows repository precedence. [Tree format](../Stellaris_Parser/README_EN.md#ordered-json)

| Files in `rules/` | Purpose |
| --- | --- |
| `basic.json`, `negative.json`, `veterans.json`, `destiny.json` | Family placement, choice order and recipient policies. |
| `tooltips.json` | Headings, localisation aliases and authored card notes. |
| `jobs.json` | Background catalogue and availability routes. The build discovers job providers in the current game. |
| `portraits.json` | Appearance exceptions and known missing resources. |
| `package.json` | Authored source files in `RB_LE/mod/` and the candidate version. These include the interface, artwork, events and templates. |
| `review.json`, `baseline.json`, `release_comparison.json` | Known fields, decisions, the accepted snapshot pointer and explanations bound to exact pairs of release file hashes. |

## Reviewing an update

The run's `review.json` contains automatic changes, open questions, historical coverage, portrait counts by species group and check results. Questions include the affected IDs, changes and sources. Exit code 2 and status `incomplete` require review. Discuss up to five questions at a time. A decision is bound to its evidence fingerprint and reopens when that evidence changes. [Approved requirements](TZ_EN.md)

The run's `package.json` lists output files, their components, SHA-256 hashes and differences from 1.0.0. The historical snapshot in `tests/fixtures/` covers IDs and relationships for traits, occupations, job providers, portrait sets and layers. See `coverage_gaps` for historical conditions and texture contents that were unavailable. The new snapshot is saved in `snapshot.json.gz`. After separate author approval, the following command verifies the candidate hashes and selects the snapshot for the next comparison.

```powershell
python -B Instruments/RB_LE_Build_Support/accept_snapshot.py TMP/RB_LE/patch
```

## Checks

The full build verifies catalogues, navigation, game references and package assets. Run the versioned examples for new objects and reopened decisions separately.

```powershell
python -B Instruments/RB_LE_Build_Support/tests/test_review.py
python -B Instruments/RB_LE_Build_Support/check_memory.py --mod TMP/RB_LE/patch/candidate
```

The [memory check](check_memory.py) compares `optimize_memory` coverage with repeated parameterless effects and triggers. It checks directive placement and follows calls selected by `SCAN`, `MATCH` and `ACTION`. For 4K, pass the assembled mod directory. [Specification and measurement procedure](../../docs/RB_LE/TZ_MEMORY_EN.md)

The entry points are decisions, events and scripted localisation. After expanding `inline_script`, the tool counts editor `Assignment` nodes with all calls expanded and with each marked definition stored once. Nested calls count within their parent. Vanilla functions remain opaque. This estimates script volume. Process memory and graphics costs require separate in-game measurements.

In game, verify humanoid and non-humanoid appearance changes and persistence, both elf outfits, the volcanic colony occupation route, and trait addition and removal with tooltips.

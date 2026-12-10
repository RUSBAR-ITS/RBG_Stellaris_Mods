# Building Planetary Deposits Editor

## Contents

- [Build](#build)
- [Inputs](#inputs)
- [Report and replay](#report-and-replay)
- [Author decisions](#author-decisions)
- [Verification](#verification)

## Build

From the repository root, run the command in a Python 3.12+ environment with the shared parser dependencies available. Supply the game installation and a new or empty run directory under `TMP/PDE`. The tool reads the game and prepares its JSON inputs. [Stellaris_Parser environment](../Stellaris_Parser/README_EN.md)

```powershell
python -B Instruments/PDE_Build_Support/build.py --game "E:/SteamLibrary/steamapps/common/Stellaris" --run TMP/PDE/my-build
```

The distributable appears in `TMP/PDE/my-build/PDE/`. The tested 2.2.1 release lives in the repository's top-level `PDE/` directory. The builder increments the patch component from `PDE/descriptor.mod`. Connect the run's `PDE/` directory to test the next candidate.

## Inputs

- `profile.json` specifies definition groups, reference search roots, condition sources and languages. Discovery includes new files in each group. The tool requests two views of deposit definitions from the shared parser. One retains named variables and triggers for tooltip wording. The other expands the libraries for patch comparisons. Source trees preserve operations, order, scopes and line numbers. [Parser format and commands](../Stellaris_Parser/README_EN.md)
- The Russian dictionary combines vanilla and project translations according to section 25 of `AGENTS.md`. The `replace` folder takes precedence. English and Russian labels use game keys and variable substitutions. [Project rules](../../AGENTS.md)
- `rules/` contains the approved PDE 2.1.2 classification, screen order, placement conditions, special actions and warnings. For new external conditions, `external_checks.json` specifies the consuming object, the location of its check and its other requirements. Changing a requirement can remove the obsolete tooltip text and produce an editorial decision in the report. Presentation, sprites, the opening decision and shared interface elements come from the `PDE/` project. [Classification](../../docs/PDE/DEPOSIT_CLASSIFICATION_EN.md) · [Menu](../../docs/PDE/MENU_STRUCTURE_EN.md) · [Warnings](../../docs/PDE/QUEST_TOOLTIP_WARNINGS_EN.md)
- The accepted `tests/fixtures/pde_2.1.2_game_4.6.0.json.gz` contains field and condition fingerprints and the reference index for Stellaris 4.6.0. The old snapshot recorded some optional scopes as `?`. The tool aligns them when there is a unique match. New snapshots preserve complete scopes, conditions and technology requirements.

## Report and replay

`report.json` records the game version, new and removed IDs, changed fields, references, conditions, unavailable sources and editorial decisions. A new ID awaiting classification and placement rules appears in `decisions` with its file and line. The report also checks localization references and shows uses of the fumarole, stifling atmosphere and cryo pods.

`parser/` retains the input JSON. `evidence.json.gz` contains operations, conditions and parameter bindings with their call sites. `snapshot.json.gz` supplies the baseline for the next patch. Replay uses the prepared JSON, persistent rules and project presentation assets.

```powershell
python -B Instruments/PDE_Build_Support/build.py --from-json TMP/PDE/my-build/parser --run TMP/PDE/my-replay
```

To compare a newer game installation to a particular run, add `--baseline TMP/PDE/my-build/snapshot.json.gz` to the new build command.

## Author decisions

Open `decision_review_EN.md` in the run directory. Its contents list the affected deposits and decisions. Each question gives the former and current expressions or uses, their source locations and the current PDE choice. Multiple grant sources can support different sections. Matching direct effects provide examples of existing editorial choices. The full call chains, conditions and review targets are in `decision_review.json`.

The initial reference is the reviewed 4.6.0 build. The fixture `tests/fixtures/pde_review_game_4.6.0.json.gz` combines the old index with definitions, references and surviving adjacent guards from the PDE archive for that version. Full call conditions and some indirect uses are available from 4.6.2 onward. If an unfamiliar expression affects an included deposit's description, the builder saves the report and snapshot. It publishes the candidate once the expression can be described completely.

Copy a value from `targets`. A resolution applies to the selected target and the evidence in that run. Repeat `--target` to resolve multiple targets. To revise a choice, edit the relevant persistent rule, rebuild and use `--status revised` with a reason. The tool saves the author's decision in `review_state.json` and its snapshot under `review_snapshots/` alongside the tool.

```powershell
python -B Instruments/PDE_Build_Support/review.py resolve --run TMP/PDE/my-build --target d_volcanic_fumarole/add_tip --status confirmed --note "Keep existing wording"
python -B Instruments/PDE_Build_Support/review.py accept --run TMP/PDE/my-build
```

The second command explicitly adopts the game snapshot as the general reference for future builds. Pending questions retain their earlier comparison point. Confirmed tooltips retain the snapshot used to review them and reopen when their evidence changes. Ordinary builds read this state. A run with `--baseline` is a one-off comparison. [Specification](TZ_DECISION_REVIEW_EN.md)

## Verification

The first command uses the regular build entry point and denies access to the rest of `TMP` throughout the run. The second checks control order, page boundaries, the 4.6.2 sample, runtime file equality with the published release and the descriptor version produced by replay, discovery of a new game ID and a change in a building requirement. The third checks competing anomaly and origin evidence, nested triggers and parameters, grouping of unfamiliar expressions, formatting-only replay and independent tooltip resolutions.

```powershell
python -B Instruments/PDE_Build_Support/tests/clean_build.py --game "E:/SteamLibrary/steamapps/common/Stellaris" --run TMP/PDE/clean-check
python -B Instruments/PDE_Build_Support/tests/verify_462.py --run TMP/PDE/clean-check --work TMP/PDE/verify-check
python -B Instruments/PDE_Build_Support/tests/review_cases.py --run TMP/PDE/clean-check --work TMP/PDE/review-check
```

In game, check both tooltips and add or remove one instance on the selected body. On a volcanic colony, check the fumarole building and specialization requirements, then repeat with the required technology. For stifling atmosphere, check volatile mote extraction on an ordinary colony. For cryo pods, test civic removal while a second owned colony still has an instance. [Approved specification](TZ_EN.md)


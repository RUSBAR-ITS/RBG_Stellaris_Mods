# FEL — Fallen Empires Legacy specification

## Contents

- [Design](#design)
- [Perk requirements](#perk-requirements)
- [Technology list](#technology-list)
- [Research progression](#research-progression)
- [Technology weights](#technology-weights)
- [Interface and localization](#interface-and-localization)
- [Distribution](#distribution)
- [File checks](#file-checks)
- [In-game acceptance](#in-game-acceptance)

## Design

**Approved on 22 December 2026 for version 0.0.1.** [Русская версия](TZ_RU.md) · [Changelog](CHANGELOG_EN.md) · [Vanilla files](VANILLA_CHANGES_EN.md)

**Fallen Empires Legacy (FEL)** is a standalone mod for vanilla Stellaris 4.6.2, `supported_version="v4.6.*"`. An empire that has mastered four Fallen Empire building technologies can spend one regular ascension perk slot on **Heirs of the Ancients** (`fel_ap_heirs_of_the_ancients`) to continue researching both stages without Cosmogenesis.

> Once, their achievements seemed miraculous and their knowledge beyond our reach. Today we understand the principles behind their power. It is time to surpass our predecessors.

The perk opens a research path. It grants no technologies, buildings, research points or extra perk slots. It neither starts nor advances a crisis and does not unlock Fallen Empire ships, the Synaptic Lathe or experiments with reality. A second perk, Those Who Surpassed the Ancients, is outside the scope of this version.

## Perk requirements

The player can select Heirs of the Ancients once in the standard ascension perk window when all three conditions hold.

1. The empire has Enigmatic Engineering (`ap_enigmatic_engineering`). Its First Contact cloaking variant counts under the same base key.
2. The empire has already selected at least three ascension perks, **including** Enigmatic Engineering (`num_ascension_perks > 2`). The new perk can occupy the fourth slot.
3. The empire owns at least four distinct stage I technologies from the table. Check `has_technology` against 16 keys in country scope. Count all research areas together.

The source and date of acquisition do not matter. Count technologies fully granted by events and those researched before enabling FEL. Exclude research options, partial research, stage II technologies, buildings constructed or captured, permissions for individual buildings and upgrade counts. Keep no separate counter in the save.

Preserve all vanilla requirements for obtaining Enigmatic Engineering, including Apocalypse. FEL imposes no further requirements on ethics, origin, ascension path or ownership of The Machine Age. Cosmogenesis (`ap_cosmogenesis`) and Heirs of the Ancients can be taken in either order subject to their own requirements. The player and the AI follow the same eligibility rules. The AI is never forced to take the perk.

## Technology list

Exactly 16 pairs cover 32 existing technologies. The stem `forge` corresponds to `tech_fe_forge_1` and `tech_fe_forge_2`. The same naming rule applies to every pair. Stages I and II describe the two steps of a building research chain. The last column gives the vanilla Cosmogenesis level for the full stage I weight. The FEL path does not require that level.

| Area | Key stem | Stage I | Stage II | Crisis level |
|---|---|---|---|---:|
| Physics | `silo` | Shrinkspace Depot | Extra-Dimensional Depot | 1 |
| Physics | `singularity` | Class-3 Singularity | Class-4 Singularity | 2 |
| Physics | `lab` | Quantum Innovation Nexus | Transcendental Innovation Department | 5 |
| Society | `dome` | Sky Dome | Empyrean Dome | 1 |
| Society | `security` | Justice Complex | Ziggurat of Justice | 1 |
| Society | `nourishment` | Nourishment Complex | Nourishment Center | 2 |
| Society | `administration` | Fractal Administration Processes | Quantic Administration Processes | 3 |
| Society | `fortress` | Aspis Bastion | Aegis Complex | 3 |
| Society | `market` | Galactic Commerce Hub | Interstellar Commerce Nexus | 3 |
| Society | `clinic` | Molecular-Revitalization Institute | Bioregeneration Institute | 4 |
| Society | `entertainment` | Virtual Bliss Plaza | Omni-Bliss Nexus | 4 |
| Engineering | `mine` | Quantum Drilling Plant | Quantum Drilling Hub | 2 |
| Engineering | `assembly` | Robot Manufacturing Nexus | Robot Quantum Production Hub | 4 |
| Engineering | `fabricator` | Dimensional Replicator | Dimensional Fabricator | 4 |
| Engineering | `affluence` | Affluence Emporium | Affluence Center | 5 |
| Engineering | `forge` | Hyper-Forge | Auto-Forge | 5 |

## Research progression

- Before the perk is taken, vanilla rules apply. With Enigmatic Engineering alone, the remaining stage I technologies have zero draw weight once four are known. Stage II has zero draw weight without Cosmogenesis.
- Once the empire takes FEL, all remaining eligible stage I technologies can appear in subsequent ordinary research draws. The number already known no longer caps their availability.
- Each stage II technology can appear once the empire owns stage I **of the same pair**. For example, if Hyper-Forge is among the first four, Auto-Forge can appear immediately in a subsequent draw. Class-4 Singularity still requires Class-3 Singularity. The empire need not finish all 16 first stages.
- Preserve existing options, active research and accumulated progress. Do not add permanent research options, assign projects or use events to grant technologies. Keep the regular research point cost.
- Keep all other requirements of each technology, including prerequisites, empire type, robot policy and resource use. Do not extend a condition from one stage to the other. Vanilla planet and empire rules govern building availability, upgrades and costs.
- Preserve the normal consequences of researching ancient technologies, including Fallen Empire reactions on research completion (`crisis.7275`, `crisis.7280`). Selecting FEL itself does not trigger those events.

## Technology weights

Only change access factors inside `weight_modifier`. The factor **×0.50** for either stage gives the card half its base weight before other modifiers. The probability depends on competing options. There is no guarantee of drawing the card within a particular number of draws.

| Empire state | Stage I | Stage II with stage I known |
|---|---:|---:|
| Any state without Heirs of the Ancients | Vanilla calculation | Vanilla calculation |
| Enigmatic Engineering without FEL or Cosmogenesis, 0–3 stage I technologies known | ×0.025 × 1.5 = ×0.0375 | 0 |
| Same conditions, 4 or more stage I technologies known | 0 | 0 |
| FEL without Cosmogenesis | ×0.50 | ×0.50 |
| Both perks, below the crisis level for the pair | ×0.50 | ×1.00 |
| Both perks, at or above the crisis level for the pair | ×1.50 | ×1.00 |

In this table, FEL means the empire has taken Heirs of the Ancients and the required Enigmatic Engineering perk. When both paths exist, apply the higher access factor once per technology. On the FEL path, bypass the zero factors for the four-technology cap and the Cosmogenesis requirement, as well as the ×0.025 and ×1.5 factors from the Enigmatic Engineering path. Simply multiplying zero by ×0.50 would leave the technology unavailable.

All independent zero-weight restrictions remain binding. Apply other modifiers, including planet and federation modifiers, exactly once wherever vanilla uses them. Preserve each technology’s area, category, tier, cost, base weight, rarity, dangerous status and effects.

## Interface and localization

The standard grid must show a dedicated icon, the perk name, the flavor text from the Design section, requirements and effects. The proposed icon shows an ancient structure silhouetted against a rising light. It must be distinct from the Cosmogenesis icon and readable in the unmodified window.

The tooltip must identify unmet requirements separately and explain the removal of the cap of four and the need for the matching first stage. State the standalone FEL weight multiplier and explain that selecting this perk does not start a crisis. Do not display a simulated progress counter.

Provide Russian and English localization. In game strings, use `$ap_enigmatic_engineering$`, `$ap_cosmogenesis$` and the existing technology keys when mentioning those terms. Check Russian wording against `Localisation_Base/` and the project glossary. Thresholds must match the script conditions.

## Distribution

- `FEL/mod/` contains `descriptor.mod`, the perk definition, technology changes, the icon and its registration, and both localizations. All new identifiers start with `fel_`. Preserve existing technology keys. Use the `X.Y.Z` version format.
- For 4.6.2, override `common/technology/00_fallen_empire_tech.txt` at the same relative path in the mod. Preserve the three original dark matter technologies unchanged. Do not use `replace_path` on the directory. Another mod replacing the same file will require separate compatibility review.
- If the package is generated from game data, keep the generator, profile and rules in `Instruments/FEL/`, process sources through `Instruments/Stellaris_Parser/` and read its JSON output. Put working files in `TMP/FEL/`. Documentation stays in `docs/FEL/`.
- Leave game files, Workshop content, other mods, saves and playsets untouched. No separate 4K package, console commands or window changes are required.

## File checks

1. Compare the list to vanilla 4.6.2. Verify 16 unique stage I keys in the eligibility check, 16 matching II → I links and no unrelated technologies. Verify one effective definition per key.
2. Compare definitions with vanilla outside the agreed weight changes. Check the three dark matter technologies and building conditions separately. Verify that FEL does not grant technologies or call crisis activation.
3. Check eligibility with two and three previously selected perks, with and without Enigmatic Engineering, and with three, four and five different stage I technologies. Include a mix of research areas and a repeat selection attempt.
4. For every pair, test the weight table below and at its crisis threshold, a missing stage I prerequisite, an independent restriction and the application of additional factors. With the FEL effect inactive, results must match vanilla.
5. Check syntax, prefix, descriptor, package contents, localization keys and references in both languages, and icon registration. Record synthetic checks separately from observations in the game.

## In-game acceptance

The user runs the game checks. Record the conditions, outcome and any error messages for each scenario.

| Scenario | Expected result |
|---|---|
| Open the list before meeting the requirements | The perk cannot be taken. The tooltip identifies missing requirements. |
| With three perks including Enigmatic Engineering, complete a fourth stage I technology | With a free slot, the perk becomes available. The same holds for a qualifying empire loaded from an existing save. |
| Take FEL without Cosmogenesis | It consumes one slot. There is no free research, forced redraw or crisis path. It cannot be taken twice. |
| Continue ordinary research | A fifth stage I technology and stage II of a known pair can appear. Verify research completion and the upgrade on an eligible planet. |
| Check a restricted chain | FEL does not open robot manufacturing research when robots are outlawed. |
| Check an empire without FEL and another with both perks | The first retains vanilla behavior. The second retains the crisis path and technologies available through it. |
| Save and reload, then check both languages | The perk and technologies persist. The icon, names and tooltips display without unresolved keys. |

A rare card missing from a single draw does not establish a failure. Verify the precise factors in the definitions and confirm actual research availability in the game.

# Leader Editor — full rebuild requirements for Stellaris 4.6.2

## Contents

- [Build scope](#build-scope)
- [Sources and parser JSON](#sources-and-parser-json)
- [Authoring rules](#authoring-rules)
- [Changes between builds](#changes-between-builds)
- [Acceptance](#acceptance)

## Build scope

Status — approved. The reference release is Leader Editor 1.0.0. The first target is Stellaris 4.6.2 (9281).

A single command under `Instruments/RB_LE_Build_Support/` builds the entire mod from permanent repository inputs. Each run gets its own empty directory under `TMP/RB_LE/`. The migration uses the existing trait, occupation and portrait generators. Each shipped file is mapped to its build step or its authored source. For mixed files, the mapping identifies the template and generated sections.

| Component | Rebuild coverage |
| --- | --- |
| Traits | Addition and removal, basic and veteran traits, veteran classes, negative and destiny traits. Grant and removal conditions, ranks, opposites, ordering, pagination, icons and tooltips in both languages. |
| Background jobs | The entire catalogue, sources of availability, visibility conditions, names and navigation from the dossier. |
| Portraits | All species groups, including humanoids and non-humanoids. Species designer sets, robots and uplift outcomes, leader and ruler phenotypes, gender, layers, textures, conditions and variant order. Appearance recognition and editing. |
| Rest of the package | Decision, registers, dossier and personal information, editor actions, events and rooms, interface, localisation, original artwork, thumbnail and descriptor. Components that reference vanilla data have their references checked. |

## Sources and parser JSON

The tool profile defines search scopes by purpose so it also discovers new files and species groups. The command invokes the shared parser for game definitions, grant sources, related scripts, graphics definitions and localisation. Generation consumes JSON that preserves expanded templates, meaningful ordering, operators, scopes, references and provenance. If data is missing, first specify what the shared parser must expose. It alone parses game source text. The tool resolves referenced graphical assets, including assets from installed DLC. The report records the game version and source coverage. [Stellaris Parser](../Stellaris_Parser/README_EN.md)

## Authoring rules

Permanent JSON rules express the decisions in the mod requirements. Each rule gives its rationale, matching criteria and outcome. They cover section priority when several sources match, exclusions, manual family ordering, menu placement, tooltip contents and order, number formatting and appearance selection. Game values, ranks, resources and conditions come from the current parser JSON. An individual exception records both the object ID and the facts on which the decision depended. A change to those facts reopens the decision.

The sources are the dossier, occupation, portrait and trait menu requirements. During migration, compare them with the existing tables and decisions embedded in the old generators. Differences that change what a player sees or can do require review. [Dossier and veteran traits](../../docs/RB_LE/DOSSIER_MENU_REQUIREMENTS_EN.md) · [Background jobs](../../docs/RB_LE/BACKGROUND_JOBS_4_6_0_EN.md) · [Portraits](../RB_LE_Portraits/README_EN.md) · [Basic](../../docs/RB_LE/BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md) · [Negative](../../docs/RB_LE/NEGATIVE_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md) · [Destiny](../../docs/RB_LE/DESTINY_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md)

## Changes between builds

Compare current facts with a separately accepted snapshot from the previous build. Compare catalogue membership and changes within existing IDs. A new object that unambiguously matches an existing rule is handled automatically and recorded in the report. This also applies to changed tooltip values and new options in a known selector. Formatting or comment changes alone do not raise a review item.

A decision is needed when an unresolved change affects content, availability or the explanation shown to the player. Examples include a new scope in an occupation source, a trait matching two categories of equal priority, a missing rank, a change to the basis of a prior exclusion, an unknown portrait layer type, a missing asset and an unresolved substitution. Layer order, branches by role, gender or DLC, and changes to an asset at an existing path matter when they affect available appearances or generated artwork.

The report groups consequences by cause. Each entry gives the previous and current facts, affected IDs, source file and line or asset path, matching rule, affected mod component and the question for the author. Analysis continues through the other components while questions are open. A candidate with an unresolved change that affects the result is marked incomplete. Review questions are discussed in chat in groups of up to five. Updating the accepted snapshot is a separate action after review.

## Acceptance

1. Build the complete candidate from an empty workspace. Repeat generation from the saved JSON with the same rules and graphical resources. The file list and contents must match. Compare the package with 1.0.0 and account for each addition, change and removal.
2. On 4.6.2, check the updated volcanic occupation sources, the four changed tooltips in both languages and the two additional outfits for the female elf portrait. Trace the outfits from the selector through selection and reverse lookup in the editor. Report ID count changes and appearance count changes separately for each species group.
3. Use small versioned fixtures to exercise a new humanoid and non-humanoid portrait, a new option on an existing portrait, a new trait, a removed ID, an unfamiliar condition, an ambiguous category and a missing asset. Verify that a decision reopens when its supporting facts change and stays resolved when those facts are identical.
4. Check menu references, rank-specific grant and removal actions, pagination, icon and tooltip mapping, asset availability and localisation coverage. Record the version and coverage of historical snapshots. Identify any gaps where facts from an earlier version are unavailable.
5. After the synthetic checks, the user verifies humanoid and non-humanoid appearance changes and persistence, the new outfits, occupation selection, trait addition and removal, and tooltip display in game. Use the log from that run to assess the result.

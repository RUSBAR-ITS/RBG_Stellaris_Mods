# REF — generating dictionaries and repetitive code

## Contents

- [What is prepared in advance](#what-is-prepared-in-advance)
- [REF tools](#ref-tools)
- [Repetitive code](#repetitive-code)
- [Sources and parser](#sources-and-parser)
- [Catalog generation rules](#catalog-generation-rules)
- [Separating conditions](#separating-conditions)
- [Levels and defense](#levels-and-defense)
- [Runtime use](#runtime-use)
- [End-to-end check](#end-to-end-check)

[Русский](TZ_GENERATION_RU.md) · **Approved on 29 December 2026 as part of the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md)** · Stellaris `v4.6.*`

## What is prepared in advance

**Only REF's internal dictionaries and catalogs are generated from vanilla data.** The data generator transforms Stellaris data into records for equipment, technologies, station levels and two defense kinds. A record contains values, keys and relationships needed to access vanilla data. The mod reads those dictionaries during play. Intermediate JSON stays with the tool.

**Write the interface by hand.** When development requires many copies of the same code with different parameters, create a [dedicated generator](#repetitive-code) for that pattern. The vanilla data generator leaves interface and logic files untouched. A changed vanilla cost updates its dictionary entry. A new condition type requires a separate decision about mod support.

The existing tool produced the [reference snapshot](CATALOG_462_EN.md) for 4.6.2. The [dictionary representation](RESEARCH_STORAGE_EN.md#shipped-data) uses `common/inline_scripts/rbg_ssm_4k_ref/`. Store a record with literal fields and references per C. Keep only record references in the two display sequences. Shared mod procedures select handlers and map numbers to literal codes. In [experiments `.101` and `.102`](TZ_EDITOR_LAYOUT_EN.md#test-bench-results) the editing effect and the read-only trigger used the same cards for C=1 and C=4. Apply this format to all 113 codes.

## REF tools

Publish all additional REF generators and processors in the repository under `Instruments/RBG_SSM/ref_ui/`. This shared directory covers dictionary and catalog preparation, repetitive code generation, intermediate transformations and output verification.

Include each tool's source, rules, profiles, templates, persistent inputs and checks alongside its first output. Document inputs, outputs, execution order and commands for trial builds, updates and verification in `README_RU.md` and `README_EN.md`. Builds must be reproducible from a clean working directory independently of the 0.4.0 builder.

Keep intermediate data, trial builds and reports in `TMP/RBG_SSM_4K_REF/`. Include only files loaded by Stellaris in `RBG_SSM_4K_REF/mod/`, including in-game button handlers and shared procedures.

## Repetitive code

Define window layouts, geometry and element positions by hand in `.gui`. Keep separate windows in separate files. A general-purpose interface generator is outside the scope of this work.

**Button example.** For repeated bindings in the module column, define a pattern and the set of possible row starts Y once. The generator writes the bindings to a dedicated file in `common/button_effects/`. Each binding passes the column, Y and action to a shared procedure. The module count before filtering (22 for a starbase) does not determine the range of Y. Headers and collapsed sections affect row positions. Define editing rules once in the procedure. A rerun updates only the generated file.

**Click handling.** A binding identifies the column, physical start Y and action. A shared procedure checks both halves of the row, finds the resulting C in `cat_m{P}` or `cat_b{P}` and rechecks availability. Each header occupies one cell and identifies a section key G. Headers consume no P. Folding preserves P even when Y changes. Scrolling remains native. Scripts track no first visible row index.

Starbase example. Before filtering `cat_m1` holds 55, afterwards it holds 52. If Y stays the same, the same button now acts on C=52. If Y shifts, the button at the new position handles the component. Bindings contain no component or price literals. In defense, B and P resolve to the [original K](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry) in a reversed column. Use K to retrieve the key H and the reference stored at population time. Shared mod procedures validate references, edit the draft, calculate totals, save and handle orders.

**Checks.** Verify each element and action against the rules, including first and last positions, headers and column boundaries. Reject duplicate names, broken links, incorrect parameters and positions outside the limits. Sharing a binding requires matching visibility, availability, tooltip and action. Check build reproducibility, unchanged UI after a price change and unchanged dictionaries after a geometry change. Report insufficient capacity when a list exceeds its configured limit. In game, compare text, icon and click results after filtering and folding.

## Sources and parser

Keep the REF profile in the [REF tools directory](#ref-tools) separate from the production build profile. Start with the [source inventory](../../Instruments/RBG_SSM/profile.json). The tool determines files from its profile, requests parsing through [Stellaris_Parser](../../Instruments/Stellaris_Parser/) and consumes ordered JSON retaining path, source location, operators, order and repeated blocks. The shared parser handles syntax, substitutions and `inline_script` expansion. Identify missing parser fields before continuing generation if inputs are incomplete.

| Source relative to Stellaris | What to extract and why |
|---|---|
| `common/starbase_modules/*.txt`, `common/starbase_buildings/*.txt`, `common/inline_scripts/` | Key, kind, name/icon variants, conditions, limits, resources, duration, modifiers and `on_finished`. Include weapon files. |
| `common/scripted_variables/`, `common/economic_categories/` | Resolve price and day constants and the economic category parent. Keep conditional cost blocks separate. |
| `common/technology/`, `common/scripted_triggers/` | Verify references and scopes. Source technology, DLC, origin and system gates from actual checks. Preserve named trigger calls with their arguments. |
| `common/starbase_levels/{00_starbase_levels,02_orbital_ring_levels,04_space_citadel_levels}.txt` | Levels, `ship_size` mapping and native slot rows. Actual equipment capacity also depends on the station. |
| `common/ship_sizes/{00_starbases,00_ship_sizes,00_orbital_rings,00_space_citadel}.txt`, `common/scripted_variables/03_scripted_variables_ships.txt` | Hull defense capacity, class, `size_multiplier` and `base_buildtime` of platforms and cannons. |
| `interface/icons.gfx`, `localisation/{english,russian}/` | Store references to vanilla names and icons. Verify keys, sprites and textures. Check Russian terms by key against `Localisation_Base` per AGENTS.md section 25. |

**Dependency agreed.** As in [0.4.0](../../RBG_SSM_4K/mod/descriptor.mod), list [Expanded Starbase Slots 4K](../../RBG_ESS_4K/mod/descriptor.mod) in `dependencies`. Use the [ESS 4K window](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui) as the basis and `interface/starbase_view.gui` for comparison. REF adds its buttons in its own distribution while retaining ESS features. Read equipment capacity and committed slots through `rbg_ess_capacity` and `rbg_ess_count_committed` under the [refresh rule](TZ_PROCESSES_EN.md#open-and-refresh). Keep ESS sources untouched. The dictionary generator excludes the window and ESS calculations.

Use a fresh run directory under `TMP/RBG_SSM_4K_REF/` for input JSON, trial dictionaries and a report listing game version, input paths and hashes, counts and exclusions. Generation needs no experiment archive, old JSON or save data. Updates to packaged reference data are confined to dictionary and catalog files.

## Catalog generation rules

1. [Inventory](../../Instruments/RBG_SSM/equipment.py#L107). Classify sources into `starbase`, `orbital_ring`, `arkship` and `waystation`. Retain the first two. Report an unknown source, duplicate key or unresolved field with file and line. Keep one record per key even if it serves three station types.
2. Assign a unique C to each key. The numbering 1…113 in the [4.6.2 table](CATALOG_462_EN.md) reproduces the 0.4.0 tool for comparison only. Report changed keys, codes and bounds on update. [List ordering](TZ_EDITOR_LAYOUT_EN.md#list-order) is a separate decision.
3. Find positive `is_normal_starbase`, `is_orbital_ring` and `is_space_citadel` tests at the top of `potential` or in its direct `OR`. Record a set of families. Include the shared untyped `reloading_bay` and `immigration_bureau` in all three. Stop for review if the shape changes. Keep full `potential` for runtime. For each family derive column bounds and composition length from distinct C counts per kind.
4. Include `key, kind, families, group, variants[], costs[], category, days, repeat, empire_limit, capacity[], finish` plus rule references in each C record. Field `group` holds the top-level `category`. Field `category` holds the economic category resolved from `resources.category` and its parent. A variant pairs condition, name key, `GFX` and texture. Preserve order, match name and icon conditions, and use explicit name or `sm_<key>` for a simple icon. Verify both languages and texture. Apply the same variant to name, icon and tooltip.
5. For each `resources.cost` extract all resource, amount and block condition triples, including repeated resources. Check that category or parent resolves to `starbase_modules` or `starbase_buildings`. Slot kind and `construction_days` determine time. Category determines discount. Exclude upkeep. Check `empire_limit`, known `on_finished` and all capacity sources against the profile. Review new conditions, resources or effects before release.
6. Build one direct `has_technology` index T and T→C references from the [listed blocks](CATALOG_462_EN.md#technologies). Preserve boolean grouping, negation, optional scope transitions and scope of each test. Share only identical reads of the same owner. A `show_in_tech` entry adds no requirement. Name variants, conditional costs and capacity keep their own condition trees.
7. During catalog preparation, fix one sequence of C codes per equipment column in the catalog data. Order categories by Russian name, breaking ties by `group` key. Within a section order components by Russian name, breaking ties by C. Include each C once. Name and icon variants stay in the C record and do not affect position. The reference snapshot uses the full species-specific lure names for C=70…74. At runtime, traverse the fixed codes and display a header when `group` changes after filtering. The mod UI supplies headers and arrows. Player designs are outside these sequences.
8. For both sections and components, derive the sort key from the Russian name in the target vanilla version. Resolve nested `$…$` references for comparison, strip color markup and normalize spaces and case. In Russian place yo immediately after ye. Keep references and substitutions intact in the displayed text. Check Russian keys using the priorities in AGENTS.md section 25. Report differences from the installed game, missing keys, cycles and ambiguous dynamic names. A constant prefix of a dynamic name suffices when its substitution cannot affect the order among its neighbors. See [C=34 and C=35](CATALOG_462_EN.md#equipment-groups).

## Separating conditions

Rules derive from [condition handling](../../Instruments/RBG_SSM/orders.py#L106), [compatibility](../RBG_SSM_4K/TZ_EQUIPMENT_RULES_EN.md) and [ring rules](../RBG_SSM_4K/TZ_RING_CONFLICTS_EN.md). The dictionary records conditions and references between components. The table describes how shared mod procedures apply those records in the game. Here `{C}` denotes the input component code.

| Mod check | How data is used |
|---|---|
| `open_{C}` | Family and `potential` on the actual station. Move planet-local conditions for six ring buildings into skip checks. Keep `dragon_hatchery`, `ice_mining_station`, `offspring_outlook` and `mercenary_garrison` closed on rings pending level verification. |
| `gear_{C}` | Check `INCOMPATIBLE` pairs in both directions, including outside station and system restrictions. Extract predecessors from `starbase_buildable_is_in_queue_before`. Require a module installed here or an earlier positive group. Also accept a beastport for the hatchery. |
| `local_{C}` | Use `ENVIRONMENT`, lure, trader enclave, black hole and Dyson sphere conditions, empire limit including construction. On rings `RING_PLANET` covers six planetary exclusions and `RING_SYSTEM` four system limits including construction. Check the building's own type and tier III for the command center. Failure skips the row. |
| `allowed_{C}` | Remaining `possible`, dependencies, exclusions and negation of entire abort and destruction conditions. Negate an AND group with NAND. Ring transit hubs and command centers must not inherit a jammer's limit. Failure with positive outstanding work blocks the order. |

## Levels and defense

Read capacity and base duration from [hulls and levels](../../Instruments/RBG_SSM/defense.py#L140). The table provides reference values for the dictionary. Cannon eligibility and skip handling belong to the mod.

| Family | Defense slots per level | Cannon |
|---|---|---|
| Outpost, starbase I–IV | 3, 6, 9, 12, 15 | Only `starbase_citadel`. Outposts support planning only. |
| Ring I–III | 2, 4, 6 | III |
| Deep space citadel I–III | 9, 12, 15 | I–III |

Verify `shipclass_military_station`, weights 1 and 8 and base days 60 and 480. Preserve fixed and conditional `starbase_defense_platform_capacity_add`. The mutually exclusive equal `archaeo_rampart` variants grant one addition per module. Keep the overlord holding check for 13 ring modules. Platform and cannon prices come from [manual entry](TZ_MANUAL_PRICE_EN.md). Check `tech_titans` for outstanding cannon construction. Exclude weapon combinations, technology rates and research-driven repricing.

## Runtime use

The following mod files are authored and maintained separately from the dictionaries. Use prefix `rbg_ssm_4k_ref_` for custom objects. Retain shared row handlers, static GUI bindings and effect depth at four levels or fewer. The [procedure sequence](TZ_PROCESSES_EN.md) does not dictate call nesting.

| Mod files | How the mod uses dictionaries and campaign data |
|---|---|
| `common/scripted_triggers/`, `common/script_values/` | C and T tests, installed counts, costs, times and capacity. During station refresh read repeated unambiguous owner technology tests once into `pass_tech{T}`. Outside that batch, especially at purchase, evaluate the same tests on the live owner. Evaluate other scopes in context. |
| `common/scripted_effects/` | Filtering the fixed sequences by visible C fills `cat_m{P}` and `cat_b{P}`. When a component is selected, read C from the pair starting at Y and find its position P in that column. C identifies kind, rules and target, then `due`, amounts and days. At installation C supplies the vanilla key for `set_starbase_module` or `set_starbase_building`. |
| `interface/`, `common/button_effects/`, `common/scripted_loc/`, `localisation/` | Two window files and station header integration. Row name and icon read the same C from the shared odd cell. The tooltip reuses the name. Recheck both halves of the row before acting. Filtering C leaves no gap. Composition and preview read C from the composition even when the catalog hides it. |
| `common/ship_sizes/`, `common/section_templates/`, `common/global_ship_designs/`, `common/economic_categories/`, `common/static_modifiers/`, `common/strategic_resources/` | For N=1…30 supply the service hull, order design, category, absolute cost and speed modifiers and reserve resource. Hull `ID` determines N independently of the editor. The station publishes prices and days for N. |
| `common/on_actions/`, `events/`, `common/message_types/` | Buttons open editor and price window. `on_ship_built` accepts only unprocessed service hulls and passes N to fulfillment. Ignore other ships. |

**Agreed equipment catalog design.** Drop the technical system and star references from the [earlier probe](TZ_VISIBLE_CATALOG_EN.md). The [layout study](RESEARCH_COUNTRY_LABELS_EN.md) describes country fields, name and icon selection through `defined_text` and reachable pairs in fixed catalog order. A tool producing repetitive bindings takes prepared REF records and authored rules. It creates neither window layouts nor filtering procedures.

**Labels and availability.** [Observations from `.104`](archive/0.0.21/README_EN.md#results) used prepared fixtures. In the editor, evaluate presentation, catalog visibility and construction at the selected station separately.

- For C=34 keep the vanilla key `sm_ideology_beacon_built` and its ideology name substitution. With no ideology the test showed the base name “Beacon” in Russian. In `common/starbase_buildings/00_starbase_buildings.txt` visibility depends on station type and `tech_ideology_projection_1`. Construction requires the appropriate starbase tier or a deep space citadel, plus `owner = { exists = ideology }`. A separate label test with an ideology is excluded from the plan.
- For C=70…74 choose the name and icon **for each species independently** using the owner's `has_encountered_$CATEGORY$`, as in `common/inline_scripts/grand_archive/voidlure.txt`. Use the species variant after contact and the generic one before it. Normal construction requires meeting the corresponding species. The `force_voidlure_without_communication` exception in `potential` does not change the label variant. Handle the system condition `is_system_home_to_$CATEGORY$` in `local_{C}`. A variant change preserves C, its place in the predefined sequence and its button binding. The shared switch for all five lures was only a test control.

## End-to-end check

Consider starbase 01 with the technology researched and shipyard available. The example uses [abbreviated field names](TZ_DATA_EN.md#reading-the-names) to follow one component through every stage.

| Stage | Academy input and result |
|---|---|
| Parsing | `common/starbase_buildings/00_starbase_buildings.txt`, line 393, key `fleet_academy`. Resolve C=4, kind B, family S, category `starbase_buildings`, 100 alloys, 360 days, predecessor C=1. |
| Dictionary | Record 4 references T=29 and predecessor C=1. Record 40 shares T=29 and has its own predecessors. The shared mod check retrieves the applicable record by C. |
| Opening | Suppose the academy is the first visible building. With `pass_tech29=1` and station conditions met, `cat_b1=4`. The row displays `sm_fleet_academy`. With `pass_tech29=0` neither 4 nor 40 occupies a row. |
| Selection | Two shipyards and an academy give `d_n=2`, `d_gear1=1`, `d_qty1=2`, `d_gear2=4`, `d_qty2=1`. The reverse index gives `pass_pos4=2`, `pass_qty4=1`. |
| Preview and save | Without an installed academy, `v_have4=0`, `v_due4=1`. Until commit, `s1_pos4` and `q1_due4` retain their previous values. Successful save gives `s1_pos1=1`, `s1_qty1=2`, `s1_pos4=2`, `s1_qty4=1`, `q1_due4=1`. |
| Delivery | After validating the plan, `job_due4=1`. Install `fleet_academy` in the building row at group two. The next refresh gives `q1_have4=1`, `q1_due4=0`. |

For `fleet_academy`, vanilla `potential` requires a normal starbase and `tech_interstellar_fleet_traditions`. Code 4 is a building costing 100 alloys and 360 days. With the technology but no predecessor, display the row with the refusal reason. Add two shipyards C=1 before the academy. With one installed shipyard and no academy, outstanding counts are 1 and 1. Base totals are 150 alloys and 540 days. A 10% discount for both groups and double speed give 135 and 270. Reverse order at an empty station and check that saving is blocked. Restore order and compare draft, saved N, station quote, queue and delivery.

Expand parameters when checking generated files and verify both card access paths. The purchase trigger must be read-only. Check call depth from each command and button, including effects passed as parameters. [REF findings](RESEARCH_STORAGE_EN.md#two-access-paths) place the limit at four nested scripted effects.

Acceptance after implementation — two clean runs with identical inputs must produce identical dictionaries. Change the shipyard cost in a test input. Verify that only the corresponding data record changes and the hashes of interface and logic files stay unchanged. Check 113 codes and every reverse T link, condition 64, category 97, shared record 24, variants 70–74, 17 `on_finished` markers and all family limits. Negative tests include duplicate keys, unknown resources, new condition groups, missing textures and lost references. Check in game for duplicated completion effects. Document actual tool versions and invocation with the generator. For 4.6.2 compare the ordered 40 module codes and 73 building codes against the reference snapshot. Check all 118 label variants in both languages. Under identical conditions a language change must preserve the C sequence, section keys and button bindings. Verify column limits after filtering by station family.

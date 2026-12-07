# Planetary Infrastructure Framework build specification

## Contents

- [Status and scope](#status-and-scope)
- [Object splitting configuration](#object-splitting-configuration)
- [Variable rules](#variable-rules)
- [Unclassified definitions](#unclassified-definitions)
- [Vanilla equivalence checks](#vanilla-equivalence-checks)
- [Extension point checks](#extension-point-checks)
- [Acceptance](#acceptance)

## Status and scope

**Approved by the user on 7 December 2026.** The target is the installed Stellaris `v4.6.1`. Development covers `Instruments/PIF_Build_Support`. The existing `Stellaris_Parser` reads the inputs. [Parser](../../Stellaris_Parser/README_EN.md) · [Build tools documentation](PIF_TOOLS_REFERENCE_EN.md)

A single run must discover vanilla objects in five `common` directories (`districts`, `zones`, `zone_slots`, `buildings` and `pop_jobs`) and build their PIF layers. For object splitting, the parser expands `inline_script` calls with their arguments. Generated code retains calls to game scripted triggers and scripted effects, as well as script value references. Development of the MZBS presets is outside the scope of this task.

## Object splitting configuration

Rules live in the build tools project, outside the Python code. For each object family, the configuration specifies its source, how to distinguish subtypes where needed, the fields that stay in the root definition, the contents of each inline script and the order of its calls. A rule can depend on a block's position and contents. For example, a zone slot keeps `start` at the root, places `included_zone_sets` in `zs_config`, and places `potential` and `unlock` in `availability`. Moving a whole block preserves its nested conditions and their order.

Each declared extension point has a separate file and a call to that path from its object, including when the script body is empty. When two objects have identical contents, each retains its own path for dependent mods to override.

## Variable rules

- The builder automatically exposes tunable values as `@pif_...` variables according to shared rules for the object family and context. Known exceptions retain the game expression. For example, a rule can expose a top-level job flag and preserve `always = yes` within a condition. A new object name alone requires no configuration entry.
- The object and the purpose of the setting determine the variable name. Changing a value, reordering fields or adding a nearby setting preserves the name of the existing setting.
- Settings in separate blocks also include the block name. Blocks with the same keyword can be distinguished by a stable vanilla role, including the name of a source reference. When a setting has the same path and semantic identity in multiple blocks, its name gains a suffix in the order those blocks occur in the vanilla object after inline expansion (`_1`, `_2`, …). In this case an override follows the position within its group. Repeated fields within one block require establishing how the game processes that field. [v4.6.1 analysis](REPEATED_FIELDS_EN.md)
- Binding multiple fields to one variable requires an explicit rule. For example, the shared capacity setting for `zone_urban` controls `max_buildings` and `zone_building_slots_add`. If vanilla assigns different values to linked fields, the builder reports their paths and values. Release resumes after a decision on the binding. Equal numeric values alone do not establish a binding.

Within one modifier block, numeric assignments to the same `*_add` key produce one setting at the first occurrence. Its default is the signed sum after substituting vanilla variables. Repeated numeric `mult` assignments in a triggered modifier and repeated `auto_generate_description` flags in one job retain the last assignment at its original position. Separate blocks are processed independently. A `mult` containing a computed script value has distinct engine behavior, so its expressions retain their source order.

## Unclassified definitions

In a single pass, the builder collects fields without a placement rule, ambiguous rule matches and numeric values without a tuning rule or known exception. Each finding identifies the source file, object, field path and value. The report groups equivalent findings and retains all occurrences. Release waits for the outstanding findings to be resolved. Existing rules apply to new vanilla objects automatically.

## Vanilla equivalence checks

The reference comes from the vanilla files before the PIF splitting rules are applied. The validator independently parses the generated mod, expands its inline scripts, substitutes variable values and compares complete objects. It checks the object inventory, fields, operators, values, number of occurrences and order wherever it affects game behavior. Each permitted transformation must be explicitly described. The report identifies the object and field path for any unexplained difference.

A regression case introduces an unfamiliar field in a district display mask. If the generator drops the field, the reference must retain it and the difference report must identify it.

For supported repetitions the validator independently derives the expected sequence and value from the vanilla source. It checks that the generated mod contains one field with one setting, its position relative to other fields, and its effective default.

## Extension point checks

The validator compares each declared point against the configuration and exercises it through a test add-on. The checks must detect the following cases.

| Change to the test case | Expected observation |
|---|---|
| Supply contents for an empty inline script | The contents appear in the intended block of the target object. The corresponding category in a neighboring object retains its contents. |
| Remove the call to an empty script while keeping its file | The extension point check fails even if the vanilla equivalence check passes. |
| Override one `@pif_...` variable | All and only the fields bound to it in the configuration change, including fields in different scripts of the same object. |
| Reorder distinguishable settings or add a nearby setting with a different purpose | The existing variable name still controls the same fields. |
| Swap two indistinguishable blocks | `_1` controls the first occurrence in the new order and `_2` the second. Each occurrence can be overridden separately even when the vanilla defaults are equal. |

## Acceptance

Static acceptance covers all five layers, vanilla equivalence and extension point checks. Individual build artifacts and reports go in `TMP/PIF_Build_Support/`. The distribution contains the PIF game files.

On 7 December 2026 the PIF `2.0.0` candidate for `v4.6.1 (25d2)` passed static acceptance covering 1,214 objects, 10,277 extension points and 18,604 settings. All 424 reduced groups and the original order of 111 mixed `mult` pairs were checked. All 108 variable overrides and 16 script paths used by PIF_MZBS exist in the candidate. During the game run the engine selected PIF definitions for all 1,214 objects and reached galaxy generation. Planet inspection and verification of slots and capacity with the add-on remain separate in-game checks. [Release history](../../../docs/PIF/CHANGELOG_EN.md)

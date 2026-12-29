# SSM 4K 0.5.0 — porting the redesign

## Contents

- [Replacement scope](#replacement-scope)
- [Port rules](#port-rules)
- [Checks](#checks)

[Русский](TZ_PORT_RU.md) · [Source implementation](../RBG_SSM_4K_REF/README_EN.md) · [Consolidated redesign specification](../RBG_SSM_4K_REF/TZ_EDITOR_LAYOUT_EN.md)

Status — approved on 30 December 2026.

## Replacement scope

Replace the entire contents of `RBG_SSM_4K/mod/` version `0.4.0` with the distribution from `RBG_SSM_4K_REF/mod/` version `0.0.43`. The previous restriction on changing the regular build is lifted only for this port. Leave the source, the separate `RBG_SSM/` mod, development tools and playsets unchanged.

Exclude backward compatibility. Keep no scripts, textures or service objects from the previous distribution. Do not migrate templates, prices, designs, orders or variables from previous saves. Leave saves untouched.

## Port rules

1. Stage a clean distribution in `TMP/RBG_SSM_4K/` using a single source. Preserve gameplay, layout, calculations, text, object order and memory optimization.
2. Replace `rbg_ssm_4k_ref` with `rbg_ssm_4k` and `RBG_SSM_4K_REF` with `RBG_SSM_4K` in file names, directories, the namespace, identifiers, references and log labels. Preserve the `$REF$` parameter and `|REF|` calls, encodings, BOM and line endings. Copy DDS files byte for byte.
3. Use the name `RBG_SSM_4K - Space Station Manager 4K`, version `0.5.0`, game target `v4.6.*` and dependency `Expanded Starbase Slots 4K`. Match `descriptor.mod` and the external `RBG_SSM_4K.mod` pointing to the regular build.
4. After validation replace the entire distribution directory. A temporary copy of the previous distribution may exist only during replacement and verification. Update the guide, changelog and vanilla impact list in both languages.

## Checks

- Compare the full set of paths and every file against the source, allowing only the specified substitutions. Expect 366 files including 69 DDS files. Rule out path collisions, leftover files and source namespace references.
- Check script and UI references, both localizations, 30 service hulls, delivery events, descriptors and source integrity. Repeat the comparison after installation.
- In game the user runs the regular build with its dependency and REF disabled. In a new campaign check opening the editor, tabs, pricing, saving, recalculation, purchase, cancellation, delivery and reloading. Review the log after launch.

# RBG_MSC — Changelog

## Contents

- [Version 0.0.1](#version-001)

## Version 0.0.1

25 December 2026 · Stellaris 4.6.2 (9281) · [Русский](CHANGELOG_RU.md) · [Specification](TZ_EN.md) · [Vanilla files](VANILLA_CHANGES_EN.md)

- The shared construction check now ignores all four Arc Furnace stages, all three Dyson Swarm stages and their combinations. The change applies to players and AI, including the check for the Aetherophasic Anchor module.
- Other restrictions remain in place. In particular, an Arc Furnace still blocks construction of a Galactic Crucible and conversion of a swarm into a Dyson Sphere.
- Added a [descriptor](../../RBG_MSC/mod/descriptor.mod) with `supported_version="v4.6.*"` and a [single trigger override](../../RBG_MSC/mod/common/scripted_triggers/rbg_msc_megastructure_triggers.txt). The mod remains unregistered.

**A ring world will destroy the planet hosting the furnace** when `ring_world_2_intermediate` finishes. Use a copy of a save for testing.

The parser confirmed that only seven type checks changed. Of 3,880 simulated scenarios, results differed in the 57 expected cases. The [in-game checks](TZ_EN.md#checks) are still pending.

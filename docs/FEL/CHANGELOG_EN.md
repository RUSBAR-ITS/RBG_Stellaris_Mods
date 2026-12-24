# FEL changelog

## Contents

- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)
- [Draft specification](#draft-specification)

## Version 0.0.2

**22 December 2026.** [Русская версия](CHANGELOG_RU.md) · [Specification addendum](TZ_ARTWORK_EN.md)

- Heirs of the Ancients now uses the [Artificial Star icon](artwork/fel_artificial_star.png) as a 52×60 DDS with transparent corners. The original sprite binding is preserved.
- Added the [512×512 mod cover](../../FEL/mod/thumbnail.png) and set `picture="thumbnail.png"` in the descriptor. Also checked title legibility at 160×160.
- Updated [artwork generation and verification](../../Instruments/FEL/README_EN.md). Both images can be rebuilt from permanent sources.

Both files matched the approved previews byte for byte in a clean build and a repeat build. Scripts, localizations and sprite registration match 0.0.1. All 60 eligibility checks and 4,616 research checks passed. Launcher and in-game display remain untested.

## Version 0.0.1

**22 December 2026.** [Русская версия](CHANGELOG_RU.md) · [Specification](TZ_EN.md) · [Vanilla files](VANILLA_CHANGES_EN.md)

- Added Heirs of the Ancients. The perk requires Enigmatic Engineering, three previously selected perks in total and four distinct stage I Fallen Empire building technologies.
- Updated draw weights for 16 pairs. FEL alone uses ×0.50 for both stages. With Cosmogenesis, the higher available factor applies. Each second stage retains its matching first stage.
- Added English and Russian tooltips, an original 52×60 icon, glossary entries and [build and verification tools](../../Instruments/FEL/README_EN.md).

File checks passed for 60 eligibility scenarios and 4,616 research weights, prerequisites and restrictions. Both localizations, sprite registration, icon format, descriptor and package contents were checked. [In-game acceptance](TZ_EN.md#in-game-acceptance) is pending.

## Draft specification

**22 December 2026.** [Русская версия](CHANGELOG_RU.md)

- Prepared the [draft specification](TZ_EN.md) for Heirs of the Ancients and both stages of Fallen Empire building research.
- Listed the [affected definitions](VANILLA_CHANGES_EN.md) for Stellaris 4.6.2.


# RBG_SSM 0.0.2 — starbase template editor

## Contents

- [Opening the editor](#opening-the-editor)
- [First test](#first-test)
- [Template controls](#template-controls)
- [Verification](#verification)

[Русский](README_RU.md) · [0.0.2 specification](TZ_EDITOR_EN.md) · [Changes](CHANGELOG_EN.md) · [Vanilla objects](VANILLA_CHANGES_EN.md)

## Opening the editor

Use a **single-player campaign copy** for Stellaris 4.6.2 (9281) without objects from the 0.0.1 test. Enable **RBG_SSM - Space Station Manager** in the test playset. Select one of your regular starbases and choose **Command → Templates** beside the Modules heading. The editor panel should appear on the right.

This build uses six designs from the [mockup](EDITOR_EN.svg). The editor supports ten templates per empire, with 100 positions per template. Technology filtering, purchases and installation are outside this build. The panel uses `interface/starbase_view.gui`. If another mod replaces this file, use only RBG_SSM in the initial test playset.

## First test

Start with **template 01 only**. Verify the exact name after reloading the campaign before populating other slots.

1. Click the name or Rename. Enter **Ёж A7** on the on-screen keyboard. Use A / a to change case and RU / EN to switch alphabets. Erase 7, type 8 and click Done. Check for **Ёж A8**.
2. Add a Shipyard, Fleet Academy, Anchorage, another Shipyard and Crew Quarters in that order. Both Shipyard rows should show 2 in the Total of type column. Their module slots are 1 and 3. The template uses 5 / 100 positions.
3. Save the template and reopen it from another owned starbase. Save the campaign, reload it and compare the name, icons, order and slot numbers again.
4. Change the name and move the second Shipyard up one row. Click Cancel and reopen the record. Expect the original name and contents.
5. Then run the [remaining slot and capacity tests](TZ_EDITOR_EN.md#checks). Compare equipment, queue, resources and leaders before and after the test.

If a step fails, record the step, expected and actual text, a screenshot and lines mentioning `rbg_ssm` or `starbase_view.gui` from `Documents/Paradox Interactive/Stellaris/logs/error.log`.

## Template controls

| Control | Action |
|---|---|
| Arrows beside the number and New | Open existing records or a free number. Pending edits offer a choice to save, discard or stay. |
| + in the catalog or template | Appends an instance. Unique buildings use checkboxes. |
| − beside a quantity | Removes the last occurrence of the design in the current order. |
| × on a row | Removes that specific instance. |
| Row arrows | Move one instance. All rows of a design share one count. |
| Arrows to the right of the list | Scroll one or five rows. Both catalogs fit three items each. |
| Done | Closes the keyboard and retains the name in the draft. |
| Save | Writes the name and contents together without checking starbase capacity. |
| Cancel or editor close button | Closes the editor and discards edits. Use the panel's own close button for this test. |

This experiment limits names to **32 characters**. Empty names display as “Template 01” with the corresponding number. Duplicate names are allowed. Use the on-screen keyboard for input. To test physical keys in rename mode, use `Ctrl` with QWERTY letters and digits, `Ctrl+Space`, `Ctrl+Backspace` and `Ctrl+Enter`. The panel controls alphabet and case. Use the on-screen keys for Ё, Х, Ъ, Ж, Э, Б and Ю. Check for accidental map actions during input and normal shortcuts after clicking Done.

## Verification

The [synthetic check](../../Instruments/RBG_SSM/README_EN.md) parses the generated scripts and runs button actions in a model. It checks bindings, RU and EN keys, icons, character input and storage, ten independent records, reordering, removal, stale data cleanup and the 100-position limit.

**Stellaris testing remains necessary.** Panel rendering, actual selection scope, text updates, keyboard dispatch and loading a real save depend on the engine.

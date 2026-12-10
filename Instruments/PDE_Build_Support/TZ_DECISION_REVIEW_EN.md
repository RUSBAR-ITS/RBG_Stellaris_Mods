# PDE decision review during builds

## Contents

- [Purpose](#purpose)
- [Comparison](#comparison)
- [Report requirements](#report-requirements)
- [Recording decisions](#recording-decisions)
- [Acceptance](#acceptance)

## Purpose

Approved on 9 December 2026. Each build should answer “Which decisions warrant another look after the game changed, and why?” Menu classification, manual placement restrictions and story warnings are PDE editorial decisions. When several sections fit, the report gives the evidence for each option. The author chooses the section. [Generator specification](TZ_EN.md) · [PDE classification](../../docs/PDE/DEPOSIT_CLASSIFICATION_EN.md) · [Placement requirements](../../docs/PDE/REQUIREMENTS_EN.md#manual-placement-rules)

## Comparison

A normal build compares the shared parser's JSON with the last accepted PDE snapshot and identifies both game versions. Repeating a build preserves the comparison point. The accepted snapshot and editorial decisions are available from a clean work directory.

For each deposit, consider its introduction or disappearance, direct effects, and the conditions and sites that grant, remove or test it. Include external dependencies through scripted triggers and parameters. The consuming object, operation, scope and meaning of the condition determine relevance. Changes to line numbers, indentation or comments alone produce no review question. File and line locate the evidence. When either snapshot lacks evidence for a comparison, the report identifies what is unknown.

## Report requirements

Each question identifies the deposit, the current PDE decision, the old and new game behavior, its source and the part of the editor affected. Show both sides of a condition change as expressions or plain language. A new ID lists effects, known grant sites and candidate sections. A removed ID lists its associated decisions.

| Change | What to review |
| --- | --- |
| An anomaly now also grants a deposit previously known from an origin | Show the current section and both sources. For event deposits, PDE gives anomalies precedence over origins. |
| A building or specialization introduces a deposit check | Review placement and removal tooltips. Identify the consuming object, scope and other material requirements. This dependency alone gives no reason to move the deposit to another section. |
| An eligible body, placement operation or story consequence of removal changes | Identify the specific PDE visibility rule, action or warning and the game condition on which it relies. |
| An unfamiliar construct appears | Show the expression, its source and which conclusion is uncertain. Group occurrences with the same meaning into one question listing the affected IDs. |

## Recording decisions

The author can confirm or revise the current decision. A question stays open until reviewed. Repeated builds with identical input show it once. After confirmation, the same evidence is accounted for. If the evidence changes again, the report shows the new difference. Recording a decision for one deposit or tooltip preserves other open questions.

## Acceptance

1. Compare 4.6.0 and 4.6.2. Show that the definition of `d_volcanic_fumarole` stayed the same while a building and a specialization acquired checks. The report explains why to review the tooltips. Preserve the current section and placement rule.
2. Introduce a test deposit that fits two sections. Without adding its ID to the editorial catalog, get one question showing both options, their reasons and sources.
3. Change a building's technology requirement while retaining the deposit ID. The report shows both technologies and the affected tooltip. A separate edit limited to comments and line numbers produces zero new questions.
4. Introduce one unfamiliar construct for two deposits. Get one open question with the expression and both IDs. The report identifies the limit of the analysis.
5. Repeat the build before and after the author's decision. Verify that an open question persists without duplicates, other open questions persist, and new evidence can reopen the issue.

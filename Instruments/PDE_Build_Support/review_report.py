"""Write a navigable author report alongside the machine-readable evidence."""
import json
from review_facts import EFFECTS, GRANTS


def source(row):
    return f"{row['file']}:{row['line']}"


def display(value, terms):
    if value is None or value == []:
        return [terms["absent"]]
    if isinstance(value, list):
        return [line for item in value for line in display(item, terms)]
    if not isinstance(value, dict):
        return [str(value)]
    if "uses" in value:
        lines = [source(value["source"]), terms["observed_effects"]]
        effects = [f"{k} = {v}" for k, items in value["fields"].items() if k in EFFECTS for v in items]
        lines.extend(effects or [terms["no_recognized_effects"]])
        lines.extend(expr for items in value.get("unknown", {}).values() for expr in items)
        lines.append(terms["grant_sources"])
        grants = [r for r in value["uses"] if r["operation"] in GRANTS]
        return lines + (display(grants, terms) if grants else [terms["no_known_grant"]])
    if "section" in value:
        return [value["section"], *([terms["priority"]] if "priority" in value else []),
                *display(value["evidence"], terms)]
    if "file" in value:
        line = " · ".join(str(v) for v in (source(value), value.get("object"), value.get("operation"),
                            value.get("expression"), value.get("reason"), " → ".join(value.get("path", []))) if v)
        guards = value.get("conditions", value.get("adjacent", []))
        lines = [line, *("  " + condition for condition in guards)]
        for edge in value.get("via", []):
            lines += ["  ↳ " + part for part in display(edge, terms)]
        return lines
    if "matching_effects" in value:
        return [json.dumps(value["matching_effects"], ensure_ascii=False),
                *(r["deposit"] + " · " + source(r) for r in value["examples"])]
    return [json.dumps(value, ensure_ascii=False)]


def write_views(run, report, rule):
    for lang in ("RU", "EN"):
        t = rule("review_" + lang.lower())
        local = rule("localization_" + ("russian" if lang == "RU" else "english"))
        translations = rule("phrases_russian") if lang == "RU" else {}
        contents, sections = [], []
        for index, question in enumerate(report["questions"], 1):
            ids = list(question["current_decisions"])
            aspects = list(dict.fromkeys(x.split("/", 1)[1].split("/")[0] for x in question["targets"]))
            title = ", ".join(ids) + " — " + ", ".join(t[a] for a in aspects)
            contents.append(f"- [{title}](#q{index})")
            sections.extend([f'<a id="q{index}"></a>', "", "## " + title, "", question["basis_version"] + " → " + report["game"], ""])
            for key, decision in question["current_decisions"].items():
                if key in question["sources"]:
                    sections.append(f"- `{key}` · `{source(question['sources'][key])}`")
                sections.append("- " + t["definition"] + " · " + t["changed" if question["definition_changed"][key] else "same"])
                if decision:
                    labels = [local["menu"].get(str(s["screen"]) + "_label", s["catalog"]) for s in decision["sections"]]
                    sections.extend(["- " + t["section"] + " · " + ", ".join(labels),
                                     "- " + t["manual"] + " · `" + " ".join((decision["manual_placement"] or t["absent"]).split()) + "`"])
                    for mode in ("add", "remove"):
                        for warning in decision.get(mode + "_tip", {}).get("warnings", {}):
                            sections.append("- " + local["fixed"][warning])
                    if any(a.endswith("_tip") for a in aspects):
                        sections.extend("- " + translations.get(note, note) for note in decision["external_notes"])
                    for aspect, action in (("removal", "remove_action"), ("action", "add_action")):
                        if aspect in aspects and decision[action]:
                            sections.extend(["", t["existing_action"], "", "```text", decision[action], "```", ""])
                else:
                    sections.append("- " + t["unclassified"])
            sections.extend(["", t["targets"] + " · " + ", ".join(f"`{v}`" for v in question["targets"]), ""])
            changes = question["changes"]
            if "occurrences" in question:
                changes = [item for items in question["occurrences"].values() for item in items]
            for item in changes:
                sections.extend(["**" + t.get(item["subject"], item["subject"]) + "**", ""])
                for side in ("before", "after"):
                    sections.extend([t[side], "", "```text", *display(item[side], t), "```", ""])
                    for name, evidence in item.get("predicates", {}).items():
                        predicate = evidence[side]
                        if predicate:
                            sections.extend([f"`{name}` · `{source(predicate)}`", "", "```text",
                                             predicate["expression"], "```", ""])
                if item.get("candidates"):
                    sections.extend([t["alternatives"], "", "```text", *display(item["candidates"], t), "```", ""])
                if "conclusion" in item:
                    sections.extend([t[aspects[0] + "_limit"], ""])
        lines = ["# " + t["title"], "", "## " + t["contents"], "", *contents,
                 "- [" + t["coverage"] + "](#coverage)", "", *sections, '<a id="coverage"></a>', "", "## " + t["coverage"], ""]
        if report["limitations"]:
            lines.append(t["legacy"])
        for file, reason in report["parser_limitations"].items():
            lines.extend(["", f"- {t['skipped']} · `{file}` · {reason}"])
        for item in report["unresolved_parameters"]:
            lines.extend(["", f"- `{source(item)}` · `{item['operation']} = {item['argument']}` · " + t["binding"]])
        (run / f"decision_review_{lang}.md").write_text("\n".join(lines) + "\n", encoding="utf8")

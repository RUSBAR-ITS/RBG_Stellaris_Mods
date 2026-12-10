"""Emit the approved hierarchy and its state-dependent navigation."""
from pathlib import Path
from textwrap import indent


def block(name, body):
    return name + " = {\n" + indent(body, "\t") + "\n}"


def inline(script, **arguments):
    return block("inline_script", "\n".join(f"{k} = {v}" for k, v in {"script": script, **arguments}.items()))


def write(path, text, bom=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((text.rstrip() + "\n").encode("utf-8-sig" if bom else "utf-8"))


def event(group):
    return "CDPD." + str(group["id"])


def route(group):
    return "CDPD." + str(1000 + group["id"])


def records(candidate, catalogs, actions, previews):
    directory = candidate / "common/inline_scripts"
    master = []
    for part, members in catalogs.items():
        entries = []
        for slug in members:
            fields = {"ID": "cdpd_" + slug}
            if slug in actions:
                effect = actions[slug]
                if previews.get(slug):
                    effect += " custom_tooltip = " + previews[slug]
                fields["NATIVE_PREVIEW"] = '"' + effect + '"'
            prefix = "cdpd_$MODE$_" + slug
            fields.update(LABEL=prefix + "_label", TIP=prefix + "_tip", VISIBLE=prefix + "_visible",
                          ACTION=prefix, SCREEN="$SCREEN$")
            entries.append(inline('"cdpd/menu/cdpd_$PASS$"', **fields))
        if entries:
            write(directory / (part + ".txt"), "\n\n".join(entries))
            master.append(inline(part, PASS="$PASS$", MODE="remove", SCREEN="$SCREEN$"))
    write(directory / "cdpd/catalog/cdpd_all.txt", "\n\n".join(master))


def menus(candidate, screens, catalogs, placement, all_ids, rules):
    parents = {c: k for k, d in screens.items() for c in d["children"]}
    available = {}
    def members(key):
        screen = screens[key]
        slugs = {s for part in screen["catalogs"] for s in catalogs.get(part, [])}
        for child in screen["children"]:
            slugs.update(members(child))
        available[key] = slugs
        return slugs
    members("cdpd_root")
    triggers, add, remove = [], [], []
    router = (rules / "router.txt").read_text("utf8").strip()
    header = (rules / "menu_header.txt").read_text("utf8").strip()
    catalog_order = [s for members in catalogs.values() for s in members]
    for key, screen in screens.items():
        root = key == "cdpd_root"
        deleting = key == "cdpd_section_remove"
        if not root:
            if deleting:
                checks = ["is_deposit_type = d_" + s for s in sorted(all_ids)]
                test = block("any_deposit", block("OR", "\n".join(checks)))
            else:
                variants = {}
                for slug in catalog_order:
                    if slug in available[key]:
                        variants.setdefault(placement[slug], "cdpd_add_" + slug + "_visible = yes")
                tests = list(variants.values())
                test = tests[0] if len(tests) == 1 else block("OR", "\n".join(tests)) if tests else "always = no"
            triggers.append(block(key + "_available", test))
        parent = route(screens[parents[key]]) if not root else None
        passes = []
        for count in (True, False):
            lines = []
            for child in screen["children"]:
                if count:
                    lines.append(inline("cdpd/menu/cdpd_rank", ID=child, VISIBLE=child + "_available"))
                else:
                    lines.append(inline("cdpd/menu/cdpd_section_option", ID=child, LABEL=child + "_label",
                                        SCREEN=route(screens[child])))
            for part in screen["catalogs"]:
                if deleting:
                    lines.append(inline(part, PASS="rank" if count else "option", SCREEN=route(screen)))
                elif catalogs.get(part):
                    lines.append(inline(part, PASS="rank" if count else "option_preview", MODE="add", SCREEN=route(screen)))
            passes.append("\n".join(lines))
        navigation = inline("cdpd/menu/cdpd_navigation", SCREEN=route(screen), PARENT=parent) if parent else inline(
            "cdpd/menu/cdpd_root_navigation", SCREEN=route(screen))
        body = [f"id = {event(screen)}", f"title = {key}_label", f"desc = {key}_panel", "picture = " + screen["picture"],
                "is_triggered_only = yes", block("immediate", "\n".join(filter(None, (
                    "cdpd_begin_count = { SIZE = 10 }", passes[0], "cdpd_set_bounds = yes")))), passes[1], navigation]
        display = block("country_event", "\n".join(filter(None, body)))
        if root:
            write(candidate / "events/cdpd_menu_events.txt", header + "\n\n" + display)
        else:
            routing = router.replace("{ROUTE}", route(screen)).replace("{SCREEN}", event(screen))
            routing = routing.replace("{PARENT}", parent).replace("{VISIBLE}", key + "_available")
            (remove if deleting else add).extend([routing, display])
    for mode, events in (("add", add), ("remove", remove)):
        write(candidate / f"events/cdpd_{mode}_events.txt", "namespace = CDPD\n\n" + "\n\n".join(events))
    write(candidate / "common/scripted_triggers/cdpd_menu_triggers.txt", "\n\n".join(triggers))
    cleanup = "\n".join("\tclear_variable = " + key + "_rank" for key in screens if key != "cdpd_root")
    template = (rules / "menu_effects.txt").read_text("utf8")
    write(candidate / "common/scripted_effects/cdpd_menu_effects.txt", template.replace("{RANK_CLEANUP}", cleanup))


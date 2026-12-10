"""Exercise the expanded PDE controls and page bounds using integer menu variables."""
import operator

from prepare import Expansion, MemoryTemplates, Parser, ScriptSettings, Source, parse_text, project


def field(nodes, key):
    value, = [value for name, _, value, _ in nodes if name == key]
    return value


def number(value, state):
    return int(value) if value.lstrip("-").isdigit() else state[value]


def matches(nodes, state):
    check = field(nodes, "check_variable")
    _, comparison, operand, _ = next(node for node in check if node[0] == "value")
    compare = {"=": operator.eq, "<": operator.lt, ">": operator.gt}[comparison]
    return compare(state[field(check, "which")], number(operand, state))


def execute(nodes, state):
    for name, _, body, _ in nodes:
        if name == "if":
            passed = matches(field(body, "limit"), state)
            if passed:
                execute([node for node in body if node[0] != "limit"], state)
        elif name == "else":
            if not passed:
                execute(body, state)
        elif name == "cdpd_visit":
            state["route"] = field(body, "SCREEN")
        else:
            variable = field(body, "which")
            value = number(field(body, "value"), state)
            if name == "set_variable":
                state[variable] = value
            elif name == "change_variable":
                state[variable] += value
            elif name == "multiply_variable":
                state[variable] *= value
            else:
                raise AssertionError(f"Unexpected menu effect {name}")


def verify_pagination(candidate, parsed):
    settings = ScriptSettings(parsed / "config.json")
    directory = candidate / "common/inline_scripts"
    templates = MemoryTemplates({path.relative_to(directory).as_posix(): path.read_text("utf8")
                                 for path in (directory / "cdpd/menu").glob("*.txt")}, settings.inline)
    effects = candidate / "common/scripted_effects/cdpd_menu_effects.txt"
    # Only the integer effects are exercised. Bind their arguments as the menu does.
    source = effects.read_text("utf8").replace("$SIZE$", "10").replace("$ID$", "deposit")
    nodes, _ = Parser(Source(source, effects.name), settings.syntax, specials=False).sequence()
    definitions = [project(node) for node in nodes]

    def recount(entries, page):
        state = {"cdpd_page": page}
        execute(field(definitions, "cdpd_begin_count"), state)
        for _ in range(entries):
            execute(field(definitions, "cdpd_assign_rank"), state)
        execute(field(definitions, "cdpd_set_bounds"), state)
        return state

    for root in (False, True):
        script = "cdpd_root_navigation" if root else "cdpd_navigation"
        args = "SCREEN = CDPD.1002" if root else "SCREEN = CDPD.1004 PARENT = CDPD.1002"
        call = f"inline_script = {{ script = cdpd/menu/{script} {args} }}"
        document = parse_text(call, settings.syntax, script, expansion=Expansion(templates, settings.inline))
        options = [project(node)[2] for node in document.items]
        names = [field(option, "name") for option in options]
        expected = ["cdpd_next", "cdpd_previous"] + ([] if root else ["cdpd_back"]) + ["cdpd_close"]
        assert names == expected, (script, names)
        assert field(field(field(options[-1], "hidden_effect"), "country_event"), "id") == "CDPD.3"
        if not root:
            back = {"cdpd_page": 3}
            execute(field(options[-2], "hidden_effect"), back)
            assert back == {"cdpd_page": 1, "route": "CDPD.1002"}
        for entries in (0, 1, 10, 11, 20, 21):
            pages = (entries + 9) // 10
            for page in range(1, max(1, pages) + 1):
                state = recount(entries, page)
                assert state["cdpd_pages"] == pages
                for option, step in zip(options[:2], (1, -1), strict=True):
                    assert matches(field(option, "trigger"), state) == (pages > 1)
                    if pages > 1:
                        clicked = state.copy()
                        execute(field(option, "hidden_effect"), clicked)
                        assert clicked["cdpd_page"] == 1 + (page - 1 + step) % pages
                        assert clicked["route"] == ("CDPD.1002" if root else "CDPD.1004")
    # Removing the only item on page three selects page two and its ten remaining entries.
    after_removal = recount(20, 3)
    assert (after_removal["cdpd_page"], after_removal["cdpd_offset"], after_removal["cdpd_last"]) == (2, 10, 20)

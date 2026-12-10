"""Build first-hover trait cards from the ordered vanilla modifier blocks."""
import re
from decimal import Decimal

from vanilla import leader_trait_fields, block, defined, fields, layers, render


from vanilla import rule

HEADINGS = rule("tooltips")["headings"]
ALIASES = rule("tooltips")["aliases"]
FRACTIONS = rule("tooltips")["fractions"]
PERCENT_POINTS = rule("tooltips")["percent_points"]
REGEN_RATINGS = rule("tooltips")["regen_ratings"]
NOTES = rule("tooltips")["notes"]

SELECTED = "event_target:rb_le_selected_leader"


class TraitTooltips:
    def __init__(self, game, loc, parents, shared, scoped):
        self.game, self.loc, self.parents = game, loc, parents
        self.shared = shared
        self.scoped = scoped
        self.notes = NOTES
        self.effects = []
        self.selectors = [defined("rb_le_crime_label", "MOD_PLANET_CRIME_ADD", [])]
        self.dynamic = {}
        self.conditions = {}
        self.scoped_keys = set()
        self.constants = {}
        for path in game.files("common/scripted_variables"):
            for entry in game.entries(path):
                if isinstance(entry, list) and entry[0] == "=" and entry[1].startswith("@") and isinstance(entry[3], str):
                    self.constants[entry[1]] = entry[3]

    def reference(self, key):
        assert key in self.loc or key in NOTES["english"], key
        return "$" + key + "$"

    def leader_text(self, key, leader_scope="rb_le_selected_leader"):
        if key not in self.scoped:
            return self.reference(key)
        # Resolve the installed translation with the selected leader as its subject.
        name = "rb_le_text_" + key
        if key not in self.scoped_keys:
            self.selectors.append(defined(name, key, []))
            self.scoped_keys.add(key)
        return f"[{leader_scope}.{name}]"

    def conditional(self, condition, text, otherwise=""):
        if not condition:
            return text
        pair = (condition, text, otherwise)
        if pair not in self.conditions:
            name = f"rb_le_tip_part_{len(self.conditions) + 1}"
            self.conditions[pair] = name
            self.shared[name + "_text"] = text
            fallback = "BLANK_STRING"
            if otherwise:
                fallback = name + "_inactive"
                self.shared[fallback] = otherwise
            self.selectors.append(defined(name, fallback, [(condition, name + "_text")]))
        return "[rb_le_selected_leader." + self.conditions[pair] + "]"

    def modifier_name(self, key, leader_scope):
        if key == "planet_crime_add":
            return f"[{leader_scope}.Owner.rb_le_crime_label]"
        for candidate in (ALIASES.get(key), "MOD_" + key.upper(), "mod_" + key, key):
            if candidate in self.loc:
                return self.reference(candidate)
        raise ValueError(f"No vanilla localization for modifier {key}")

    def amount(self, key, raw, multiplier, prepare, leader_scope):
        percent = key.endswith("_mult") or key in FRACTIONS
        factor = 100 if percent or key in REGEN_RATINGS else 1
        suffix = "%" if percent or key in PERCENT_POINTS else ""
        number = Decimal(self.constants[raw] if raw.startswith("@") else raw) * factor
        if multiplier and re.fullmatch(r"-?\d+(?:\.\d+)?", multiplier):
            if Decimal(multiplier) != 1:
                return format((number * Decimal(multiplier)).normalize(), "+f") + suffix
            multiplier = ""
        if not multiplier:
            if raw.startswith("@"):
                places = max(0, -number.normalize().as_tuple().exponent)
                if key in REGEN_RATINGS:
                    return f"${raw}|(100){places}+$"
                return f"${raw}|{places}+{'%' if percent else ''}$" + (suffix if not percent else "")
            return format(number.normalize(), "+f") + suffix
        spec = (raw, factor, multiplier)
        name = self.dynamic.setdefault(spec, f"rb_le_trait_amount_{len(self.dynamic) + 1}")
        prepare[name] = spec
        sign = "+" if number > 0 else ""
        return f"{sign}[{leader_scope}.Owner.{name}]{suffix}"

    def prepare_amount(self, name, spec):
        raw, factor, multiplier = spec
        variable = re.fullmatch(r"(this|species|owner)\.(\w+)", multiplier)
        source = multiplier.removeprefix("this.")
        # Variables and the Paladin's fleet can be absent on an otherwise eligible leader.
        guard = ""
        if variable:
            guard = "is_variable_set = " + variable[2]
            if variable[1] != "this":
                guard = variable[1] + " = { " + guard + " }"
        elif multiplier.startswith("planet."):
            guard = "exists = planet.sector" if multiplier.startswith("planet.sector.") else "exists = planet"
        elif multiplier == "value:num_paladins_in_system":
            guard = "exists = fleet"
        elif multiplier == "value:harkaloid_organ_lifespan_bonus":
            guard = "is_variable_set = harkaloid_lifespan_bonus"
        steps = [f"set_variable = {{ which = {name} value = {SELECTED}.{source} }}"]
        if factor != 1:
            steps.append(f"multiply_variable = {{ which = {name} value = {factor} }}")
        steps.append(f"multiply_variable = {{ which = {name} value = {raw} }}")
        if guard:
            return [f"set_variable = {{ which = {name} value = 0 }}",
                    block("if", ["limit = { " + SELECTED + " = { " + guard + " } }", *steps])]
        return steps

    def modifier_group(self, scope, members, prepare):
        condition = members.pop("potential", "")
        # Trait FROM denotes the recipient of this particular modifier, not the event caller.
        if re.search(r"\bfrom\b", condition, re.I):
            target = {"background_planet_modifier": "background_planet", "fleet_modifier": "fleet",
                      "planet_modifier": "owner", "sector_modifier": "owner"}[scope]
            condition = re.sub(r"\bfrom\b", target, condition, flags=re.I)
            if target == "fleet" and "exists = fleet" not in condition:
                condition = "{ exists = fleet " + condition[1:]
        condition = condition.replace("root.owner", SELECTED + ".owner")
        # Conditional localization runs on the leader; the outer card runs on the country event.
        leader_scope = "This" if condition else "rb_le_selected_leader"
        multiplier = members.pop("mult", "")
        fallback = members.pop("trigger_false_key_override", "")
        active_key = members.pop("trigger_true_key_override", "")
        show_false = members.pop("show_if_trigger_false", "no") == "yes"
        fix = members.pop("fix_key", "")
        if fix:
            assert fix == "per_golden_generation_councilor" and members.pop("should_mult_desc") == "no"
            fallback = "rb_le_tip_other_councilors"
        custom = members.pop("custom_tooltip", "").strip('"')
        only_custom = members.pop("show_only_custom_tooltip", "yes") == "yes"
        lines = []
        if custom in ("", "BLANK_STRING") or not only_custom:
            for key, raw in members.items():
                lines.append(self.modifier_name(key, leader_scope) + ": " + self.amount(key, raw, multiplier, prepare, leader_scope))
        if custom and custom != "BLANK_STRING":
            lines.append(self.leader_text(custom, leader_scope))
        if active_key:
            lines.append(self.reference(active_key))
        if not lines:
            return "", None
        heading = self.reference(HEADINGS[scope])
        text = r"\n\n" + heading + r"\n" + r"\n".join(lines)
        inactive = ""
        if show_false:
            assert fallback
            base_lines = [self.modifier_name(k, leader_scope) + ": " + self.amount(k, v, "", prepare, leader_scope)
                          for k, v in members.items()]
            inactive = r"\n\n" + heading + r"\n§L" + r"\n".join(base_lines) + r"§!\n" + self.reference(fallback)
        return self.conditional(condition, text, inactive), "" if inactive else condition

    def ruler_warning(self, definition):
        scopes = {k.removeprefix("triggered_") for k in definition}
        classes = render(*definition["leader_class"], self.game)
        if "army_modifier" in scopes:
            return "rb_le_tip_command_ruler" if "fleet_modifier" in scopes else "rb_le_tip_army_ruler"
        if "planet_modifier" in scopes:
            return "rb_le_tip_governor_ruler"
        if "fleet_modifier" in scopes or ("modifier" in scopes and classes == "{ commander }"):
            return "rb_le_tip_fleet_ruler"
        if classes == "{ scientist }" and ("modifier" in scopes or "custom_tooltip_with_modifiers" in scopes):
            return "rb_le_tip_science_ruler"
        if "self_modifier" in scopes:
            return "rb_le_tip_personal_ruler"
        return "job_traits_on_ruler_warning"

    def add(self, key, definition, title, grant):
        stack = layers(definition, self.game)
        rank = next((n[-1] for n, _, _ in stack if n.startswith("GFX_trait_tier_")), None)
        if rank and key not in self.parents and not re.search(r" (I|II|III)$", self.loc.get(key, "")):
            title += " " + {"1": "I", "2": "II", "3": "III"}[rank]
        ancestor = key
        while ancestor + "_desc" not in self.loc:
            ancestor = self.parents[ancestor]
        desc_key = ancestor + "_desc"
        if desc_key == "leader_trait_disorganized_desc":
            desc_key = "rb_le_tip_disorganized_desc"
        card = ["§Y" + title + "§!", r"\n" + self.leader_text(desc_key)]
        prepare, on_grant, conditions = {}, [], []
        for field, value, env in leader_trait_fields(self.game)[key]:
            scope = field.removeprefix("triggered_")
            if scope in HEADINGS:
                members = {k: render(v, p, self.game) for k, v, p in fields(value, env, self.game)}
                text, active = self.modifier_group(scope, members, prepare)
                card.append(text)
                if active is not None:
                    conditions.append(active)
            elif field in ("custom_tooltip", "custom_tooltip_with_modifiers"):
                card.append(r"\n\n" + self.leader_text(render(value, env, self.game).strip('"')))
                conditions.append("")
            elif field == "immortal_leaders" and value.text == "yes":
                card.append(r"\n\n" + self.reference("TRAIT_IMMORTAL_LEADERS"))
                conditions.append("")
            elif field == "ftl_inhibitor" and value.text == "yes":
                card.append(r"\n\n" + self.reference("leader_trait_ftl_inhibitor"))
            elif field == "triggered_desc":
                data = {k: render(v, p, self.game) for k, v, p in fields(value, env, self.game)}
                condition = data.get("trigger", "")
                text = self.leader_text(data["text"], "This" if condition else "rb_le_selected_leader")
                card.append(self.conditional(condition, r"\n\n" + text))
            elif field == "on_gained_effect":
                on_grant.append(render(value, env, self.game)[2:-2])
        if key == "trait_leader_second_chanced":
            card.append(r"\n\n" + self.reference("rb_le_tip_spare_organs"))
        personal_note = {
            "leader_trait_nomadic_revenant": "rb_le_tip_oath",
            "leader_trait_nomadic_naturalist": "rb_le_tip_deep_scan",
            "leader_trait_nomadic_champion": "rb_le_tip_trophies",
            "leader_trait_amnesiac": "rb_le_tip_memories",
        }.get(key)
        if personal_note:
            card.append(r"\n\n" + self.reference(personal_note))
        if conditions and all(conditions):
            unmatched = " ".join("AND = " + c for c in dict.fromkeys(conditions))
            card.append(self.conditional("{ NOR = { " + unmatched + " } }", r"\n\n" + self.reference("rb_le_tip_no_active")))
        for icon, _, condition in stack:
            if icon != "GFX_trait_disabled":
                continue
            if "is_councilor = no" in condition:
                warning = "rb_le_tip_council"
            else:
                assert condition == "{ is_ruler = yes }", condition
                warning = self.ruler_warning(definition)
            card.append(self.conditional(condition, r"\n\n" + self.reference(warning)))
        loc_key = "rb_le_tip_" + key
        self.shared[loc_key] = "".join(card)
        if grant:
            self.effects.append(block("rb_le_preview_" + key, ["custom_tooltip = " + loc_key, *on_grant]))
        removal = ["$" + loc_key + "$", r"\n\n$rb_le_remove_result$"]
        for effect in on_grant:
            if "add_age =" in effect:
                note = "rb_le_remove_age_job"
            elif "change_background_job =" in effect:
                note = "rb_le_remove_job"
            elif "id = timeline.50" in effect:
                note = "rb_le_remove_history"
            elif "id = astral_rift.1960" in effect:
                note = "rb_le_remove_delayed"
            else:
                raise ValueError(f"Unclassified one-time effect for {key}: {effect}")
            removal.append(r"\n" + self.reference(note))
        self.shared["rb_le_remove_tip_" + key] = "".join(removal)
        if not prepare:
            return None
        effect = "rb_le_prepare_tip_" + key
        self.effects.append(block(effect, [step for name, spec in prepare.items()
                                           for step in self.prepare_amount(name, spec)]))
        return effect

    def finish(self):
        self.effects.append(block("rb_le_clear_trait_tip_values",
                                  ["clear_variable = " + name for name in self.dynamic.values()]))

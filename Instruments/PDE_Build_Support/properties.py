"""Render approved descriptions from the symbolic parser tree."""
from decimal import Decimal

def formatter(keys, global_values, local_values, orbital, external, translations, terms):

    def phrase(text):
        return translations[text] if translations else text

    def scalar(node, key):
        return next((item.v for item in node.children if item.k == key), None)

    def ref(k):
        if k not in keys:
            raise KeyError(k)
        return '$' + k + '$'

    def label(k, v):
        if k in ('has_origin', 'has_trait', 'has_district', 'is_planet_class', 'has_technology', 'has_modifier', 'has_civic', 'has_tradition', 'has_ascension_perk'):
            return ref(v)
        if k in ('has_country_flag', 'has_carrier_flag'):
            for tag, term in [('foundry', 'foundry_jobs_bonus_workforce_mult'), ('bureaucrat', 'bureaucrat_jobs_bonus_workforce_mult'), ('researcher', 'researcher_jobs_bonus_workforce_mult'), ('worker', 'mod_pop_cat_worker_bonus_workforce_mult')]:
                if v == 'cosmic_dawn_tunnel_' + tag + '_flag':
                    return phrase('Tunnel specialization — ') + ref(term)
            return phrase(terms['flags'][v])
        if k.startswith('arc_furnace_overclock_'):
            return ref('overclock_arc_furnace_3_' + k.removeprefix('arc_furnace_overclock_'))
        if k == 'is_gestalt' and v == 'no':
            return phrase('Non-gestalt empire')
        s = phrase(terms['text'][k]) if k in terms['text'] else ref(terms['aliases'][k])
        if v == 'no':
            s = neg(s)
        return s

    def neg(s):
        return phrase('Without «') + s + '»'

    def condition(n):
        if n is None:
            return ''
        if n.k in ('potential', 'trigger', 'owner', 'owner.owner_main_species', 'owner_species', 'planet', 'fleet.solar_system', 'AND', 'OR', 'NOT', 'NOR', 'any_owned_pop_group'):
            subs = [condition(c) for c in n.children if c.k not in ('always', 'exists')]
            if not subs:
                return phrase('Owned colony') if any((c.k == 'exists' for c in n.children)) else ''
            if n.k == 'any_owned_pop_group':
                return phrase('Empire has pops with ') + subs[0]
            conj = phrase(' or ') if n.k in ('OR', 'NOR') else phrase(' and ')
            s = conj.join(subs)
            if len(subs) > 1 and n.k in ('NOT', 'NOR', 'OR'):
                s = '(' + s + ')'
            return neg(s) if n.k in ('NOT', 'NOR') else s
        return label(n.k, n.v)

    def number(x):
        return format(Decimal(x).normalize(), 'f')

    def val(raw, key, stat='', scale=Decimal(1)):
        pct = stat.endswith('_mult') or stat in {'habitability_floor_add', 'habitability_ceil_add', 'pop_environment_tolerance', 'pop_happiness', 'pop_citizen_happiness', 'biological_pop_happiness', 'planet_orbital_bombardment_damage', 'science_ship_survey_speed', 'ship_weapon_damage', 'pop_government_ethic_attraction'}
        constants = local_values[key]
        numeric = constants.get(raw, global_values.get(raw, raw))
        actual = Decimal(numeric) * scale * (100 if pct else 1)
        if raw in global_values and raw not in constants and (not pct):
            digits = max(0, -Decimal(numeric).normalize().as_tuple().exponent)
            result = '$' + raw + '|' + str(digits) + '$'
            return ('+' if actual > 0 else '') + result + (' × ' + number(scale) if scale != 1 else '')
        return ('+' if actual > 0 else '') + number(actual) + ('%' if pct else '')

    def statref(k):
        for candidate in ('mod_' + k, 'MOD_' + k.upper(), k, {'science_ship_survey_speed': 'MOD_SHIP_SCIENCE_SURVEY_SPEED'}.get(k)):
            if candidate in keys:
                return ref(candidate)
        raise ValueError(k)

    def resref(k):
        alias = {'physics_research': 'physics', 'society_research': 'society', 'engineering_research': 'engineering', 'consumer_goods': 'consumer_goods', 'sr_zro': 'zro', 'sr_dark_matter': 'dark_matter', 'sr_living_metal': 'living_metal'}
        name = 'r_' + alias.get(k, k)
        return ref(name) if name in keys else '£' + k + '£ ' + ref(k)

    def render(key, nodes):
        sections = []
        extra = []

        def section(head, entries, supplement):
            out = ('§Y' + head + '§! — ' if head else '') + ' · '.join(entries)
            sections.append(out)
            if supplement:
                extra.append(out)
        for n in nodes:
            if n.k == 'custom_tooltip':
                section('', [ref(n.v)], True)
            elif n.k == 'resources':
                for x in n.children:
                    if x.k not in ('produces', 'upkeep'):
                        continue
                    cond = condition(next((q for q in x.children if q.k == 'trigger'), None))
                    head = phrase('Monthly output') if x.k == 'produces' else phrase('Monthly upkeep')
                    if cond:
                        head += ' (' + cond + ')'
                    section(head, [resref(q.k) + ' ' + val(q.v, key) for q in x.children if q.k != 'trigger'], bool(cond) or key in orbital)
            else:
                head = condition(next((q for q in n.children if q.k == 'potential'), None))
                if n.k == 'country_modifier':
                    head = phrase('Empire')
                if n.k == 'habitat_modifier':
                    head = phrase('System habitat')
                scale = scalar(n, 'mult')
                factor = Decimal(1)
                if scale:
                    if scale == '0.5':
                        factor = Decimal(scale)
                    else:
                        head = ', '.join(filter(None, [head, phrase(terms['scales'][scale])]))
                props = []
                for x in n.children:
                    if x.k in ('potential', 'mult'):
                        continue
                    for q in x.children if x.k == 'modifier' else [x]:
                        if q.k == 'fake_pop_growth_mod':
                            continue
                        props.append(statref(q.k) + ' ' + val(q.v, key, q.k, factor))
                if props:
                    section(head, props, bool(head))
        for note in external.get(key, []):
            section('', [phrase(note)], True)
        if not sections:
            section('', [phrase('This feature has no direct monthly output or persistent modifier.')], True)
        return (sections, extra)
    return render

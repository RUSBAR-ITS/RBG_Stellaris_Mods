"""Bind station orders to saved equipment positions, native slots and exact designs."""

from dictionary import NS
from editor_bindings import ACCOUNTS, shared_template
from menu_bindings import COSTS, FAMILIES
from registry_bindings import RESOURCES, SLOTS

POSITIONS = range(1, 78)


def branch(i):
    return "if" if i == 1 else "else_if"


def trigger_bindings():
    yield shared_template("order_stock")
    for x in COSTS:
        yield f"""    custom_tooltip = {{
        fail_text = {NS}short_{x}
        success_text = none
        OR = {{
            check_variable = {{ which = {NS}q$N$_net_{x} value = 0 }}
            owner = {{ resource_stockpile_compare = {{ resource = {x} value >= prev.{NS}q$N$_net_{x} }} }}
        }}
    }}"""
    yield "}\n"
    yield shared_template("same_amounts")
    yield f"""    is_variable_set = {NS}q$N$_days
    check_variable = {{ which = {NS}q$N$_days value > 0 }}
    check_variable_arithmetic = {{ which = value:{NS}total_days|Z|q$N$| value = {NS}q$N$_days }}
    check_variable_arithmetic = {{ which = value:{NS}order_work|N|$N$| value = {NS}q$N$_work }}
    {NS}same_adjustment = {{ FIELD = {NS}q$N$_speed MOD = {NS}speed_$ID$ }}"""
    for x in COSTS:
        field = NS+"q$N$_net_"+x
        yield f"""    {NS}same_adjustment = {{ FIELD = {field} MOD = {NS}cost_$ID$_{x} }}
    check_variable = {{ which = {field} value >= 0 }}
    check_variable_arithmetic = {{ which = value:{NS}order_total_{x}|N|$N$| value = {field} }}"""
    yield "}\n"


def amounts():
    for x in COSTS:
        yield f"{NS}order_total_{x} = {{\n    base = 0"
        for kind, columns in ACCOUNTS.items():
            if x in columns:
                yield f"    add = {NS}q$N$_{kind}_net_{x}"
        if x in RESOURCES:
            for account in ("unit", "cannon"):
                yield f"    add = {NS}q$N$_{account}_net_{x}"
        yield "}\n"
    yield f"{NS}order_work = {{\n    base = 0"
    for kind in (*ACCOUNTS, "unit", "cannon"):
        yield f"    add = {NS}q$N$_{kind}_work"
    yield "}\n"


def collect(items):
    # Validate the complete permutation before the first native write.
    yield shared_template("collect_job")
    yield f"    set_variable = {{ which = {NS}job_count value = 0 }}"
    for code, row in items.items():
        yield f"""    if = {{
        limit = {{ owner = {{ is_variable_set = {NS}s$N$_pos{code} }} }}
        set_variable = {{ which = {NS}job_position value = owner.{NS}s$N$_pos{code} }}
        set_variable = {{ which = {NS}job_due{code} value = {NS}q$N$_due{code} }}
        set_variable = {{ which = {NS}job_goal{code} value = owner.{NS}s$N$_qty{code} }}
        {NS}place_group = {{ CODE = {code} }}"""
        if row["empire_limit"] == "1":
            yield f"""        if = {{
            limit = {{ check_variable = {{ which = {NS}job_due{code} value > 0 }} {row['local']} = no }}
            set_variable = {{ which = {NS}job_due{code} value = 0 }}
            set_variable = {{ which = {NS}job_skipped value = 1 }}
        }}"""
        yield "    }"
    yield "}\n"
    yield shared_template("place_group")
    for i in POSITIONS:
        yield f"""    {branch(i)} = {{
        limit = {{
            check_variable = {{ which = {NS}job_position value = {i} }}
            NOT = {{ is_variable_set = {NS}job_gear{i} }}
        }}
        set_variable = {{ which = {NS}job_gear{i} value = $CODE$ }}
        change_variable = {{ which = {NS}job_count value = 1 }}
    }}"""
    yield f"    else = {{ set_variable = {{ which = {NS}job_failed value = 1 }} }}\n}}\n"


def equipment_installation(items):
    for kind in ACCOUNTS:
        yield shared_template("write_"+kind)
        for i in range(1, 301):
            yield f"""    {branch(i)} = {{
        limit = {{ check_variable = {{ which = {NS}job_{kind} value = {i} }} }}
        set_starbase_{kind} = {{ slot = {i} {kind} = $TYPE$ }}
    }}"""
        yield f"    else = {{ set_variable = {{ which = {NS}job_failed value = 1 }} }}\n}}\n"
    yield shared_template("apply_gear")
    for kind in ACCOUNTS:
        yield f"    set_variable = {{ which = {NS}job_{kind} value = value:{NS}installed|KIND|{kind}| }}"
    yield f"""    set_variable = {{ which = {NS}job_index value = 0 }}
    while = {{
        limit = {{ check_variable = {{ which = {NS}job_index value < {NS}job_count }} }}
        change_variable = {{ which = {NS}job_index value = 1 }}"""
    for i in POSITIONS:
        yield f"""        {branch(i)} = {{
            limit = {{ check_variable = {{ which = {NS}job_index value = {i} }} }}
            set_variable = {{ which = {NS}job_code value = {NS}job_gear{i} }}
        }}"""
    for i, (code, row) in enumerate(items.items(), 1):
        kind, key = row["kind"], row["key"]
        yield f"""        {branch(i)} = {{
            limit = {{ check_variable = {{ which = {NS}job_code value = {code} }} }}
            if = {{
                limit = {{ check_variable = {{ which = {NS}job_due{code} value > 0 }} }}
                while = {{
                    count = {NS}job_due{code}
                    change_variable = {{ which = {NS}job_{kind} value = 1 }}
                    {NS}write_{kind} = {{ TYPE = {key} }}
                }}
            }}
        }}"""
    yield "    }\n}\n"
    yield shared_template("check_gear")
    for code, row in items.items():
        count = f"value:{NS}have|KIND|{row['kind']}|KEY|{row['key']}|"
        yield f"""    if = {{
        limit = {{ is_variable_set = {NS}job_due{code} }}
        if = {{
            limit = {{
                check_variable = {{ which = {NS}job_due{code} value > 0 }}
                check_variable_arithmetic = {{ which = {count} value < {NS}job_goal{code} }}
            }}
            set_variable = {{ which = {NS}job_failed value = 1 }}
            log = "RBG_SSM_4K_REF equipment shortfall {row['key']}"
        }}
    }}"""
    yield "}\n"


def defenses():
    yield shared_template("deliver_defense")
    for j in SLOTS:
        yield f"""    if = {{
        limit = {{ check_variable = {{ which = {NS}q$N$_arms value >= {j} }} }}
        if = {{
            limit = {{ check_variable = {{ which = {NS}q$N$_due_d{j} value > 0 }} }}
            set_variable = {{ which = {NS}job_key value = {NS}q$N$_key{j} }}
            set_variable = {{ which = {NS}job_due value = {NS}q$N$_due_d{j} }}
            set_variable = {{ which = {NS}job_goal value = {NS}q$N$_goal{j} }}
            {NS}spawn_defense = yes
        }}
    }}"""
    yield "}\n"
    yield shared_template("spawn_defense")
    for r in SLOTS:
        link = NS+f"r{r}_design"
        yield f"""    {branch(r)} = {{
        limit = {{ check_variable = {{ which = {NS}job_key value = {r} }} }}
        while = {{
            count = {NS}job_due
            fleet = {{
                create_ship = {{ name = random design = event_target:{link}@owner graphical_culture = owner }}
            }}
        }}
        if = {{
            limit = {{
                check_variable_arithmetic = {{
                    which = fleet.value:{NS}defense_have|REF|{link}@prev.owner|
                    value < {NS}job_goal
                }}
            }}
            set_variable = {{ which = {NS}job_failed value = 1 }}
            log = "RBG_SSM_4K_REF defense shortfall R{r}"
        }}
    }}"""
    yield f"    else = {{ set_variable = {{ which = {NS}job_failed value = 1 }} }}\n}}\n"


def completion():
    yield f"""namespace = {NS[:-1]}

ship_event = {{
    id = {NS[:-1]}.3
    hide_window = yes
    is_triggered_only = yes
    trigger = {{
        NOT = {{ has_ship_flag = {NS}processed }}
        OR = {{"""
    for n in SLOTS:
        yield f"            is_ship_size = {NS}template_{n:02}"
    yield "        }\n    }\n    immediate = {"
    for n in SLOTS:
        family = (n-1)//10
        yield f"""        {branch(n)} = {{
            limit = {{ is_ship_size = {NS}template_{n:02} }}
            {NS}finish = {{
                N = {n} FAMILY = {NS}menu_{FAMILIES[family]} MAX = {(77,63,18)[family]}
                GEAR = {NS}same_equipment_s{n}
            }}
        }}"""
    yield "    }\n}"


def order_bindings(items):
    effects = (*collect(items), *equipment_installation(items), *defenses())
    for folder, lines in (("common/scripted_effects", effects), ("common/scripted_triggers", trigger_bindings()),
                          ("common/script_values", amounts()), ("events", completion())):
        yield f"{folder}/{NS}order_bindings.txt", "\n".join(lines)

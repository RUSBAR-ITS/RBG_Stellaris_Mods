"""Literal addresses for a single defense price panel and the preview accounts."""

from dictionary import NS
from editor_bindings import shared_template, accounts
from registry_bindings import RESOURCES


def price_bindings():
    lines = []

    def batch(key, entries):
        lines.append(shared_template(key))
        lines.extend("\t" + NS + entry for entry in entries)
        lines.append("}")

    # Dispatch once by H. Never expand the resource vector per catalog/row button.
    for action, field in (("read", "ui_expected"), ("write", "ui_price")):
        lines.append(shared_template("panel_"+action))
        for h in range(1, 61):
            head = "if" if h == 1 else "else_if"
            lines.append(f"\t{head} = {{ limit = {{ check_variable = {{ which = {NS}{field} value = {h} }} }}"
                         f" {NS}{action}_panel = {{ H = {h} }} }}")
        lines.append("}")
        batch(action+"_columns", (f"{action}_column = {{ H = $H$ U = {u} }}" for u in RESOURCES))
    batch("step_columns", (f"step_column = {{ I = {i} U = {u} }}" for i, u in enumerate(RESOURCES, 1)))
    batch("charge_defense", (f"charge_item = {{ H = $H$ A = $A$ U = {u} }}" for u in RESOURCES))
    batch("reset_bill", (f"reset_item = {{ U = {u} }}" for u in RESOURCES))
    batch("finish_bill", ["bill_time = { A = unit B = 1 DAYS = 60 }",
                          "bill_time = { A = cannon B = 8 DAYS = 480 }",
                          *(f"bill_item = {{ U = {u} }}" for u in RESOURCES),
                          "bill_result = yes"])
    # The equipment pass runs independently. Preserve its subtotals so repeated
    # defense edits never add another copy of the preceding defense quote.
    gear = dict.fromkeys(u for _, u in accounts())
    lines.append(shared_template("gear_bill"))
    for field in ("ok", "reason", "work", "days", "base_days",
                  *(stage+"_"+u for stage in ("base", "net") for u in gear)):
        lines.append(f"\tset_variable = {{ which = {NS}v_gear_{field} value = {NS}v_{field} }}")
    for u in RESOURCES:
        if u not in gear:
            for stage in ("base", "net"):
                for prefix in ("v_", "v_gear_"):
                    lines.append(f"\tset_variable = {{ which = {NS}{prefix}{stage}_{u} value = 0 }}")
    lines.extend([f"\tset_variable = {{ which = {NS}v_priced value = 1 }}", "}"])
    yield f"common/scripted_effects/{NS}price_bindings.txt", "\n".join(lines)


def price_controls(bind, define, label, match, ref, sprites):
    active = NS+"price_active = yes"
    change = NS+"price_writable = yes"
    bind("price_panel", active, tip=NS+"price_tip")
    bind("price_lost", active, tip=NS+"status_lost", invert=True)
    define("price_status", [("is_variable_set = "+NS+"ui_price_busy", NS+"price_locked"),
                            (NS+"unlocked = no", NS+"status_locked"),
                            (NS+"same_revision = no", NS+"status_stale"),
                            ("is_variable_set = "+NS+"ui_damaged", NS+"status_damaged"),
                            ("always = yes", NS+"price_hint")])
    textures = {"minerals":"mineral_market", "sr_dark_matter":"dark_matter"}
    for i, u in enumerate(RESOURCES, 1):
        key = "price_"+u
        icon = "£"+NS+key+"£"
        path = "gfx/interface/icons/resources/"+textures.get(u, u)+"_large.dds"
        sprites.append(f'\tspriteType = {{ name = "GFX_text_{NS}{key}" texturefile = "{path}" }}')
        selected = match("ui_resource", i)
        define(key+"_icon", [(selected, label(key+"_active", "§H»  §!"+icon+"§H  «§!")),
                             ("always = yes", label(key+"_plain", icon))])
        value = ref("ui_price_value_"+u)
        define(key+"_amount", [(selected, label(key+"_selected", "§Y"+value+"§!")),
                               ("always = yes", label(key+"_value", value))])
        bind(key, active, active, u, f"set_variable = {{ which = {NS}ui_resource value = {i} }}")
    for step in (-1, -10, -100, -1000, 0, 1, 10, 100, 1000):
        key = "price_zero" if not step else "price_"+("minus" if step < 0 else "plus")+str(abs(step))
        label(key+"_text", f"{step:+}" if step else "0")
        bind(key, active, change, NS+"price_tip",
             f"set_variable = {{ which = {NS}ui_price_step value = {step} }} "
             f"{NS}step_columns = yes {NS}panel_write = yes "
             f"inline_script = {NS}commands/defense_post")

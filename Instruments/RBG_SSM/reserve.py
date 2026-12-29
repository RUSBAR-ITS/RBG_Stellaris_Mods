"""Track outstanding orders independently for each empire template."""
from shutil import copyfile

from records import assign, branch, check
from orders import HEADER, PREFIX, block, compare, define, val
from sources import HERE

LIMIT = 1000000
SLOTS = (1, 2)
RESOURCE = PREFIX+"reserve_"
ACCOUNT = RESOURCE+"issued"
PAYER = "event_target:"+PREFIX+"payer_"


def full(n):
    return f"resource_stockpile_compare = {{ resource = {RESOURCE}{n} value >= {LIMIT} }}"


def expand_labels(text):
    """Reuse the translated reserve label and the existing template name keys."""
    from families import slots
    label, = (line for line in text.splitlines() if line.startswith(" "+RESOURCE+"1:"))
    lines = [text.rstrip()]
    for n in slots(0):
        if n not in SLOTS:
            lines.append(label.replace(RESOURCE+"1:", RESOURCE+str(n)+":")
                         .replace("template_01$", f"template_{n:02}$"))
            lines.append(f' {RESOURCE}{n}_desc: "${RESOURCE}1_desc$"')
    return "\n".join(lines)


def audit(n):
    # Scripted effects expand brackets before the runtime log substitutions.
    return [assign("4k_log_slot", n), assign("4k_balance", val("stock")+f"|RESOURCE|{RESOURCE}{n}|"),
            fr'log = "RBG_SSM_4K reserve: slot=\\[This.rbg_ssm_4k_log_slot] balance=\\[This.rbg_ssm_4k_balance] initial={LIMIT} owner=\\[This.GetName]"',
            "clear_variable = "+PREFIX+"log_slot",
            "clear_variable = "+PREFIX+"balance"]


def icons(out, write, slots):
    source = HERE / "templates/reserve"
    root = out / "gfx/interface/icons"
    resources = root / "resources"
    modifiers = root / "modifiers"
    for directory in (resources, modifiers):
        directory.mkdir(parents=True, exist_ok=True)
    sprites = []
    for slot in slots:
        name = RESOURCE + str(slot)
        for suffix, variant in (("", "color"), ("_grey", "grey"), ("_large", "large")):
            texture = resources / f"{name}{suffix}.dds"
            copyfile(source / f"{variant}.dds", texture)
            # The native price list and inline text use different lookups.
            prefixes = ("resource_",) if suffix == "_large" else ("resource_", "text_resource_", "text_")
            for prefix in prefixes:
                key = f"GFX_{prefix}{name}{suffix}"
                path = texture.relative_to(out).as_posix()
                sprites.append(f'\tspriteType = {{ name = "{key}" textureFile = "{path}" }}')
        # The engine looks up each generated modifier by its literal DDS path.
        paths = [f"mod_resource_{name}_mult", f"mod_{name}_logistics_mult"]
        paths.extend(f"mod_{name}_{kind}_{op}" for kind in ("cost", "produces", "upkeep")
                     for op in ("add", "mult"))
        for key in paths:
            copyfile(source / "modifier.dds", modifiers / f"{key}.dds")
    write("interface/rbg_ssm_4k_reserve.gfx", "spriteTypes = {\n" + "\n".join(sprites) + "\n}\n")


def generate(out, write, stations=False):
    import families
    slots = families.IDS if stations else SLOTS
    icons(out, write, slots)
    resources, guards, log = [], [], []
    # Keep the three original grants separate from the new template numbers.
    grants = {kind: [] for kind in families.KINDS}
    grants["additional"] = []
    for n in slots:
        resources.append(block(RESOURCE+str(n), [
            "category = other", "tradable = no", "tradable_in_market = { always = no }",
            "visibility_prerequisite = { always = no }", "fixed_max_amount = yes", f"max = {LIMIT}"]))
        pool = families.KINDS[families.bank(n)] if families.number(n) in SLOTS else "additional"
        grants[pool].append(f"set_resource = {{ resource = {RESOURCE}{n} value = {LIMIT} }}")
        current = check("slot", "=", families.number(n))
        if stations:
            current = families.active(families.bank(n))+" "+current
        guards.append(block("OR", [("NAND" if stations else "NOT")+" = { "+current+" }", full(n)]))
        log.extend(audit(n))
    issue = grants.pop("starbase")
    if stations:
        # Never top up a pool with a paid order. Each allocation has its own issuance flag.
        extra = []
        for suffix, allocation in grants.items():
            flag = ACCOUNT+"_"+suffix
            extra.append(block("if", [block("limit", ["NOT = { has_country_flag = "+flag+" }"]),
                                      *allocation, "set_country_flag = "+flag]))
        log = extra+log
    issue.append("set_country_flag = "+ACCOUNT)
    init = define("reserve_init", [
        block("if", [block("limit", ["NOT = { has_country_flag = "+ACCOUNT+" }"]), *issue]), *log])
    # Check the actual stock at each entry point, including a previously opened draft.
    unlocked = define("unlocked", guards)
    writable = define("writable", [block("custom_tooltip", [
        "fail_text = "+PREFIX+"locked_tip", "success_text = none", PREFIX+"unlocked = yes"])])
    # Bind the payer to the quoted base, independent of subsequent changes of owner.
    give_back = define("return_reserve", [
        block("if", [block("limit", ["has_country_flag = "+ACCOUNT, "NOT = { "+full("$SLOT$")+" }"]),
                     "add_resource = { "+RESOURCE+"$SLOT$ = 1 }"]),
        *audit("$SLOT$")])
    queued = define("queue_delta", ["base = 0", "add = "+val("df_fraction"),
                    "mult = "+val("df_limit"), "subtract = fleet."+val("df_used")])
    for folder, rows in (("strategic_resources", resources), ("scripted_effects", [init, give_back, finish()]),
                         ("scripted_triggers", [unlocked, writable]), ("script_values", [queued])):
        write("common/"+folder+"/rbg_ssm_4k_reserve.txt", HEADER+"\n\n".join(rows)+"\n")


def preserve(n, steps):
    # An empire balance alone says nothing about an unoccupied second base.
    target = PAYER+str(n)+"@this"
    frozen = ["is_variable_set = "+PREFIX+f"q{n}_days", "exists = "+target,
              block(target, ["NOT = { "+full(n)+" }"]), compare(val("queue_delta"), ">=", 0.5)]
    bind = block("owner?", ["save_global_event_target_as = "+PREFIX+f"payer_{n}@prev"])
    return block("if", [block("limit", [block("NAND", frozen)]), bind, *steps])


def finish():
    # This is a ship scope. The processed flag is already set. Refuse delivery
    # to a different owner, and only credit the country bound at quotation.
    target = PAYER+"$SLOT$@this"
    debit = PREFIX+"return_reserve = { SLOT = $SLOT$ }"
    valid = ["exists = owner", "exists = fleet.starbase",
             block("fleet.starbase", ["is_owned_by = root.owner", "exists = "+target,
                                     block(target, ["is_same_value = root.owner"])])]
    reject = ['log = "RBG_SSM_4K: record $SLOT$ rejected, missing base or owner mismatch"',
              branch("exists = owner exists = root.solar_system", PREFIX+"report = { REASON = station }")]
    return define("finish_reserved", [
        "set_ship_flag = "+PREFIX+"processed",
        block("if", [block("limit", valid), "fleet.starbase = { "+PREFIX+"install = { SLOT = $SLOT$ } }"]),
        block("else", reject),
        block("if", [block("limit", ["exists = fleet.starbase"]),
                     block("fleet.starbase", [block("if", [block("limit", ["exists = "+target]),
                                                          block(target, [debit])]),
                       'else = { log = "RBG_SSM_4K reserve: missing payer for $SLOT$" }'])]),
        block("else_if", [block("limit", ["exists = owner", "owner = { has_country_flag = "+ACCOUNT+" }"]),
                          block("owner", [debit])]),
        "delete_ship = { target = root kill_leader = no }"])


def protect(rel, contents):
    if rel == "common/scripted_effects/rbg_ssm_editor.txt":
        contents = contents.replace("rbg_ssm_start = {\n\toptimize_memory",
                    "rbg_ssm_start = {\n\toptimize_memory\n\trbg_ssm_4k_reserve_init = yes")
        head, tail = contents.split("rbg_ssm_commit = {\n\toptimize_memory\n")
        body, tail = tail.split("\n}", 1)
        protected = block("if", ["limit = { rbg_ssm_4k_unlocked = yes }", body])
        return head+"rbg_ssm_commit = {\n\toptimize_memory\n\t"+protected.replace("\n", "\n\t")+"\n}"+tail
    if rel == "events/rbg_ssm_4k_editor.txt":
        return contents.replace("rbg_ssm_editable = yes", "rbg_ssm_editable = yes rbg_ssm_4k_writable = yes")
    return contents

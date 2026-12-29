"""4K equipment lists. Bind compact row indices to country draft variables."""
from contextlib import contextmanager

from records import assign, check
from equipment import gear_resources

P = "rbg_ssm_"
EDIT = P+"editable = yes NOT = { has_country_flag = rbg_ssm_4k_df_tab }"
SMALL = "font_text_14"
TILE = "GFX_tiles_frame"
# Logical units at 1.8x give 112 px for the 104 px texture and a 117 px row pitch.
ICON = 62
ROW = 65
GROUP_HEIGHT = 5 * ROW


@contextmanager
def scroll(e, key, x, y, w, h):
    start = len(e.gui)
    yield
    rows = "\n".join(e.gui[start:]).replace("\n", "\n\t")
    e.gui[start:] = [f'''containerWindowType = {{
    name = "{P}{key}"
    position = {{ x = {e.px(x)} y = {e.px(y)} }}
    size = {{ width = {e.px(w)} height = {e.px(h)} }}
    background = {{ name = "{P}{key}_back" spriteType = "GFX_invisible" }}
    clipping = yes
    verticalScrollbar = "right_vertical_slider_thick"
    autohide_scrollbars = yes
    scroll_wheel_factor = 16
    smooth_scrolling = yes
    {rows}
}}''']


def ref(key):
    return f"[event_target:rbg_ssm_4k_focus.Owner.{P}{key}]"


def add_guard(field):
    return f"rbg_ssm_4k_can_add = {{ FIELD = {field} }}"


def assets(e, items, write):
    # Use text sprites to swap native textures without a button for every row/design pair.
    sprites = []
    for d in items:
        for j, (name, _, texture, _) in enumerate(d.variants):
            alias = f"rbg_ssm_4k_icon_{d.code}_{j}"
            sprites.append(f'spriteType = {{ name = "GFX_text_{alias}" texturefile = "{texture}" }}')
            e.dynamic(f"icon_{d.code}_{j}", f"£{alias}£")
        for mode in ("name", "icon"):
            def key(j):
                return d.variants[j][0] if mode == "name" else P+f"icon_{d.code}_{j}"
            if len(d.variants) > 1:
                e.define(f"{mode}_variant{d.code}", [(check(f"d_known{d.code}", "=", 1), key(0))], key(1))
                e.dynamic(f"{mode}_of_{d.code}", ref(f"{mode}_variant{d.code}"))
    write("interface/rbg_ssm_4k_icons.gfx", "spriteTypes = {\n\t"+"\n\t".join(sprites)+"\n}\n")


def bind(e, key, var, items):
    keys = {}
    for mode in ("name", "icon"):
        name = key+"_"+mode
        pairs = []
        for d in items:
            target = d.variants[0][0] if mode == "name" else P+f"icon_{d.code}_0"
            if len(d.variants) > 1:
                target = P+f"{mode}_of_{d.code}"
            pairs.append((check(var, "=", d.code), target))
        e.define(name, pairs)
        keys[mode] = e.dynamic(name+"_text", ref(name))
    return keys


def row_limits(e, items):
    """Filtering preserves category order. Draft rows can be reordered freely."""
    positions, lengths = {}, {}
    groups = e.catalogs_by_type.values() if e.stations else (items,)
    for group in groups:
        counts = {"module": 0, "building": 0}
        for d in sorted(group, key=lambda item: item.code):
            counts[d.kind] += 1
            positions[d.code] = max(positions.get(d.code, 0), counts[d.kind])
            lengths[d.code] = max(lengths.get(d.code, 0), len(group))
    return positions, lengths


def catalogs(e, items):
    import defense
    # Deep space citadels use the same two columns with an empty module catalogue.
    for side, k in enumerate(("module", "building")):
        x = 12 + 392*side
        defense.catalog_header(e, side)
        e.label(f"catalog_{side}", x, 81, 384, 294, "", EDIT, gfx=TILE)
        e.label(f"heading_{side}", x+9, 82, 366, 30, "STARBASE_"+k.upper()+"S", EDIT, left=True)
        choices = [d for d in items if d.kind == k]
        with scroll(e, "catalog_rows_"+str(side), x, 113, 380, 4*ROW):
            defense.catalog_rows(e, side)
            count = max(sum(d.kind == k for d in group) for group in e.catalogs_by_type.values()) if e.stations else len(choices)
            for j in range(1, count+1):
                field = f"d_{k}_id{j}"
                row = f"catalog_{k}_{j}"
                label = bind(e, row, field, [d for d in choices if e.catalog_limit[d.code] >= j])
                show = EDIT+" "+check(f"d_{k}_count", ">=", j)
                y = (j-1)*ROW
                e.label(row+"_sprite", 4, y+1, ICON, ICON, label["icon"], show, transparent=True)
                e.label(row+"_title", 70, y+1, 250, 62, label["name"], show,
                        font=SMALL, left=True, multiline=True, tip=label["name"])
                controls = dict(tip=label["name"])
                if k == "building":
                    selected = check(f"d_{k}_checked{j}", ">", 0)
                    controls["gfx"] = "GFX_tiles_frame_button"
                    e.button(row+"_remove", 325, y+16, 32, 32, P+"checked",
                             assign("d_code", P+field)+" rbg_ssm_decrement = yes", show+" "+selected, **controls)
                    show += " NOT = { "+selected+" }"
                e.button(row+"_add", 325, y+16, 32, 32, P+"plus" if k == "module" else "",
                         assign("d_code", P+field)+" rbg_ssm_append = yes", show, "rbg_ssm_room = yes",
                         guard=add_guard(field), **controls)


def composition(e, items):
    import defense
    show = EDIT
    if e.stations:
        import families
        e.label("deep_summary", 12, 382, 776, 32, P+"4k_deep_summary", EDIT+" "+families.active(2), gfx=TILE)
        show += " NOT = { "+families.active(2)+" }"
    e.label("summary", 12, 382, 776, 32, P+"summary_text", show, gfx=TILE)
    for name, x, width in (("index", 13, 34), ("component", 124, 250), ("slot", 378, 126),
                           ("quantity", 512, 123), ("order", 652, 105)):
        e.label("column_"+name, x, 416, width, 26, P+"head_"+name, EDIT, font=SMALL)
    labels = []
    with scroll(e, "groups", 12, 443, 776, GROUP_HEIGHT):
        defense.selected(e)
        for j in range(1, e.max_rows+1):
            key = f"v{j}_"
            y = (j-1)*ROW
            visible = EDIT+" "+check("d_n", ">=", j)
            repeated = visible+" "+check(f"d_repeat{j}", "=", 1)
            code = "rbg_ssm_d_r$ROW$"
            names = bind(e, f"row{j}", f"d_r{j}", [d for d in items if e.row_limit[d.code] >= j])
            e.label(key+"strip", 0, y, 752, ROW-1, "", visible, gfx=TILE, transparent=True)
            # Collect the label columns separately without reordering script definitions.
            start = len(e.gui)
            e.label(key+"index", 1, y+15, 34, 34, e.dynamic(key+"idx", str(j)), visible, transparent=True)
            e.label(key+"sprite", 40, y+1, ICON, ICON, names["icon"], visible, transparent=True)
            e.label(key+"name", 112, y+1, 250, 62, names["name"], visible, left=True,
                    font=SMALL, multiline=True, tip=names["name"])
            e.define(key+"kind", [(check(f"d_repeat{j}", "=", 1), P+"module")], "BUILDING")
            e.define(key+"range", [(check(f"d_total{j}", ">", 1),
                                    e.dynamic(key+"end", "–"+ref(f"d_stop{j}")))])
            pos = ref(key+"kind")+" "+ref(f"d_pos{j}")+ref(key+"range")
            e.label(key+"slot", 366, y+15, 126, 34, e.dynamic(key+"pos", pos), visible, font=SMALL,
                    transparent=True)
            labels.extend(e.gui[start:])
            del e.gui[start:]
            e.button(key+"minus", 500, y+15, 34, 34, P+"minus",
                     assign("d_code", code)+" rbg_ssm_decrement = yes", repeated, tip=P+"remove_last", row=j)
            e.label(key+"count", 537, y+15, 49, 34, e.dynamic(key+"total", "§G"+ref(f"d_total{j}")+"§!"),
                    repeated, transparent=True)
            e.button(key+"plus", 589, y+15, 34, 34, P+"plus",
                     assign("d_code", code)+" rbg_ssm_append = yes", repeated,
                     P+"room = yes "+check(f"d_available{j}", "=", 1), guard=add_guard("d_r$ROW$"), row=j)
            for name, delta, x, bound in (("up", -1, 640, "always = no" if j == 1 else "always = yes"),
                                          ("down", 1, 673, check("d_n", ">", j))):
                e.button(key+name, x, y+18, 28, 28, action=" ".join([
                    assign("d_pick", "$ROW$"), assign("d_delta", "$DELTA$"), "rbg_ssm_move = yes"]),
                         show=visible, allow=bound, gfx="GFX_button_"+name, scale=1, row=j, delta=delta)
            e.button(key+"delete", 711, y+15, 34, 34, P+"cross", assign("d_pick", "$ROW$")+" rbg_ssm_remove = yes",
                     visible, tip="REMOVE", row=j)
        # Only the outer list clips and scrolls. The label window must never add
        # more than one viewport of height when the composition is short.
        columns = "\n".join(labels).replace("\n", "\n\t")
        e.gui.append(f'''containerWindowType = {{
    name = "{P}group_labels"
    position = {{ x = 0 y = 0 }}
    size = {{ width = {e.px(496)} height = {e.px(GROUP_HEIGHT)} }}
    clipping = no
    {columns}
}}''')
    e.label("empty", 12, 573, 776, 65, P+"empty_text", EDIT+" "+check("d_n", "=", 0), transparent=True)


def preview(e, items):
    e.label("4k_preview_bg", 12, 774, 776, 167, "", EDIT, gfx=TILE)
    e.label("4k_columns", 410, 775, 160, 24, P+"4k_columns", EDIT, font=SMALL)
    for side, k in enumerate(("module", "building")):
        e.label("4k_write_"+k, 18+side*195, 775, 188, 24, P+"4k_range_"+k,
                EDIT+" "+check("d_add_"+k, ">", 0), font=SMALL, left=True)
    import defense
    with scroll(e, "preview_rows", 12, 800, 776, 136):
        defense.preview_rows(e)
        for j in range(1, e.max_rows+1):
            row = f"plan{j}"
            show = EDIT+" "+check("d_n", ">=", j)
            y = (j-1)*34
            title = P+f"row{j}_name_text"
            e.label(row+"_title", 6, y, 388, 33, title, show, left=True, multiline=True,
                    font=SMALL, tip=title)
            amounts = "   /   ".join("§"+color+ref(f"d_{v}{j}")+"§!" for color,v in
                                    (("Y","total"), ("W","have"), ("G","due")))
            e.label(row+"_counts", 398, y, 160, 33, e.dynamic(row+"_counts_text", amounts),
                    show, transparent=True, font=SMALL)
            # The compact reason fits in a row. The tooltip gives the full prerequisite.
            reasons = [(check(f"d_state{j}", "=", 1), P+"4k_present"),
                       (check(f"d_state{j}", "=", 4), P+"4k_pending")]
            if e.stations:
                from orders import RING_STATES
                reasons.extend((check(f"d_state{j}", "=", state), P+"4k_skip_"+reason)
                               for reason, state in RING_STATES.items())
            detail, hints = [], []
            for d in items:
                if j > e.row_limit[d.code]:
                    continue
                if d.empire_unique or d.name in SKIPS or d.name.startswith("voidlure_"):
                    reason = "empire" if d.empire_unique else SKIPS.get(d.name, "habitat")
                    if d.empire_unique:
                        hints.append((check(f"d_state{j}", "=", 2)+" "+check(f"d_r{j}", "=", d.code),
                                      P+"4k_empire_cap"))
                    reasons.append((check(f"d_state{j}", "=", 2)+" "+check(f"d_r{j}", "=", d.code),
                                    P+"4k_skip_"+reason))
                detail.append((check(f"d_r{j}", "=", d.code), P+f"4k_requires_{d.code}"))
            reasons.extend([(check(f"d_state{j}", "=", 3), P+"4k_blocked"),
                            (check(f"d_state{j}", "=", 2), P+"4k_skip_system")])
            e.define(row+"_detail", detail)
            e.define(row+"_status", reasons)
            e.define(row+"_info", [*hints, (check(f"d_state{j}", "=", 3), e.dynamic(row+"_why", ref(row+"_detail")))],
                     e.dynamic(row+"_tip", ref(row+"_status")))
            e.label(row+"_reason", 564, y, 189, 33, e.dynamic(row+"_text", ref(row+"_status")),
                    show, font=SMALL, tip=e.dynamic(row+"_hint", ref(row+"_info")))
    e.define("4k_df_subtotal", [(defense.present("d"), "rbg_ssm_4k_df_subtotal_text")])
    resources = gear_resources(items)
    for y, tag in ((944, "base"), (972, "final")):
        chunks = []
        for res in resources:
            var = "d_"+tag+"_"+res
            e.define("show_"+var, [(check(var, ">", 0), e.dynamic(var+"_line", f"£{res}£ "+ref(var)+"  "))])
            chunks.append(ref("show_"+var))
        e.define("zero_"+tag, [(" ".join(check("d_"+tag+"_"+r, "=", 0) for r in resources), P+"digit_0")])
        days = ref("d_calendar" if tag == "final" else "d_base_days")
        label = ref("4k_df_subtotal")+"$rbg_ssm_4k_"+tag+"$   "+"".join(chunks)+ref("zero_"+tag)+"  "+days+" $DAYS$"
        if tag == "final":
            e.define("rate_warning", [(check("d_paused", "=", 1), P+"4k_paused")])
            label += " "+ref("rate_warning")
        e.label("4k_"+tag+"_label", 16, y, 768, 27, e.dynamic("4k_"+tag+"_totals", label),
                EDIT, font=SMALL, tip=e.dynamic("4k_gear_tip", r"$rbg_ssm_4k_df_price_detail$\n$rbg_ssm_4k_readings_tip$"))


SKIPS = {"nebula_refinery": "nebula", "solar_panel_network": "star",
         "gravitational_centrifuge": "star", "ice_mining_station": "ice",
         "deep_space_black_site": "colony", "transit_hub": "colony", "nanite_harvester": "planets",
         "dimensional_shrine": "rift", "cordyceptic_reanimation_facility": "habitat",
         **{k: "enclave" for k in ("trader_proxy_office", "art_college", "curator_think_tank", "salvager_workshop")}}

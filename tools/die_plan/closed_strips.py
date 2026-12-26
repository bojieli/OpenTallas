"""CLOSED-STRIPS 12-25 (S81-LEAF / DIE-S81): plan type key closed_strips = [{name, rect_um, top_layer, reason?}] in block um.

A gap between two cores (or a core and the edge) that is too narrow to use is declared closed: no cell and no signal wire may enter it.
top_layer (S81-LEAF: always named, no default) is the highest layer closed: the gap is a trap only on layers that both neighbours block, above
that wires may cross.  install() prints what the neighbours' views block beside the chosen layer.
gen_phys.build calls install() once per kit: the strips are checked against the plan here, and closed_strips.tcl closes them in the database
and proves it there.  Key absent: nothing is read or written, the kit is byte-identical."""
import json
import math
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE_UM, ROW_UM = 0.054, 0.27
CORE_TOL_UM = 0.06          # zcheck.py: a strip may reach this far into a core it borders
HOOKS = (("PRE_GLOBAL_PLACE_TCL", "closed_strips_gpl.tcl", "ot_cs_lay gpl"), ("PRE_DETAIL_PLACE_TCL", "closed_strips_dpl.tcl", "ot_cs_lay dpl"),
         ("PRE_GLOBAL_ROUTE_TCL", "closed_strips_grt.tcl", "ot_cs_lay grt"), ("POST_DETAIL_ROUTE_TCL", "closed_strips_drt.tcl", "ot_cs_remove"))


def _hit(a, b, tol=1e-4):
    return min(a[2], b[2]) - max(a[0], b[0]) > tol and min(a[3], b[3]) - max(a[1], b[1]) > tol


def _outward(r):
    """r on the site / row grid, grown so that it still covers r"""
    lo = lambda v, g: math.floor(v / g + 1e-4) * g   # noqa: E731
    hi = lambda v, g: math.ceil(v / g - 1e-4) * g    # noqa: E731
    return [round(v, 4) for v in (lo(r[0], SITE_UM), lo(r[1], ROW_UM), hi(r[2], SITE_UM), hi(r[3], ROW_UM))]


def _points(v):
    """every [x, y] in a nested list of um coordinates"""
    if isinstance(v, (list, tuple)):
        if len(v) >= 2 and all(isinstance(c, (int, float)) for c in v[:2]):
            yield float(v[0]), float(v[1])
        else:
            for c in v:
                yield from _points(c)


def plan_objects(t, pins=(), taps=()):
    """(label, box) of everything the plan seats in the block: a point is a box without area"""
    pt = lambda lab, v: [(lab, (x, y, x, y)) for x, y in _points(v)]   # noqa: E731
    out = [(f"pin {p['name']}", (p["x"], p["y"], p["x"], p["y"])) for p in pins]
    out += [(f"tap {n}", (x, y, x, y)) for n, x, y in taps]
    for kind, key in (("station", "internal_stations"), ("feed-through", "ft_slots")):
        for s in t.get(key) or []:
            for k in ("regs_um", "bit_sites_um"):
                out += pt(f"{kind} {s.get('name') or s.get('conn')}", s.get(k))
    for n, xy in (t.get("relay_sites") or {}).items():
        out += pt(f"relay {n}", xy)
    out += pt("reset tap", (t.get("reset") or {}).get("local_taps_um"))
    clk = t.get("clock") or {}
    for k in ("taps", "added_taps"):
        for c in clk.get(k) or []:
            out += pt(f"tap {c.get('name')}", c.get("xy") or c.get("xy_um"))
    for b in clk.get("soft_reg_banks") or []:
        out += pt(f"register bank {b.get('name')}", b.get("bit_sites_um"))
    for n, b in ((clk.get("landing_contract") or {}).get("bands") or {}).items():
        out += [(f"clock band {n}", tuple(r)) for r in (b.get("rects_um") or [b["rect_um"]] if b.get("rect_um") or b.get("rects_um") else [])]
    return out


def _inside(box, r):
    """a point counts from the edge line inwards, a box from any shared area"""
    if box[0] == box[2] and box[1] == box[3]:
        return r[0] + 1e-3 < box[0] < r[2] - 1e-3 and r[1] + 1e-3 < box[1] < r[3] - 1e-3
    return _hit(box, r)


def rows(tn, t, cores=(), objects=()):
    """the checked strips of type tn, [] without the key.  cores = [(inst, (x0, y0, x1, y1))].  Everything wrong is named in ONE error."""
    if t.get("closed_strips") is None:
        return []
    W, H = t["outline_um"]
    bad, names = [], set()
    for s in t["closed_strips"]:
        n, r = s["name"], [float(v) for v in s["rect_um"]]
        if not s.get("top_layer"):
            bad.append(f"{n}: no top_layer: name the highest layer to close (the lower of the two cores' highest blocked layers)")
        if n in names:
            bad.append(f"{n}: the name is used twice")
        names.add(n)
        if not (0 <= r[0] < r[2] <= W and 0 <= r[1] < r[3] <= H):
            bad.append(f"{n}: rect_um {r} is empty, inverted or outside the outline {W} x {H}")
            continue
        g = _outward(r)
        g = [g[0], g[1], min(g[2], W), min(g[3], H)]
        if max(abs(a - b) for a, b in zip(g, r)) > 1e-3:
            into = sorted(i for i, c in cores if _hit(g, c, CORE_TOL_UM))
            bad.append(f"{n}: rect_um {r} is off the {SITE_UM} x {ROW_UM} um grid; the nearest rectangle that covers it is {g}" +
                       (f", but that one reaches into core {', '.join(into)}: move the core or choose the strip anew" if into else ""))
            continue
        bad += [f"{n}: reaches into core {i}" for i, c in cores if _hit(r, c, CORE_TOL_UM)]
        hit = sorted({lab for lab, b in objects if _inside(b, r)})
        if hit:
            bad.append(f"{n}: holds {len(hit)} object(s) of the plan: {', '.join(hit[:8])}")
    if bad:
        raise ValueError(f"type {tn}: closed_strips: " + "; ".join(bad))
    return t["closed_strips"]


def core_boxes(macros, resolve=lambda p: p):
    """[(inst, box)] of gen_phys.type_macros rows; a core whose outline cannot be read is an error, not a skipped core"""
    from pin_face_guard import macro_boxes
    lost = []
    out = macro_boxes([dict(inst=i, master=m, lef=resolve(lef), x=x, y=y, o=str(o)) for i, m, lef, _lib, x, y, o in macros], lost)
    if lost or len(out) != len(macros):
        raise ValueError(f"closed_strips: outline of {len(macros) - len(out)} core(s) unknown: {lost[:3]}")
    return out


def blocked_top(lef, master):
    """highest metal layer whose OBS boxes cover at least half of the core, or None"""
    text = Path(lef).read_text(errors="replace")
    m = re.search(r"^MACRO\s+" + re.escape(master) + r"\b(.*?)^END\s+" + re.escape(master), text, re.S | re.M)
    body = m.group(1) if m else text
    w, h = (float(v) for v in re.search(r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", body).groups())
    area, lay = {}, None
    for o in re.findall(r"^\s*OBS\b(.*?)^\s*END\b", body, re.S | re.M):
        for ln in o.splitlines():
            q = ln.split()
            if q[:1] == ["LAYER"]:
                lay = q[1]
            elif q[:1] == ["RECT"]:
                a, b, c, d = (float(v) for v in [x for x in q[1:] if re.fullmatch(r"-?[\d.]+", x)][-4:])
                area[lay] = area.get(lay, 0.0) + (c - a) * (d - b)
    top = [int(k[1:]) for k, v in area.items() if re.fullmatch(r"M\d+", k or "") and v >= 0.5 * w * h]
    return max(top) if top else None


def neighbours(r, cores):
    """the cores that border strip r along one of its sides"""
    t = CORE_TOL_UM + 1e-4
    out = []
    for i, c in cores:
        side = max(abs(v) < t for v in (r[0] - c[2], c[0] - r[2])) and min(r[3], c[3]) - max(r[1], c[1]) > t
        end = max(abs(v) < t for v in (r[1] - c[3], c[1] - r[3])) and min(r[2], c[2]) - max(r[0], c[0]) > t
        if side or end:
            out.append(i)
    return out


def layer_report(rs, cores, macros, resolve=lambda p: p):
    """[{name, top_layer, neighbours {inst: Mx or None}, both_block, differs}]: both_block = the lowest of the neighbours' highest blocked layers"""
    lef = {m[0]: (resolve(m[2]), m[1]) for m in macros}
    out = []
    for s in rs:
        nb = {i: blocked_top(*lef[i]) for i in neighbours([float(v) for v in s["rect_um"]], cores)}
        both = min(nb.values()) if nb and None not in nb.values() else None
        out.append(dict(name=s["name"], top_layer=s["top_layer"], neighbours={i: f"M{v}" if v else None for i, v in nb.items()},
                        both_block=f"M{both}" if both else None, differs=both is None or f"M{both}" != s["top_layer"]))
    return out


def install(kd, tn, t, macros=(), pins=(), taps=(), last_hook=None, resolve=lambda p: p):
    """write closed_strips_data.tcl, copy closed_strips.tcl and wrap the kit's last hook of the four stages (its hook first, the strips after it)"""
    if t.get("closed_strips") is None:
        return []
    cores = core_boxes(macros, resolve)
    rs = rows(tn, t, cores, plan_objects(t, pins, taps))
    kd = Path(kd)
    cfg = kd / "config.mk"
    lines = cfg.read_text().splitlines()
    data = "".join("  {%s %s %s}\n" % (s["name"], " ".join(f"{float(v):.4f}" for v in s["rect_um"]), s["top_layer"]) for s in rs)
    (kd / "closed_strips_data.tcl").write_text("# GENERATED (plan closed_strips): {name x0 y0 x1 y1 top_layer} um\nset ::ot_closed_strips {\n" + data + "}\n")
    shutil.copyfile(HERE / "closed_strips.tcl", kd / "closed_strips.tcl")
    add = []
    for var, f, call in HOOKS:
        base = last_hook(lines, var)
        (kd / f).write_text(f"# GENERATED (plan closed_strips): the kit's {var}{'' if base else ' (none)'}, then the closed strips\n"
                            "if {[info level] > 0} { uplevel #0 [list source [info script]]; return }\n" + (f"source {base}\n" if base else "") +
                            f"source /work/closed_strips_data.tcl\nsource /work/closed_strips.tcl\n{call}\n")
        add.append(f"override export {var} = /work/{f}\n")
    with cfg.open("a") as fh:
        fh.write("# CLOSED-STRIPS 12-25 (plan partition_types.<type>.closed_strips): no cell and no signal wire in these gaps\n" + "".join(add))
    rep = layer_report(rs, cores, macros, resolve)
    (kd / "closed_strips.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(f"CLOSED_STRIPS type {tn}: {len(rs)} strip(s) written", flush=True)
    for q in rep:
        nb = ", ".join(f"{i} blocks up to {v or 'no layer'}" for i, v in q["neighbours"].items()) or "no core beside it"
        print(f"CLOSED_STRIPS {'MARK ' if q['differs'] else ''}{q['name']}: closed up to {q['top_layer']}; {nb}" +
              (f"; both block up to {q['both_block'] or 'unknown'}" if q["differs"] else ""), flush=True)
    return rs

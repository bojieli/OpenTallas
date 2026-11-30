"""soft_reset_reach.py -- RSTREACH SOFTRST: one reset capture register inside a soft instance vs the instance's footprint
(C-RST-RELAY-REACH pc recovery legs, KV-PCIN 11-29).

The partition reset tree (reset_tree / landing_raw_branches, judged by derived_drop RSTREACH a.-c.) ends at a soft instance's
reset input pin.  Some soft modules re-time that input in ONE register and drive every async reset of the instance from it
(qkd_host_pc_slice_die PINCAP: `host_rn <= host_rst_n`, `hbm_rn <= hbm_rst_n`).  That register is a reset source the plan
never sees: its loads spread over the whole instance, and the instance is as wide as the pins it talks to.  Measured on
core8n-lineage kits at CTS (4_cts_final.rpt): kv3_pc_v1 cl7f648944 r8e7d31598 u_hsl3.host_rn -> u_slice.u_station.co[18]
recovery -318.4 ps (68 buffers, arrival 1405 ps); kv3_pc_v1 cl4ea58a5c r877307f5d u_hsl1.hbm_rn -> u_slice.u_boot.ctrl_es[141]
-519.27 ps (66 buffers, arrival 1582 ps).  No static check saw them.

Check, per soft instance of the bound partition module whose module source has a capture register (`always @(posedge c) R <= P;`
with P an input whose name contains rst): the instance FOOTPRINT is the set of
  - hard-core pins its non-clock, non-reset ports are wired to (centroid per core port, relay_depth._pin_table frame),
  - face bus pins of the u_bin_ / u_bout_ / u_lpad_ registers on its nets (street_lanes.pins_by_bus centroid per bus),
  - for a neighbouring soft instance on one of its nets, that instance's own footprint centroid (one level);
and one register placed anywhere reaches all of it only if the footprint's L1 enclosing radius is <= the reset reach (405 um,
derived_drop.REACH_UM).  Calibration (core8n, rdbind3): every u_hsl0..3 of the pc / pc_v1 types is 456-708 um; the two
measured legs are u_hsl3 574 um and u_hsl1 561 um.  Level WARN (report-only, owner 11-28: only sign-off blockers block a row):
the fix is a reset tree from that register (TOOL-RESET rst_tree.tcl clusters DFF reset sources at kit time; guard: keep /
dont-touch nets are not treed) or a per-region capture copy in the module (reset-reach generators: KV-LANDREACH).
"""
import re
from collections import defaultdict
from pathlib import Path

REACH_UM = 405.0
CAPTURE = re.compile(r"always\s*@\s*\(\s*posedge\s+(\w+)\s*\)\s*(?:begin\s*)?(\w+)\s*<=\s*(\w+)\s*;")
INPUTS = re.compile(r"\binput\s+(?:wire\s+|logic\s+|reg\s+)?(?:signed\s+)?(?:\[[^\]]*\]\s*)?([\w\s,]+?)(?=[;)]|\binput\b|\boutput\b)")
CLOCK_PORT = re.compile(r"^(ck|clk)(_\w+)?$")
FACE_REG = re.compile(r"^u_(bin|bout|lpad)_(\w+)$")
_SRC = {}


def l1_radius(pts):
    if len(pts) < 2:
        return 0.0
    u = [p[0] + p[1] for p in pts]
    v = [p[0] - p[1] for p in pts]
    return max(max(u) - min(u), max(v) - min(v)) / 2.0


def _centroid(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def module_texts(bind_rtl):
    """{module: source text} of the bind's source list (<bind out>/bind.f, next to rtl/), cached per bind"""
    key = str(bind_rtl)
    if key in _SRC:
        return _SRC[key]
    out = {}
    d = Path(bind_rtl)
    f = next((q for q in (d / "bind.f", d.parent / "bind.f") if q.is_file()), None)
    files = [Path(x.strip()) for x in f.read_text().splitlines() if x.strip().endswith((".sv", ".v"))] if f else []
    for p in files:
        try:
            txt = p.read_text(errors="replace")
        except OSError:
            continue
        txt = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", txt, flags=re.S))
        for m in re.finditer(r"\bmodule\s+(\w+)(.*?)\bendmodule\b", txt, re.S):
            out.setdefault(m.group(1), m.group(2))
    _SRC[key] = out
    return out


def capture_regs(mtext):
    """[(register, reset input)] of a module body: a register loaded from a reset INPUT port in a plain posedge block"""
    ins = set()
    for m in INPUTS.finditer(mtext or ""):
        ins.update(n.strip() for n in m.group(1).split(",") if n.strip())
    return [(r, p) for _c, r, p in CAPTURE.findall(mtext or "") if p in ins and "rst" in p.lower()]


def footprints(t, text, pin_table, bus_pins):
    """{soft inst: [(what, (x, y))]} own anchors, {soft inst: {neighbour soft inst}}, {inst: module} of the bound partition body"""
    import core_conns_from_bind as CC
    body = CC.select_module(text, t.get("module")) if t.get("module") and f"module {t.get('module')}" in text else CC.select_module(text)
    _, insts = CC.parse(body)
    hcs = {h["inst"]: h for h in t.get("hard_cores", []) if isinstance(h, dict)}
    netpin = defaultdict(list)
    soft, mods = {}, {}
    for mod, inst, ports, _D in insts:
        hc = inst[2:] if inst.startswith("u_") and inst[2:] in hcs else (inst if inst in hcs else None)
        fr = FACE_REG.match(inst)
        if hc is not None:
            tab = pin_table(hcs[hc]) or {}
            for pn, e in ports.items():
                pts = list((tab.get(pn) or {}).values())
                if pts and not CLOCK_PORT.match(pn):
                    for n in CC.idents(e):
                        netpin[n].append((f"{hc}.{pn}", _centroid(pts)))
        elif fr and mod.startswith("ot_dp_"):
            pts = [(v[0], v[1]) for v in (bus_pins.get(fr.group(2)) or {}).values()]
            if pts:
                for pn, e in ports.items():
                    if pn in ("d", "q"):
                        for n in CC.idents(e):
                            netpin[n].append((f"face:{fr.group(2)}", _centroid(pts)))
        elif not mod.startswith(("ot_dp_", "ot_pl_", "qkd_hp_")):
            soft[inst], mods[inst] = ports, mod
    netsoft = defaultdict(set)
    own = {}
    for inst, ports in soft.items():
        own[inst] = []
        for pn, e in ports.items():
            if CLOCK_PORT.match(pn) or "rst" in pn.lower():
                continue
            for n in CC.idents(e):
                if n in ("clk", "rst_n"):
                    continue
                own[inst] += netpin.get(n, [])
                netsoft[n].add(inst)
    nb = {i: {o for pn, e in ports.items() if not CLOCK_PORT.match(pn) and "rst" not in pn.lower()
              for n in CC.idents(e) for o in netsoft.get(n, ()) if o != i} for i, ports in soft.items()}
    return own, nb, mods


def spread(t, text, pin_table, bus_pins, modtexts, reach=REACH_UM):
    """[(inst, module, [(reg, port)], radius_um, n_anchors, [neighbours])] of the instances over reach, worst first"""
    own, nb, mods = footprints(t, text, pin_table, bus_pins)
    caps = {}
    out = []
    for inst, mod in sorted(mods.items()):
        if mod not in caps:
            caps[mod] = capture_regs(modtexts.get(mod))
        if not caps[mod]:
            continue
        pts = [c for _w, c in own[inst]] + [_centroid([c for _w, c in own[o]]) for o in sorted(nb[inst]) if own[o]]
        r = l1_radius(pts)
        if r > reach + 0.5:
            out.append((inst, mod, caps[mod], r, len(pts), sorted(o for o in nb[inst] if own[o])))
    return sorted(out, key=lambda x: -x[3])


def type_lines(tn, t, bind_rtl, plan_obj, plan_dir, reach=REACH_UM):
    """WARN RSTREACH lines of one type (empty without a bound module of the type)"""
    import relay_depth as RD
    import street_lanes as SL
    if not bind_rtl:
        return []
    d = Path(bind_rtl)
    names = [f"{tn}_part.sv", f"{tn}.sv"] + ([f"{t['module']}.sv"] if t.get("module") else [])
    f = next((d / n for n in names if (d / n).is_file()), None)
    if f is None:
        return []
    bad = spread(t, f.read_text(errors="replace"), lambda hc: RD._pin_table(hc, plan_dir), SL.pins_by_bus(plan_obj, tn),
                 module_texts(bind_rtl), reach)
    if not bad:
        return []
    ex = "; ".join(f"{i} ({m}: {', '.join(f'{r} <= {p}' for r, p in caps)}) L1 radius {rad:.0f} um over {n} anchors"
                   for i, m, caps, rad, n, _nb in bad[:4])
    return [f"WARN RSTREACH {tn}: SOFTRST {len(bad)} soft instance(s) drive all their async resets from ONE capture register while "
            f"the instance footprint (wired hard-core pins, face buses, neighbour instances) is wider than the {reach:g} um reset "
            f"reach ({ex}); recovery at CTS fails there (pc_v1 u_hsl3.host_rn -318 ps, u_hsl1.hbm_rn -519 ps): tree the "
            f"register (TOOL-RESET rst_tree; it skips keep / dont-touch nets) or give the module per-region capture copies"]

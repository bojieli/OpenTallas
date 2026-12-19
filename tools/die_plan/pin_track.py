"""pin_track: PINTRACK (S81-OVFSTOP-10 12-19, COORD) -- a hard macro's M6 / M7 signal pins must sit on the routing track grid.

S81 kit c1x_t9 placed ot_s81sl_xrt1 at R0 y = 97.356 (plan origin_um + track_offset_um).  All 2114 of its M6 edge pins then lay
0.048 um off the M6 tracks (0.032 + 0.064 k um, read from the kit's 4_cts.odb), and detailed route died with
`[ERROR DRT-0255] Maze Route cannot find path` on 20 nets at those pins, after place + CTS + global route.  A sibling kit at
y = 69.276 was on track and routed.

The test, in die / type coordinates (W, H = LEF SIZE, cx, cy = the pin rect centre in the macro frame, DEF orientation O):
    x = ox + (W - cx if O in (MY, R180) else cx)        y = oy + (H - cy if O in (MX, R180) else cy)
(R90 / R270 / MXR90 / MYR90 as DEF defines them).  Every RECT of a non-POWER / GROUND pin on M6 (horizontal) must have
(y - offset) a multiple of the pitch, on M7 (vertical) (x - offset), within TOL_UM.  POLYGON pin shapes are not judged.

Two users, one test:
  plan_findings(raw, ...)   plan_gate_pre class PINTRACK: every partition_types[*].hard_cores[] entry with a lef, placed at
                            origin_um + track_offset_um (gen_phys.type_macros).  FAIL PINTRACK per off-grid core, naming the
                            layer, the offset and the track_offset_um that puts the pins on track.  Grid: die.layers of the plan,
                            else schema.ASAP7_LAYERS (M6 / M7 offset 0.032, pitch 0.064).  A LEF that is not on disk is WARN
                            PINTRACK-NOLEF (VIEWOBS / MACROGHOST own missing views; this class only judges geometry).
  kit_errors(kit, ...)      kit_preflight check macro_pin_track (blocking): every place_macro line of the kit's
                            MACRO_PLACEMENT_TCL (macro_place.tcl), against the kit's own LEFs (macros/*.lef + staged
                            ADDITIONAL_LEFS) and the kit's make_tracks.tcl M6 / M7 tracks (else the plan default above).
                            Instance -> master: the plan entry (kit_contract._plan_contents, with --plan / --plan-dir), else
                            the synthesized netlist run/results/asap7/*/base/1_2_yosys.v, else the kit RTL
                            (kit_contract._rtl_master_resolver).  Fail closed: an instance with no master, or a master with no
                            kit LEF, is an error, never a silent pass.

    python3 tools/die_plan/pin_track.py plan PLAN.json [--tree T]       (rc 1 on a FAIL line)
    python3 tools/die_plan/pin_track.py kit KIT [--plan PLAN.json]      (rc 1 on an error)
"""
import glob
import os
import re
import sys
from collections import Counter
from pathlib import Path

CLASS = "PINTRACK"
AXIS = {"M6": "y", "M7": "x"}                       # M6 is horizontal: its tracks are y lines; M7 is vertical: x lines
DEFAULT_GRID = {"M6": (0.032, 0.064), "M7": (0.032, 0.064)}     # (offset, pitch) um: schema.ASAP7_LAYERS, stack13 4_cts.odb
TOL_UM = 1e-4


def lef_masters(text):
    """{master: (W, H, [(pin, layer, cx, cy)])}: the LEF SIZE and the centre of every M6 / M7 RECT of each non-POWER / GROUND pin"""
    out, cur, pin, layer, use, rects = {}, None, None, None, None, []
    for raw in text.splitlines():
        t = raw.replace(";", " ; ").split()
        if not t or t[0].startswith("#"):
            continue
        k = t[0]
        if k == "MACRO" and len(t) > 1:
            cur, pin = t[1], None
            out[cur] = [0.0, 0.0, []]
        elif cur is None:
            continue
        elif k == "SIZE" and pin is None and len(t) >= 4:
            out[cur][0], out[cur][1] = float(t[1]), float(t[3])
        elif k == "PIN" and len(t) > 1 and pin is None:
            pin, layer, use, rects = t[1], None, None, []
        elif k == "END" and len(t) > 1 and pin is not None and t[1] == pin:
            if use not in ("POWER", "GROUND"):
                out[cur][2].extend(rects)
            pin = None
        elif k == "END" and len(t) > 1 and t[1] == cur:
            cur, pin = None, None
        elif pin is not None and k == "USE" and len(t) > 1:
            use = t[1]
        elif pin is not None and k == "LAYER" and len(t) > 1:
            layer = t[1]
        elif pin is not None and k == "RECT" and layer in AXIS:
            v = [x for x in t[1:] if x != ";"]
            if v and v[0] == "MASK":
                v = v[2:]
            x0, y0, x1, y1 = (float(x) for x in v[:4])
            rects.append((pin, layer, (x0 + x1) / 2.0, (y0 + y1) / 2.0))
    return {m: (w, h, pins) for m, (w, h, pins) in out.items()}


def place_point(cx, cy, x, y, o, w, h):
    """macro-frame point -> die point for DEF orientation o at origin (x, y), LEF SIZE (w, h); kit_contract._place_rect's table"""
    f = {"R0": (cx, cy), "MX": (cx, h - cy), "MY": (w - cx, cy), "R180": (w - cx, h - cy), "R90": (h - cy, cx),
         "R270": (cy, w - cx), "MXR90": (cy, cx), "MYR90": (h - cy, w - cx)}
    if o not in f:
        raise ValueError(f"orientation {o}")
    a, b = f[o]
    return x + a, y + b


def residue(v, offset, pitch):
    """distance (um) of v above the track below it; 0.0 on a track (within TOL_UM)"""
    d = (v - offset) % pitch
    return 0.0 if d < TOL_UM or pitch - d < TOL_UM else round(d, 4)


def judge(spec, x, y, o, grid):
    """{layer: Counter(residue -> pins)} of the OFF-track M6 / M7 signal pins of master spec placed at (x, y) o, and the pin count"""
    w, h, pins = spec
    off, n = {}, 0
    for _pin, layer, cx, cy in pins:
        if layer not in grid:
            continue
        px, py = place_point(cx, cy, x, y, o, w, h)
        r = residue(py if AXIS[layer] == "y" else px, *grid[layer])
        n += 1
        if r:
            off.setdefault(layer, Counter())[r] += 1
    return off, n


def _fmt(v):
    return f"{round(v, 4):g}"


def axis_shift(spec, x, y, o, grid, layer):
    """(-r, pitch - r): the two smallest moves along the layer's axis that put every pin of that layer on track, or None when its
    pins sit at more than one phase (no translation fixes them at this orientation)"""
    w, h, pins = spec
    offset, pitch = grid[layer]
    phases = set()
    for _pin, ly, cx, cy in pins:
        if ly == layer:
            px, py = place_point(cx, cy, x, y, o, w, h)
            phases.add(residue(py if AXIS[layer] == "y" else px, offset, pitch))
    if len(phases) != 1:
        return None
    r = phases.pop()
    return -r, round(pitch - r, 4)


def describe(off, n, grid):
    """'<k> M6 signal pin(s) 0.048 um off the M6 track grid (0.032 + 0.064k um); ...' for judge()'s off counter"""
    parts = []
    for layer in sorted(off):
        o, p = grid[layer]
        rs = ", ".join(f"{_fmt(r)} um x{c}" for r, c in sorted(off[layer].items(), key=lambda t: (-t[1], t[0])))
        parts.append(f"{sum(off[layer].values())} of {n} M6/M7 signal pins on {layer} off the {layer} track grid "
                     f"({_fmt(o)} + {_fmt(p)}k um; offset {rs})")
    return "; ".join(parts)


# ---------------------------------------------------------------- plan gate (plan_gate_pre class PINTRACK)

def plan_grid(raw):
    """{layer: (offset, pitch)} of M6 / M7 from the plan's die.layers (schema.Plan.layers), else DEFAULT_GRID"""
    grid = dict(DEFAULT_GRID)
    die = (raw or {}).get("die")
    for L in (die.get("layers") or [] if isinstance(die, dict) else []):
        if isinstance(L, dict) and L.get("name") in AXIS and L.get("pitch_um"):
            grid[L["name"]] = (float(L.get("offset_um", 0.0)), float(L["pitch_um"]))
    return grid


def _resolve(lef, bases):
    p = Path(lef)
    if p.is_absolute():
        return p if p.is_file() else None
    for b in bases:
        if b and (Path(b) / lef).is_file():
            return Path(b) / lef
    return None


def plan_findings(raw, plan_path=None, tree=None, repo=None):
    """FAIL PINTRACK <type>: ... per hard core whose placed M6 / M7 signal pins are off track; WARN PINTRACK-NOLEF per core whose
    LEF / module is not found (not judged).  The lef path is relative to the die tree root (the directory holding physical/die_plan):
    looked up under tree, repo ($OT_REPO), then the plan's directory and its parents."""
    pp = Path(plan_path).resolve() if plan_path else None
    bases = [tree, repo or os.environ.get("OT_REPO")] + ([pp.parent, *pp.parents] if pp else [])
    grid, cache, out = plan_grid(raw), {}, []
    for tn, t in sorted(((raw or {}).get("partition_types") or {}).items()):
        if not isinstance(t, dict):
            continue
        for h in t.get("hard_cores") or []:
            if not isinstance(h, dict) or not h.get("lef") or not h.get("origin_um"):
                continue
            inst, mod, o = h.get("physical_inst") or h.get("inst"), h.get("module") or h.get("inst"), h.get("orient", "R0")
            f = _resolve(str(h["lef"]), bases)
            if f is not None and f not in cache:
                cache[f] = lef_masters(f.read_text(errors="replace"))
            spec = cache.get(f, {}).get(mod) if f is not None else None
            if spec is None:
                why = "not on disk" if f is None else f"has no MACRO {mod}"
                out.append(f"WARN {CLASS}-NOLEF {tn}: hard core {inst} LEF {h['lef']} {why}: M6/M7 pin track grid not judged")
                continue
            tx, ty = (list(h.get("track_offset_um") or [0.0, 0.0]) + [0.0, 0.0])[:2]
            x, y = h["origin_um"][0] + tx, h["origin_um"][1] + ty
            off, n = judge(spec, x, y, o, grid)
            if not off:
                continue
            fix, new = [], [tx, ty]
            for layer in sorted(off):
                k = 1 if AXIS[layer] == "y" else 0
                s = axis_shift(spec, x, y, o, grid, layer)
                if s is None:
                    fix.append(f"no track_offset_um[{k}] fixes {layer}: its pins sit at more than one phase at {o}")
                    continue
                a, b = round(new[k] + s[0], 4), round(new[k] + s[1], 4)
                new[k] = a if a >= -TOL_UM else b
                fix.append(f"track_offset_um[{k}] {_fmt([tx, ty][k])} -> {_fmt(new[k])}"
                           + (f" (or {_fmt(b)})" if new[k] == a else ""))
            out.append(f"FAIL {CLASS} {tn}: hard core {inst} ({mod} {o}) placed at ({_fmt(x)}, {_fmt(y)}) = origin_um "
                       f"[{_fmt(h['origin_um'][0])}, {_fmt(h['origin_um'][1])}] + track_offset_um [{_fmt(tx)}, {_fmt(ty)}]: {describe(off, n, grid)}; "
                       f"detailed route dies DRT-0255 at those pins; fix: {'; '.join(fix)}")
    return out


# ---------------------------------------------------------------- kit preflight (kit_preflight check macro_pin_track)

_PLACE = re.compile(r"place_macro\s+-macro_name\s+(\{[^}]*\}|\S+)\s+-location\s+\{\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s*\}"
                    r"(?:\s+-orientation\s+(\S+))?")


def _norm(name):
    """a placed / netlist instance name in one plain form: no braces, no escaping backslash, no \\[ \\] escapes"""
    return name.strip().strip("{}").strip().lstrip("\\").replace("\\[", "[").replace("\\]", "]").replace("\\.", ".")


def kit_tracks(kit, cfg):
    """({layer: (offset, pitch)}, source) of M6 / M7: the kit's make_tracks file (MAKE_TRACKS, else make_tracks.tcl), else DEFAULT_GRID"""
    import kit_contract as KC
    f = KC._kfile(kit, cfg.get("MAKE_TRACKS", "") or "/") if cfg.get("MAKE_TRACKS") else Path(kit) / "make_tracks.tcl"
    grid = dict(DEFAULT_GRID)
    if f is None or not f.is_file():
        return grid, "default"
    seen = set()
    for line in f.read_text(errors="replace").splitlines():
        m = re.match(r"\s*make_tracks\s+(M\d+)\s+(.*)$", line)
        if not m or m.group(1) not in AXIS or m.group(1) in seen:
            continue
        a = AXIS[m.group(1)]
        o = re.search(rf"-{a}_offset\s+([-+\d.eE]+)", m.group(2))
        p = re.search(rf"-{a}_pitch\s+([-+\d.eE]+)", m.group(2))
        if o and p:
            grid[m.group(1)] = (float(o.group(1)), float(p.group(1)))
            seen.add(m.group(1))
    return grid, f.name


def netlist_masters(kit, masters):
    """{instance: master} from the synthesized netlist(s) run/results/asap7/*/base/1_2_yosys.v, cells of a kit LEF master only"""
    out = {}
    for v in sorted(glob.glob(os.path.join(str(kit), "run/results/asap7/*/base/1_2_yosys.v"))):
        with open(v, errors="replace") as fh:
            for line in fh:
                m = re.match(r"\s*([A-Za-z_][\w$]*)\s+(\\\S+|[A-Za-z_][\w$]*)\s*\(", line)
                if m and m.group(1) in masters:
                    out[_norm(m.group(2))] = m.group(1)
    return out


def kit_errors(kit, plan_dir=None, plan=None, info=None):
    """kit_preflight macro_pin_track: [error] for every placed macro with an off-track M6 / M7 signal pin, and for every placed
    macro whose master or master LEF cannot be found (fail closed).  info (dict): filled with what was measured."""
    import kit_contract as KC
    kit = Path(kit)
    info = {} if info is None else info
    cfg = KC._mk(kit)
    mp = KC._kfile(kit, cfg["MACRO_PLACEMENT_TCL"]) if cfg.get("MACRO_PLACEMENT_TCL") else kit / "macro_place.tcl"
    if mp is None or not mp.is_file():
        info.update(applies=False, reason="no macro_place.tcl")
        return []
    placed = [(_norm(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4) or "R0")
              for m in _PLACE.finditer(mp.read_text(errors="replace"))]
    if not placed:
        info.update(applies=False, reason=f"{mp.name}: no place_macro line")
        return []
    files = sorted((kit / "macros").glob("*.lef")) if (kit / "macros").is_dir() else []
    for w in cfg.get("ADDITIONAL_LEFS", "").split():
        f = KC._kfile(kit, w)
        if f is not None and f.is_file() and f not in files:
            files.append(f)
    masters = {}
    for f in files:
        masters.update(lef_masters(f.read_text(errors="replace")))
    grid, src = kit_tracks(kit, cfg)
    by_plan = {}
    if plan or plan_dir:
        by_plan = {_norm(k): (v.get("module") or v.get("inst")) for k, v in
                   (KC._plan_contents(kit, KC._MacroPlan(kit, plan or plan_dir, directory=not plan)) or {}).items()}
    by_net, by_rtl = None, None
    sizes = {m: (w, h) for m, (w, h, _p) in masters.items()}
    errors, n_pins, how = [], 0, Counter()
    for inst, x, y, o in placed:
        master, why = by_plan.get(inst), None
        if master:
            how["plan"] += 1
        else:
            by_net = netlist_masters(kit, masters) if by_net is None else by_net
            master = by_net.get(inst)
            if master:
                how["netlist"] += 1
            else:
                by_rtl = by_rtl or KC._rtl_master_resolver(kit)
                master, why = by_rtl(inst, sizes)
                how["rtl" if master else "unresolved"] += 1
        if not master:
            errors.append(f"{inst} at ({_fmt(x)}, {_fmt(y)}) {o}: master not found (no plan entry, no synthesized netlist cell, "
                          f"kit RTL: {why}): M6/M7 pin track grid NOT checked")
            continue
        if master not in masters:
            errors.append(f"{inst} ({master}) at ({_fmt(x)}, {_fmt(y)}) {o}: no LEF of master {master} in the kit (macros/*.lef, "
                          f"ADDITIONAL_LEFS): M6/M7 pin track grid NOT checked")
            continue
        off, n = judge(masters[master], x, y, o, grid)
        n_pins += n
        if off:
            moves = []
            for layer in sorted(off):
                s = axis_shift(masters[master], x, y, o, grid, layer)
                a = AXIS[layer]
                v = y if a == "y" else x
                moves.append(f"{layer}: no single {a} move puts them all on track at {o}" if s is None else
                             f"move {a} {_fmt(v)} -> {_fmt(v + s[0])} or {_fmt(v + s[1])} (the plan track_offset_um)")
            errors.append(f"{inst} ({master} {o}) at ({_fmt(x)}, {_fmt(y)}): {describe(off, n, grid)} [tracks: {src}]; "
                          f"detailed route dies DRT-0255 at those pins; {'; '.join(moves)}")
    info.update(applies=True, macros=len(placed), m6_m7_pins=n_pins, tracks=src, masters_from=dict(how))
    return errors


def main(argv=None):
    import argparse
    import json
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("plan")
    p.add_argument("--tree")
    k = sub.add_parser("kit")
    k.add_argument("kit")
    k.add_argument("--plan")
    k.add_argument("--plan-dir")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    if a.cmd == "plan":
        lines = plan_findings(json.loads(Path(a.plan).read_text()), a.plan, a.tree)
        print("\n".join(lines) or f"PASS {CLASS}")
        return int(any(x.startswith("FAIL") for x in lines))
    info = {}
    errs = kit_errors(a.kit, a.plan_dir, a.plan, info)
    print("\n".join(errs) or "PASS macro_pin_track", json.dumps(info), sep="\n")
    return int(bool(errs))


if __name__ == "__main__":
    sys.exit(main())

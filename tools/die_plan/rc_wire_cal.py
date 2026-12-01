#!/usr/bin/env python3
"""rc_wire_cal.py -- placement / CTS wire-RC calibration against the GRT-stage TT gate (TOOL-RCCAL 11-29, class C-CTS-TT-OPTIMISTIC-VS-GRT).

Why.  The CTS-stage TT repair and its measure (tt_setup_repair.tcl, placement basis) time wires with the kit's single
set_wire_rc -signal / -clock values (setRC_rcx.tcl: 0.0288 kOhm/um, 0.140 fF/um signal).  The GRT TT gate times the same nets with
estimate_parasitics -global_routing on the per-layer table with the signal-net unit C swapped in and scaled per die (OT_RC_SIGNAL,
rc_signal_scales.json: QC x1.25).  Measured on 4 QC 77f2 probes the two bases differ by 1.4-1.7x in net wire C, and the CTS number is
76-140 ps optimistic (FABLE-RC-QC 0647).  A commercial flow keeps the pre-route estimate correlated to the router; this tool does
that by fitting the placement set_wire_rc to the GRT gate ON THE SAME DB (no netlist or placement difference in the fit).

Method (per reference kit, one OpenROAD session, tt_setup_repair.tcl measure mode):
  the GRT-stage DB (5_1_grt_pre_tt.odb) is timed once on the GRT gate basis (dump G) and then, for each grid point
  (r_signal, c_signal, r_clock, c_clock) = kit values x scales, on the placement basis (OT_RC_WIRE_CAL_GRID -> dump P.<tag>).
  fit scores each point on the per-endpoint slack gap (P - G) over the TOP worst G endpoints (objective(): p90 gap above --tail ps
  penalised, then the most centred median; ties: RMS) and picks the best.
  build merges the kits of a die into the versioned calibration file rc_wire_cal.json: the shared grid point with the lowest
  worst-kit objective (joint()), else the median of the per-kit best scales.

  rc_wire_cal.py grid --kit-rc setRC_rcx.tcl --points "rs:cs:rk:ck,..." --out grid.txt
  rc_wire_cal.py fit  --ref G.tsv --grid grid.txt --prefix P.tsv [--top 500] [--tail 20] [--json OUT]
  rc_wire_cal.py build --die D --fit F.json [--fit ...] --cal rc_wire_cal.json [--note TEXT] [--default]
  rc_wire_cal.py emit --cal rc_wire_cal.json --die D --kit-rc setRC_rcx.tcl --out rc_wire_cal.tcl
  rc_wire_cal.py show --cal rc_wire_cal.json

Flow use (gen_phys.rc_wire_cal_cfg): a die whose entry is "default": true, or any die with gen env OT_RC_WIRE_CAL=1, gets
/work/rc_wire_cal.tcl (emit) and 'export OT_RC_WIRE_CAL_TCL = /work/rc_wire_cal.tcl'; tt_setup_repair.tcl sources it after the kit
table on the placement basis (post-place measure, CTS repair and measure).  OT_RC_WIRE_CAL=0 turns it off.  The GRT basis is untouched.
"""
import argparse
import json
import math
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tt_corr  # noqa: E402

SCHEMA = "opentallas.rc_wire_cal.v1"
CAL_FILE = HERE / "rc_wire_cal.json"
KEYS = ("r_signal", "c_signal", "r_clock", "c_clock")
WIRE_RX = re.compile(r"^set_wire_rc\s+-(signal|clock)\s+-resistance\s+(\S+)\s+-capacitance\s+(\S+)", re.M)


def kit_wire_rc(path):
    """{'r_signal':..,'c_signal':..,'r_clock':..,'c_clock':..} of the LAST set_wire_rc -signal / -clock lines of a setRC file"""
    txt = Path(path).read_text()
    out = {}
    for cls, r, c in WIRE_RX.findall(txt):
        out[f"r_{cls}"], out[f"c_{cls}"] = float(r), float(c)
    miss = [k for k in KEYS if k not in out]
    if miss:
        raise SystemExit(f"rc_wire_cal: {path} has no set_wire_rc for {miss}")
    return out


def parse_points(spec):
    pts = []
    for i, p in enumerate(x for x in spec.split(",") if x.strip()):
        v = [float(x) for x in p.split(":")]
        if len(v) != 4 or min(v) <= 0:
            raise SystemExit(f"rc_wire_cal: bad grid point {p!r} (rs:cs:rk:ck scales > 0)")
        pts.append((f"g{i}", dict(zip(KEYS, v))))
    return pts


def grid(kit_rc, spec, out):
    base = kit_wire_rc(kit_rc)
    lines = [f"# rc_wire_cal grid: tag r_signal c_signal r_clock c_clock = kit set_wire_rc x scales ({kit_rc})"]
    meta = {}
    for tag, sc in parse_points(spec):
        v = [base[k] * sc[k] for k in KEYS]
        lines.append(f"{tag} " + " ".join(f"{x:.6E}" for x in v))
        meta[tag] = sc
    Path(out).write_text("\n".join(lines) + "\n")
    Path(str(out) + ".json").write_text(json.dumps({"kit_rc": str(kit_rc), "base": base, "points": meta}, indent=1))
    return meta


def read_grid(path):
    pts = {}
    for ln in Path(path).read_text().splitlines():
        f = ln.split()
        if len(f) == 5 and not ln.startswith("#"):
            pts[f[0]] = dict(zip(KEYS, (float(x) for x in f[1:])))
    return pts


def score(p, g, top):
    """RMS / median / WNS gap of placement dump p against GRT dump g over the top worst g endpoints"""
    p, g = tt_corr.setup_only(p), tt_corr.setup_only(g)
    order = sorted(g, key=lambda k: g[k]["slack"])[:top]
    keys = [k for k in order if k in p]
    if not keys:
        return None
    gaps = [p[k]["slack"] - g[k]["slack"] for k in keys]
    wns_p, wns_g = tt_corr.worst(p), tt_corr.worst(g)
    return {"n": len(keys), "rms": round(math.sqrt(sum(x * x for x in gaps) / len(gaps)), 2),
            "mean": round(statistics.fmean(gaps), 2), "median": round(tt_corr.pct(gaps, 0.5), 2),
            "p90": round(tt_corr.pct(gaps, 0.9), 2), "p10": round(tt_corr.pct(gaps, 0.1), 2),
            "wns_p": wns_p, "wns_g": wns_g, "wns_gap": round(wns_p - wns_g, 2)}


TAIL_PS = 20.0


def objective(s, tail=TAIL_PS):
    """the CTS repair fixes what the estimate shows, so after it the GRT gap is set by the OPTIMISTIC tail of the estimate: a point whose
    p90 gap (estimate slack - GRT slack over the top endpoints) is above `tail` ps is penalised 10x per ps; among the rest the most
    centred median wins (a pessimistic estimate costs cells, not closure)"""
    return 10.0 * max(s["p90"] - tail, 0.0) + abs(s["median"])


def fit(ref, grid_path, prefix, top, tail=TAIL_PS):
    g, _ = tt_corr.load(ref)
    pts = read_grid(grid_path)
    meta = {}
    mj = Path(str(grid_path) + ".json")
    if mj.is_file():
        meta = json.loads(mj.read_text())
    rows = {}
    for tag in pts:
        f = Path(f"{prefix}.{tag}")
        if not f.is_file():
            continue
        s = score(tt_corr.load(f)[0], g, top)
        if s:
            s["values"] = pts[tag]
            if tag in meta.get("points", {}):
                s["scales"] = meta["points"][tag]
            rows[tag] = s
    if not rows:
        raise SystemExit(f"rc_wire_cal fit: no grid dump {prefix}.<tag> matched {ref}")
    best = min(rows, key=lambda t: (objective(rows[t], tail), rows[t]["rms"]))
    for t in rows:
        rows[t]["objective"] = round(objective(rows[t], tail), 2)
    return {"schema": SCHEMA, "mode": "fit", "ref": str(ref), "grid": str(grid_path), "top": top, "tail_ps": tail, "best": best,
            "base": meta.get("base"), "points": rows}


def load_cal(path):
    p = Path(path)
    if not p.is_file():
        return {"schema": SCHEMA, "version": 0, "basis": "", "dies": {}}
    d = json.loads(p.read_text())
    if d.get("schema") != SCHEMA:
        raise SystemExit(f"rc_wire_cal: {path} schema {d.get('schema')!r} != {SCHEMA}")
    return d


def _key(sc):
    return tuple(round(float(sc[k]), 4) for k in KEYS)


def joint(fits):
    """the die's scales when its kits were fitted on a shared grid: the grid point (by scales) scored on EVERY kit whose worst-kit
    objective is lowest (ties: mean RMS) -- a measured point, never an interpolation.  None when no point is common to all fits."""
    per = []
    for f in fits:
        m = {}
        for r in f.get("points", {}).values():
            if r.get("scales"):
                m[_key(r["scales"])] = r
        per.append(m)
    if not per or not all(per):
        return None
    common = set(per[0]).intersection(*per[1:])
    if not common:
        return None
    tail = [float(f.get("tail_ps", TAIL_PS)) for f in fits]
    best = min(common, key=lambda c: (max(objective(m[c], tl) for m, tl in zip(per, tail)),
                                      statistics.fmean(m[c]["rms"] for m in per), c))
    return dict(zip(KEYS, best))


def build(die, fits, cal_path, note, default):
    cal = load_cal(cal_path)
    kits, scs, fits_data = [], [], []
    for fp in fits:
        f = json.loads(Path(fp).read_text())
        fits_data.append(f)
        b = f["points"][f["best"]]
        sc = b.get("scales")
        if not sc:
            base = f.get("base") or {}
            if not base:
                raise SystemExit(f"rc_wire_cal build: {fp} has no scales and no base values")
            sc = {k: b["values"][k] / base[k] for k in KEYS}
        scs.append(sc)
        kits.append({"fit": str(fp), "ref": f["ref"], "best": f["best"], "scales": sc,
                     **{k: b[k] for k in ("n", "rms", "mean", "median", "p90", "wns_gap")}})
    med, how = joint(fits_data), "joint"
    if med is None:
        med, how = {k: round(statistics.median(s[k] for s in scs), 4) for k in KEYS}, "median"
    for kt, f in zip(kits, fits_data):
        at = [r for r in f.get("points", {}).values() if r.get("scales") and _key(r["scales"]) == _key(med)]
        kt["at_pick"] = {k: at[0][k] for k in ("rms", "median", "p90", "wns_gap")} if at else None
    cal["version"] = int(cal.get("version", 0)) + 1
    cal["basis"] = ("placement set_wire_rc fitted to the GRT TT gate (estimate_parasitics -global_routing on the kit layer table with "
                    "OT_RC_SIGNAL x die scale) on the same 5_1_grt DB; scales are relative to the kit setRC_rcx.tcl set_wire_rc")
    cal.setdefault("dies", {})[die] = {"scales": med, "pick": how, "default": bool(default), "kits": kits, "note": note or "",
                                       "version": cal["version"]}
    Path(cal_path).write_text(json.dumps(cal, indent=1, sort_keys=True) + "\n")
    return cal


def die_entry(cal, die):
    e = cal.get("dies", {}).get(die)
    if not e:
        return None
    sc = e.get("scales", {})
    for k in KEYS:
        v = sc.get(k)
        if not isinstance(v, (int, float)) or not 0.2 <= v <= 5.0:
            raise SystemExit(f"rc_wire_cal: die {die} scale {k}={v!r} outside 0.2..5 (refused)")
    return e


def emit_text(cal, die, kit_rc):
    e = die_entry(cal, die)
    if e is None:
        return None
    base = kit_wire_rc(kit_rc)
    v = {k: base[k] * e["scales"][k] for k in KEYS}
    return "\n".join([
        f"# rc_wire_cal.tcl (TOOL-RCCAL, rc_wire_cal.json v{cal.get('version')} die {die} entry v{e.get('version')}): placement-basis",
        "# set_wire_rc fitted to the GRT TT gate; sourced by tt_setup_repair.tcl after the kit table (OT_RC_WIRE_CAL_TCL).",
        "# scales vs the kit table: " + " ".join(f"{k} x{e['scales'][k]:g}" for k in KEYS),
        f"set_wire_rc -signal -resistance {v['r_signal']:.6E} -capacitance {v['c_signal']:.6E}",
        f"set_wire_rc -clock -resistance {v['r_clock']:.6E} -capacitance {v['c_clock']:.6E}",
        ""])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("grid")
    g.add_argument("--kit-rc", required=True)
    g.add_argument("--points", required=True)
    g.add_argument("--out", required=True)
    f = sub.add_parser("fit")
    f.add_argument("--ref", required=True)
    f.add_argument("--grid", required=True)
    f.add_argument("--prefix", required=True)
    f.add_argument("--top", type=int, default=500)
    f.add_argument("--tail", type=float, default=TAIL_PS)
    f.add_argument("--json")
    b = sub.add_parser("build")
    b.add_argument("--die", required=True)
    b.add_argument("--fit", action="append", required=True)
    b.add_argument("--cal", default=str(CAL_FILE))
    b.add_argument("--note", default="")
    b.add_argument("--default", action="store_true")
    e = sub.add_parser("emit")
    e.add_argument("--cal", default=str(CAL_FILE))
    e.add_argument("--die", required=True)
    e.add_argument("--kit-rc", required=True)
    e.add_argument("--out", required=True)
    s = sub.add_parser("show")
    s.add_argument("--cal", default=str(CAL_FILE))
    a = ap.parse_args(argv)
    if a.cmd == "grid":
        for tag, sc in grid(a.kit_rc, a.points, a.out).items():
            print(tag, sc)
    elif a.cmd == "fit":
        r = fit(a.ref, a.grid, a.prefix, a.top, a.tail)
        for tag, s in sorted(r["points"].items(), key=lambda kv: kv[1]["objective"]):
            print(f"RC_WIRE_CAL_FIT {tag} obj {s['objective']} rms {s['rms']} mean {s['mean']} median {s['median']} p90 {s['p90']} wns_gap {s['wns_gap']} "
                  f"scales {s.get('scales')}{' BEST' if tag == r['best'] else ''}")
        if a.json:
            Path(a.json).write_text(json.dumps(r, indent=1))
    elif a.cmd == "build":
        cal = build(a.die, a.fit, a.cal, a.note, a.default)
        print(f"RC_WIRE_CAL v{cal['version']} {a.die} {cal['dies'][a.die]['scales']} default {cal['dies'][a.die]['default']}")
    elif a.cmd == "emit":
        t = emit_text(load_cal(a.cal), a.die, a.kit_rc)
        if t is None:
            print(f"RC_WIRE_CAL no entry for die {a.die}: nothing written")
            return 1
        Path(a.out).write_text(t)
        print(f"RC_WIRE_CAL wrote {a.out}")
    else:
        cal = load_cal(a.cal)
        print(f"rc_wire_cal v{cal.get('version')}")
        for d, e in sorted(cal.get("dies", {}).items()):
            print(f"  {d}: {e['scales']} default {e.get('default')} kits {len(e.get('kits', []))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

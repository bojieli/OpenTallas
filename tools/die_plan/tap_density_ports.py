#!/usr/bin/env python3
"""Plan clock ports by measured sink density (COORD ruling d34f1750 item 2).

tap_assign cannot hold a heavy tap to a small box when the plan has too few ports where the registers are dense.  This row
takes the placed sinks from a kit's tap_assign_dump.tsv, gives each to its nearest port of THIS plan (the kit's nearest
split; the dump's own ports may be another plan's), finds each HEAVY tap (>= half the target load)
whose sinks do not fit a BOX_WH um box at the target, cuts its sinks into compact equal parts (recursive bisection) and adds
one plan port at the median of each part that no existing port already serves.  Ports are legalised by the same rule the
bind uses and appended after the existing ones, so no tap is renamed.  An unused port stays unloaded.

Row-script use (row_gate):  --row 'script:tap_density_ports.py::{in} {out} {report} --dump TYPE=dump.tsv [--cap TYPE=N]'
"""
import argparse
import json
import math
import os
import sys
from pathlib import Path

BOX_WH_UM = 120.0       # box W+H at which a heavy tap's predicted insertion is level with a light one (latency model)
MIN_FIT = 200           # never cut a part below this many sinks (a sparse heavy tap must not become many tiny taps)
REUSE_UM = 20.0         # an existing port this close to a part's median already serves the part
MAX_SNAP_UM = 60.0      # a wanted port whose legal site is farther than this is dropped and reported
TARGET_FRAC = 0.85      # target load = TARGET_FRAC * cap (tap_assign's convention)


def heavy_parts(sinks, tap_of, target, box=BOX_WH_UM, min_fit=MIN_FIT):
    """sinks [(x, y)], tap_of [tap name] -> [(tap, n, w+h, [part, ...])] for each heavy tap needing more than one port."""
    per = {}
    for p, t in zip(sinks, tap_of):
        per.setdefault(t, []).append(p)
    out = []
    for t in sorted(per, key=lambda k: (-len(per[k]), k)):
        pts = per[t]
        n = len(pts)
        if n < 0.5 * target:
            continue
        w = max(x for x, _ in pts) - min(x for x, _ in pts)
        h = max(y for _, y in pts) - min(y for _, y in pts)
        if w + h <= box and n <= target:
            continue
        fit = min(target, n / max(w * h, 1.0) * (box / 2.0) ** 2) if w + h > box else target
        k = math.ceil(n / max(fit, min(min_fit, target)))
        if k > 1:
            out.append((t, n, w + h, bisect(pts, k)))
    return out


def bisect(pts, k):
    """cut pts into k parts of near-equal size, always across the longer side of the box."""
    if k <= 1 or len(pts) <= 1:
        return [pts]
    xs = [x for x, _ in pts]
    ys = [y for _, y in pts]
    axis = 0 if max(xs) - min(xs) >= max(ys) - min(ys) else 1
    s = sorted(pts, key=lambda p: (p[axis], p[1 - axis]))
    k0 = k // 2
    cut = round(len(s) * k0 / k)
    return bisect(s[:cut], k0) + bisect(s[cut:], k - k0)


def median(pts):
    xs = sorted(x for x, _ in pts)
    ys = sorted(y for _, y in pts)
    return xs[len(xs) // 2], ys[len(ys) // 2]


def pick_ports(parts, taken, legalize, reuse=REUSE_UM, max_snap=MAX_SNAP_UM, budget=None):
    """one port per part, largest first -> (new [(x, y)], stats).  taken = existing port sites; legalize(x, y, taken) -> (x, y)."""
    new, stats = [], dict(wanted=0, served=0, dropped=[])
    all_parts = sorted((q for _, _, _, qs in parts for q in qs), key=lambda q: (-len(q), median(q)))
    for q in all_parts:
        cx, cy = median(q)
        stats["wanted"] += 1
        if any(max(abs(cx - a), abs(cy - b)) <= reuse for a, b in list(taken) + new):
            stats["served"] += 1
            continue
        if budget is not None and len(new) >= budget:
            stats["dropped"].append([round(cx, 3), round(cy, 3), len(q), "budget"])
            continue
        try:
            x, y = legalize(cx, cy, list(taken) + new)
        except ValueError as e:
            stats["dropped"].append([round(cx, 3), round(cy, 3), len(q), str(e)[:80]])
            continue
        x, y = round(float(x), 4), round(float(y), 4)
        if abs(x - cx) + abs(y - cy) > max_snap:
            stats["dropped"].append([round(cx, 3), round(cy, 3), len(q), "snap"])
            continue
        new.append((x, y))
    return new, stats


def nearest(sinks, ports):
    """[(x, y)], [(name, x, y)] -> nearest port name per sink (Manhattan, ties to the earlier port)."""
    return [min(ports, key=lambda t: abs(t[1] - x) + abs(t[2] - y))[0] for x, y in sinks]


def add_ports(raw, plan_path, tn, dump, cap=None, box=BOX_WH_UM, budget=None):
    """mutate raw[partition_types][tn].clock -> report row."""
    import schema
    import tap_assign
    import tap_split
    from tap_class_census import kit_gate

    P = schema.Plan(raw, str(plan_path))
    tile = raw["partition_types"][tn]
    clock = tile["clock"]
    mode = clock.get("tap_mode", "grid")
    if mode not in ("grid", "grid+explicit", "explicit", "density"):
        raise ValueError(f"{tn}: tap_mode {mode} is not handled")
    cap = cap or kit_gate(tile)[0]
    target = int(TARGET_FRAC * cap)
    d = tap_assign.read_dump(dump)
    w, h = tile["outline_um"]
    if d["die"] is None or abs(d["die"][2] - d["die"][0] - w) > 1.0 or abs(d["die"][3] - d["die"][1] - h) > 1.0:
        raise ValueError(f"{tn}: dump die area {d['die']} does not match the plan outline {w} x {h}")
    x0, y0 = d["die"][0], d["die"][1]
    sinks = [(s[1] - x0, s[2] - y0) for s in d["sinks"]]
    core = [(x, y) for _, x, y, _ in schema.core_taps(P, tn)]
    if mode == "explicit":
        sites = tap_split.explicit_taps(clock)

        def legalize(x, y, taken):
            return tap_split.explicit_legalize(tile, x, y, taken + core)
    else:
        sites = [(r[0], r[1], r[2]) for r in schema.tap_grid(P, tn)]

        def legalize(x, y, taken):
            return schema.tap_clear(tile, x, y, taken + core, strict=True)[:2]
    old = [(float(x), float(y)) for _, x, y in sites]
    parts = heavy_parts(sinks, nearest(sinks, [(n, float(x), float(y)) for n, x, y in sites]), target, box)
    new, stats = pick_ports(parts, old, legalize, budget=budget)
    key = "taps" if mode == "explicit" else "added_taps"
    rows = [dict(name=f"clk_t{len(sites) + i}", xy=[x, y]) for i, (x, y) in enumerate(new)]
    if rows:
        clock[key] = list(clock.get(key) or []) + rows
        if mode == "grid":
            clock["tap_mode"] = "grid+explicit"
    return dict(type=tn, mode=mode, cap=cap, target=target, box_wh_um=box, basis="nearest plan port", sites=[[n, float(x), float(y)] for n, x, y in sites], sinks=len(sinks), ports_before=len(sites),
                ports_added=len(rows), heavy_taps=len(parts), heavy_sinks=sum(n for _, n, _, _ in parts), new=rows, **stats)


def write_eval_dump(src, dst, ports):
    """copy of the dump with its T lines replaced by ports [(name, x, y)] (type frame) and every sink re-assigned to its nearest
    one, for an offline tap_assign.py report --kit of a plan the dump was not placed with."""
    lines = Path(src).read_text().splitlines()
    d = [ln.split("\t") for ln in lines if ln.startswith("D\t")][0]
    x0, y0 = float(d[1]), float(d[2])
    abs_ports = [(n, x + x0, y + y0) for n, x, y in ports]
    out, done = [], False
    for ln in lines:
        p = ln.split("\t")
        if p[0] == "T":
            if not done:
                out += [f"T\t{n}\t{x:.3f}\t{y:.3f}" for n, x, y in abs_ports]
                done = True
            continue
        if p[0] == "F" and len(p) >= 3 and p[2] not in {n for n, _, _ in abs_ports}:
            continue                                    # a cohort pinned to a port the judged plan does not have
        if p[0] == "S" and len(p) >= 6:
            p[5] = nearest([(float(p[3]), float(p[4]))], abs_ports)[0]
            ln = "\t".join(p)
        out.append(ln)
    Path(dst).write_text("\n".join(out) + "\n")


def pairs(items, what):
    out = {}
    for s in items or []:
        k, sep, v = s.partition("=")
        if not sep or not k or not v:
            raise ValueError(f"{what}: expected TYPE=VALUE, got {s!r}")
        out[k] = v
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("report")
    ap.add_argument("--dump", action="append", required=True, metavar="TYPE=TSV")
    ap.add_argument("--cap", action="append", metavar="TYPE=N", help="tap load cap the kit applies (default: the plan's)")
    ap.add_argument("--box-um", type=float, default=BOX_WH_UM)
    ap.add_argument("--budget", type=int, help="most new ports per type")
    ap.add_argument("--eval-dir", help="write TYPE.tsv dumps with the new ports added")
    a = ap.parse_args(argv)
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    sys.path.insert(0, os.environ.get("OT_DIE_PLAN_TOOLS") or here)
    import row_normalize

    dumps, caps = pairs(a.dump, "--dump"), pairs(a.cap, "--cap")
    plan_in = Path(a.plan_in).resolve()
    raw = json.loads(plan_in.read_text())
    out = {}
    with row_normalize.in_tree(os.getcwd()):
        for tn, dump in sorted(dumps.items()):
            if tn not in raw["partition_types"]:
                raise SystemExit(f"{tn}: not a partition type of {plan_in.name}")
            out[tn] = add_ports(raw, plan_in, tn, dump, int(caps[tn]) if tn in caps else None, a.box_um, a.budget)
            if a.eval_dir:
                Path(a.eval_dir).mkdir(parents=True, exist_ok=True)
                before = out[tn]["sites"]
                write_eval_dump(dump, Path(a.eval_dir) / f"{tn}.before.tsv", before)
                write_eval_dump(dump, Path(a.eval_dir) / f"{tn}.after.tsv",
                                before + [[r["name"], *r["xy"]] for r in out[tn]["new"]])
            print(f"TAP_DENSITY_PORTS {tn}: ports {out[tn]['ports_before']} +{out[tn]['ports_added']} (heavy taps {out[tn]['heavy_taps']}, "
                  f"wanted {out[tn]['wanted']}, served {out[tn]['served']}, dropped {len(out[tn]['dropped'])})")
    Path(a.plan_out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    changed = sorted(tn for tn, r in out.items() if r["ports_added"])        # row_gate: reset re-pick + tap-offset cover for these
    Path(a.report).write_text(json.dumps(dict(tap_types=changed, tap_density_ports=out), indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

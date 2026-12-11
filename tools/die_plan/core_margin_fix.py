#!/usr/bin/env python3
"""core_margin_fix.py PLAN OUT SPEC.json --audit AUDIT.py   (KV-AREA-HUB 12-10; PV plan-audit fix loop)

The plan audit (PLACE-KV audit.py: EDGE-MARGIN, NARROW-CHANNEL, SEAT-UNDER-CORE, RELAY-UNDER-CORE, OVERLAP, TAP-ON-CORE) names defects of a type
body; this tool fixes them without touching any outline or partition origin:
  1. apply_moves: SPEC {type: {move: {inst: [dx, dy]}, bands: {band: [dx, dy]}}} moves hard-core origins and the landing band rects that follow them
     (every 4-number list equal to the old band rect in the type's clock section);
  2. unstack: clock taps that a moved core now covers (core box + 8.64 halo) move to the nearest legal point; relay sites and internal-station seats that lie under a core (closed box) go to the nearest point outside every core, on the 0.27 um row grid;
  3. loop (max rounds): audit the type through the injected audit function; a NARROW-CHANNEL between a moved landing macro (cl_*) and a neighbour is
     widened by moving the other landing macro away by the deficit (4.32 um grid); repeat until no blocking defect.
Returns the new plan and a per-type report (relays / seats moved, max displacement, rounds, defects left)."""
import argparse
import copy
import json
import math
import re
import subprocess
import sys
from pathlib import Path

GRID = 0.27
STEP = 4.32
BLOCK = re.compile(r"(NARROW-CHANNEL|EDGE-MARGIN|OVERLAP|SEAT-UNDER-CORE|TAP-ON-CORE|RELAY-UNDER-CORE)")


def shift_rects(o, old, dx, dy):
    n = 0
    items = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()
    for k, v in list(items):
        if isinstance(v, list) and len(v) == 4 and all(isinstance(q, (int, float)) for q in v) and all(abs(a - b) < 2e-3 for a, b in zip(v, old)):
            o[k] = [round(v[0] + dx, 4), round(v[1] + dy, 4), round(v[2] + dx, 4), round(v[3] + dy, 4)]
            n += 1
        else:
            n += shift_rects(v, old, dx, dy)
    return n


def apply_moves(plan, spec):
    new = copy.deepcopy(plan)
    for tn, d in spec.items():
        t = new["partition_types"][tn]
        for h in t["hard_cores"]:
            if h["inst"] in d.get("move", {}):
                dx, dy = d["move"][h["inst"]]
                h["origin_um"] = [round(h["origin_um"][0] + dx, 4), round(h["origin_um"][1] + dy, 4)]
        for bn, (dx, dy) in (d.get("bands") or {}).items():
            old = plan["partition_types"][tn]["clock"]["landing_contract"]["bands"][bn]["rect_um"]
            shift_rects(t["clock"], old, dx, dy)
    return new


def boxes(t):
    return [(h["inst"], h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0], h["origin_um"][1] + h["outline_um"][1]) for h in t["hard_cores"]]


def inside(p, b):
    return b[1] <= p[0] <= b[3] and b[2] <= p[1] <= b[4]


def push(p, bs, W, H):
    for _ in range(4):
        hit = [b for b in bs if inside(p, b)]
        if not hit:
            return p
        b = hit[0]
        cand = sorted([(p[0] - b[1], (b[1] - GRID, p[1])), (b[3] - p[0], (b[3] + GRID, p[1])), (p[1] - b[2], (p[0], b[2] - GRID)), (b[4] - p[1], (p[0], b[4] + GRID))], key=lambda z: z[0])
        for _, q in cand:
            q = (round(math.floor(q[0] / GRID + 0.5) * GRID, 3), round(math.floor(q[1] / GRID + 0.5) * GRID, 3))
            if 0 < q[0] < W and 0 < q[1] < H and not any(inside(q, bb) for bb in bs if bb is not b):
                p = q
                break
    return p


def unstack(t):
    W, H = t["outline_um"]
    bs = boxes(t)
    n = ns = 0
    far = 0.0
    for name, xy in (t.get("relay_sites") or {}).items():
        q = push(list(xy), bs, W, H)
        if q != list(xy):
            far = max(far, abs(q[0] - xy[0]) + abs(q[1] - xy[1]))
            t["relay_sites"][name] = [q[0], q[1]]
            n += 1
    for s in t.get("internal_stations") or []:
        regs = s.get("regs_um") or []
        for i, r in enumerate(regs):
            q = push(list(r), bs, W, H)
            if q != list(r):
                far = max(far, abs(q[0] - r[0]) + abs(q[1] - r[1]))
                regs[i] = [q[0], q[1]]
                ns += 1
    return n, ns, far


TAP_CLEAR = 8.64


def unstack_taps(t, clear=TAP_CLEAR):
    """clock added_taps / explicit taps (xy) must stay outside every core box grown by `clear` (taps.py: outline / halo / spacing); a tap a moved core now
    covers goes to the nearest legal point (outside the grown boxes, inside the outline by `clear`, not within `clear` of another tap on both axes)"""
    W, H = t["outline_um"]
    bs = [(b[0], b[1] - clear, b[2] - clear, b[3] + clear, b[4] + clear) for b in boxes(t)]
    ck = t.get("clock") or {}
    taps = [x for k in ("added_taps", "taps") for x in (ck.get(k) or []) if isinstance(x, dict) and x.get("xy")]
    n = 0
    far = 0.0
    for tp in taps:
        x, y = tp["xy"]
        if not any(b[1] < x < b[3] and b[2] < y < b[4] for b in bs):
            continue
        b = next(b for b in bs if b[1] < x < b[3] and b[2] < y < b[4])
        cand = sorted([(x - b[1], (b[1], y)), (b[3] - x, (b[3], y)), (y - b[2], (x, b[2])), (b[4] - y, (x, b[4]))], key=lambda z: z[0])
        for _, q in cand:
            q = (round(q[0], 3), round(q[1], 3))
            ok = clear <= q[0] <= W - clear and clear <= q[1] <= H - clear and not any(bb[1] < q[0] < bb[3] and bb[2] < q[1] < bb[4] for bb in bs) \
                and not any(o is not tp and abs(q[0] - o["xy"][0]) < clear and abs(q[1] - o["xy"][1]) < clear for o in taps)
            if ok:
                far = max(far, abs(q[0] - x) + abs(q[1] - y))
                tp["xy"] = [q[0], q[1]]
                n += 1
                break
    return n, far


def widen(t, defects):
    """NARROW-CHANNEL 'a|b axis x|y gap g pins n need m' between landing macros: move the one the spec did not move away by the deficit"""
    moved = False
    for x in defects:
        m = re.match(r"NARROW-CHANNEL (\S+)\|(\S+) axis (\w) gap ([\d.]+) pins \d+ need ([\d.]+)", x)
        if not m:
            continue
        a, b, ax, gap, need = m[1], m[2], m[3], float(m[4]), float(m[5])
        for inst in (a, b):
            if inst.startswith("cl_"):
                h = next(h for h in t["hard_cores"] if h["inst"] == inst)
                o = next(h for h in t["hard_cores"] if h["inst"] == (b if inst == a else a))
                i = 0 if ax == "x" else 1
                k = math.ceil((need - gap) / STEP) * STEP
                sgn = 1 if h["origin_um"][i] > o["origin_um"][i] else -1
                h["origin_um"][i] = round(h["origin_um"][i] + sgn * k, 4)
                moved = True
                break
    return moved


def fix(plan, spec, audit, rounds=5):
    """audit(plan_dict, type_name) -> list of defect strings (the plan audit's blocking lines); -> (new plan, report)"""
    new = apply_moves(plan, spec)
    rep = {}
    for tn in spec:
        t = new["partition_types"][tn]
        r = dict(relays=0, seats=0, far=0.0, rounds=0)
        d = []
        for rnd in range(rounds):
            a, b, f = unstack(t)
            nt, ft = unstack_taps(t)
            r["taps"] = r.get("taps", 0) + nt
            f = max(f, ft)
            r["relays"] += a
            r["seats"] += b
            r["far"] = max(r["far"], f)
            d = [x for x in audit(new, tn) if BLOCK.match(x)]
            r["rounds"] = rnd + 1
            if not widen(t, [x for x in d if x.startswith("NARROW-CHANNEL")]):
                break
        r["defects"] = d
        rep[tn] = r
    return new, rep


def file_audit(audit_py, tmp="/tmp/core_margin_fix_audit"):
    def run(plan, tn):
        Path(tmp).mkdir(parents=True, exist_ok=True)
        p = Path(tmp) / "plan.json"
        p.write_text(json.dumps(plan))
        r = subprocess.run([sys.executable, "-I", audit_py, str(p), tmp, tn], capture_output=True, text=True, cwd=str(Path(audit_py).resolve().parent))
        return [l.strip()[2:] for l in (r.stdout + r.stderr).splitlines() if l.startswith("   - ")]
    return run


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("spec"); ap.add_argument("--audit", required=True)
    a = ap.parse_args(argv)
    new, rep = fix(json.loads(Path(a.plan).read_text()), json.loads(Path(a.spec).read_text()), file_audit(a.audit))
    Path(a.out).write_text(json.dumps(new, indent=1) + "\n")
    Path(a.out + ".rep.json").write_text(json.dumps(rep, indent=1) + "\n")
    bad = {t: r["defects"] for t, r in rep.items() if r["defects"]}
    print("CORE_MARGIN_FIX types", len(rep), "left with defects", len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

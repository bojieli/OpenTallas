#!/usr/bin/env python3
"""landing_pin_separate (DIE-S1-OTHERS 12-06): slide colliding landing-contract pin seats of a partition type apart.

A die kit abstract (die_trial) gives each clock.landing_contract.pins[] seat a rectangle.  Two seats of one type on the same
layer whose rectangles touch are two die nets shorted by construction (KV hub_C / Wi / Wo / Ei: 35 pairs, tiles.py DRD_FAIL
"touching pins on different nets").  Rectangles are read from the kit LEF of the type, so the test is the one the kit applies.
Only landing-contract seats move, by the smallest shift along the long axis of the rectangle that leaves --gap-um to every pin
rectangle of the type already placed on that layer; the order along the track is kept.

  landing_pin_separate.py PLAN.json KIT/abstracts OUT.json [--gap-um 0.24] [--types a,b]   -> OUT.json, OUT.json.moves.json
"""
import argparse
import bisect
import json
import os
import re
from decimal import Decimal as D

PIN = re.compile(r"(?ms)^  PIN (\S+)\s*$(.*?)^  END \1\s*$")
STEP = D("0.016")
UNRESOLVED = []


def lef_rects(text):
    out = {}
    for m in PIN.finditer(text):
        if re.search(r"USE (POWER|GROUND)", m.group(2)):        # supply stripes are the power plan, not a seat
            continue
        layer = None
        for line in m.group(2).splitlines():
            s = line.split()
            if s[:1] == ["LAYER"]:
                layer = s[1]
            elif s[:1] == ["RECT"]:
                out.setdefault(m.group(1), []).append((layer,) + tuple(D(v) for v in s[1:5]))
    return out


def _sweep(items, movable_single, gap, lo, hi, clo, chi):
    """one pass along +axis over items sorted by lo; returns ({pin: shift}, [(fixed, seat)], max hi reached by a moved seat)"""
    shifts, unresolved, top = {}, [], None
    placed = []                                                 # (cross lo, cross hi, lo, hi, pin, movable) after shifts
    for p, r in items:
        can = p in movable_single
        placed = [q for q in placed if q[3] + gap > r[lo]]      # sorted by lo: older pins below cannot collide again
        shift, again = D(0), True
        while again:
            again = False
            for q in placed:
                if r[clo] < q[1] + gap and q[0] < r[chi] + gap and r[lo] + shift < q[3] + gap and q[2] < r[hi] + shift + gap:
                    if not can:
                        if q[5]:
                            unresolved.append((p, q[4]))        # a fixed pin after a seat already placed: listed, not moved
                        break                                   # two fixed pins: not this tool's class
                    shift, again = q[3] + gap - r[lo], True
        if shift:
            shift = (shift / STEP).to_integral_value(rounding="ROUND_CEILING") * STEP
            shifts[p] = shift
            top = r[hi] + shift if top is None else max(top, r[hi] + shift)
        placed.append((r[clo], r[chi], r[lo] + shift, r[hi] + shift, p, can))
    return shifts, unresolved, top


def separate(rects, movable, gap, size=None, margin=D("0.3")):
    """rects {pin: [(layer, x0, y0, x1, y1)]} -> {pin: (dx, dy)} for the movable single-rectangle pins.  Each track (pins whose
    cross-track spans are within gap of a seat) is swept upward; when a moved seat would leave the outline (size = (w, h), less
    margin) the track is swept downward instead; a track that fits neither way is listed in UNRESOLVED and left as it is."""
    moves = {}
    single = {p for p in movable if p in rects and len(rects[p]) == 1}
    by = {}
    for pin, rs in rects.items():
        for r in rs:
            by.setdefault((r[0], r[4] - r[2] >= r[3] - r[1]), []).append((pin, r))
    for (_layer, vertical), items in sorted(by.items()):
        lo, hi, clo, chi = (2, 4, 1, 3) if vertical else (1, 3, 2, 4)
        limit = None if size is None else size[1 if vertical else 0]
        spans = sorted((r[clo] - gap, r[chi] + gap) for p, r in items if p in single)
        if not spans:
            continue
        merged = [list(spans[0])]
        for x0, x1 in spans[1:]:
            if x0 <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], x1)
            else:
                merged.append([x0, x1])
        starts = [m[0] for m in merged]
        tracks = {}
        for p, r in items:                                      # only pins on a track some seat can reach matter
            k = bisect.bisect_right(starts, r[chi]) - 1
            if k >= 0 and merged[k][1] > r[clo]:
                tracks.setdefault(k, []).append((p, r))
        for k, tr in sorted(tracks.items()):
            tr.sort(key=lambda t: (t[1][lo], t[1][hi], t[0]))
            sh, unres, top = _sweep(tr, single, gap, lo, hi, clo, chi)
            sign = 1
            if limit is not None and top is not None and top > limit - margin:
                mir = [(p, tuple(-v if j in (lo, hi) else v for j, v in enumerate(r))) for p, r in tr]
                mir = [(p, tuple(r[hi] if j == lo else r[lo] if j == hi else v for j, v in enumerate(r))) for p, r in mir]
                mir.sort(key=lambda t: (t[1][lo], t[1][hi], t[0]))
                sh2, unres2, top2 = _sweep(mir, single, gap, lo, hi, clo, chi)
                if top2 is not None and -top2 < margin:
                    UNRESOLVED.append(("track-full", tr[0][0]))
                    continue
                sh, unres, sign = sh2, unres2, -1
            UNRESOLVED.extend(unres)
            for p, d in sh.items():
                moves[p] = (D(0), sign * d) if vertical else (sign * d, D(0))
    return moves


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("abstracts")
    ap.add_argument("out")
    ap.add_argument("--gap-um", default="0.24")
    ap.add_argument("--types", default="")
    a = ap.parse_args()
    plan = json.load(open(a.plan))
    ledger = {}
    for tn, t in plan["partition_types"].items():
        if a.types and tn not in a.types.split(","):
            continue
        pins = ((t.get("clock") or {}).get("landing_contract") or {}).get("pins") or []
        if not pins:
            continue
        cand = [f for f in (os.path.join(a.abstracts, n + ".lef") for n in (t.get("module") or tn, tn + "_part", tn)) if os.path.exists(f)]
        if not cand:
            print("NO-LEF", tn)
            continue
        text = open(cand[0]).read()
        sz = re.search(r"(?m)^\s*SIZE (\S+) BY (\S+) ;", text)
        mv = separate(lef_rects(text), {p["name"] for p in pins}, D(a.gap_um), size=(D(sz.group(1)), D(sz.group(2))) if sz else None)
        for p in pins:
            if p["name"] in mv:
                dx, dy = mv[p["name"]]
                old = list(p["xy_um"])
                p["xy_um"] = [float(D(str(old[0])) + dx), float(D(str(old[1])) + dy)]
                ledger.setdefault(tn, []).append(dict(pin=p["name"], old=old, new=p["xy_um"]))
        if tn in ledger:
            print("MOVED", tn, len(ledger[tn]), "max um",
                  round(max(abs(m["new"][0] - m["old"][0]) + abs(m["new"][1] - m["old"][1]) for m in ledger[tn]), 3))
    json.dump(plan, open(a.out, "w"))
    json.dump(ledger, open(a.out + ".moves.json", "w"), indent=1)
    print("LANDING_PIN_SEPARATE types", len(ledger), "pins", sum(len(v) for v in ledger.values()), "unresolved", len(UNRESOLVED), UNRESOLVED[:5])


if __name__ == "__main__":
    main()

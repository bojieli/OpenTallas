#!/usr/bin/env python3
"""Offline third-tap search for a short path between two intact clock groups.

Run tap_seam_search.py INPUT.json > candidate.json. No kit or plan is edited.
See test_tap_seam_search.py for the input schema. Use one frozen assignment
throughout. Coordinates and distances are in um, timing in ps. Loads include
all sinks, including fixed sinks. A tap's box must bound *all* its sinks when
a span is enforced. Only explicitly enabled destinations may receive groups.

Groups are disjoint movable components, including all chain/coherence bonds.
Supply every incident path (also I/O, adjacent stages and reset checks), with
minimum TT setup and FF hold slack per directed pair. A null endpoint is
external/fixed. Each allowed sink/tap move needs lower and upper bounds on
the shift of clock arrival relative to baseline at TT and FF. Include CTS
variation in those bounds. Fixed arrival and data delays are held constant.
The coverage declaration is a caller assertion, not an STA completeness proof.
Always rerun CTS, TT/FF STA, reset, skew and routing checks before use.
"""
import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


def number(x):
    if type(x) not in (int, float) or not math.isfinite(x):
        raise ValueError("expected finite number")
    return x


def point(xy):
    x, y = xy
    return number(x), number(y)


def grow(box, points):
    xs, ys = zip(*points)
    if box is not None:
        a, b, c, d = map(number, box)
        if a > c or b > d:
            raise ValueError("inverted sink box")
        xs += (a, c)
        ys += (b, d)
    return min(xs), min(ys), max(xs), max(ys)


def search(data):
    if data.get("complete_incident_tt_ff") is not True:
        raise ValueError("require all incident TT and FF paths")
    radius = number(data["radius"])
    span = number(data["span"])
    margin = number(data["setup_margin"])
    cap = data["cap"]
    if type(cap) is not int or cap <= 0 or radius <= 0 or span < 0 or margin < 0:
        raise ValueError("invalid physical limit or margin")
    taps = data["taps"]
    regs = data["regs"]
    if not all(isinstance(k, str) and k for k in (*regs, *taps)):
        raise ValueError("empty or invalid identifier")
    groups = defaultdict(list)
    coords, loads, boxes, positions, owner = {}, {}, {}, {}, {}
    for t, row in taps.items():
        coords[t] = point(row["xy"])
        loads[t] = row["load"]
        if type(loads[t]) is not int or loads[t] < 0:
            raise ValueError("invalid load")
        boxes[t] = row.get("box")
        if span and loads[t] and boxes[t] is None:
            raise ValueError("missing sink box")
    for name, row in regs.items():
        positions[name] = point(row["xy"])
        owner[name] = row["tap"]
        group = row["group"]
        if not isinstance(group, str) or not group or owner[name] not in taps:
            raise ValueError("invalid group or tap")
        groups[group].append(name)
    for t, count in Counter(owner.values()).items():
        if count > loads[t]:
            raise ValueError("tap load omits movable sinks")
    if span:
        for name, xy in positions.items():
            box = boxes[owner[name]]
            if tuple(box) != grow(box, [xy]):
                raise ValueError("sink outside its initial box")

    incident = defaultdict(set)
    paths = data["paths"]
    for i, edge in enumerate(paths):
        a, b, setup, hold = edge
        number(setup)
        number(hold)
        for pin in (a, b):
            if pin is not None:
                if pin not in regs:
                    raise ValueError("unknown endpoint")
                incident[pin].add(i)
    if set(incident) != set(regs):
        raise ValueError("uncovered register")
    # Greedy, worst FF first. Lock a component once chosen. Recheck every
    # incident edge using both endpoints' accumulated shifts, even if one
    # endpoint was moved by an earlier choice.
    zero = (0, 0, 0, 0)
    shifts = {}
    moves = []
    skipped = Counter()
    for i in sorted(range(len(paths)), key=lambda k: (paths[k][3], k)):
        a, b, _, hold = paths[i]
        if a is None or b is None or hold >= 0 or owner[a] == owner[b]:
            continue
        keys = {regs[x]["group"] for x in (a, b)}
        members = sorted(v for g in keys for v in groups[g])
        if any(v in shifts for v in members):
            skipped["locked"] += 1
            continue
        old = Counter(owner[v] for v in members)
        touched = sorted(set().union(*(incident[v] for v in members)))
        points = [positions[v] for v in members]
        choices = []
        for t, (x, y) in coords.items():
            if t in old or taps[t].get("enabled") is not True or loads[t] + len(members) > cap:
                continue
            far = max(abs(x-u) + abs(y-v) for u, v in points)
            if far > radius:
                continue
            box = grow(boxes[t], points)
            if span and box[2]-box[0] + box[3]-box[1] > span:
                continue
            delta = {}
            for v in members:
                values = regs[v]["bounds"].get(t)
                if values is None:
                    break
                tl, th, fl, fh = map(number, values)
                if tl > th or fl > fh:
                    raise ValueError("inverted arrival interval")
                delta[v] = (tl, th, fl, fh)
            if len(delta) != len(members):
                continue
            for k in touched:
                src, dst, tt, ff = paths[k]
                launch = delta.get(src, shifts.get(src, zero))
                capture = delta.get(dst, shifts.get(dst, zero))
                setup = tt + capture[0] - launch[1]
                hold_next = ff + launch[2] - capture[3]
                if setup < margin or hold_next < min(0, ff):
                    break
                if k == i:
                    target = hold_next
            else:
                if target > hold:
                    choices.append(((-target, far, t), delta, box))
        if not choices:
            skipped["no_safe_third_tap"] += 1
            continue
        (negative, far, tap), delta, box = min(choices, key=lambda v: v[0])
        for t, count in old.items():
            loads[t] -= count
        loads[tap] += len(members)
        boxes[tap] = box  # never shrink donor boxes
        shifts.update(delta)
        moves.append(dict(path=i, members=members, tap=tap, max_um=far,
                          ff_before=hold, ff_lower=-negative))
    return dict(status="candidate_only", loads=loads, moves=moves, skipped=dict(skipped))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    raw = parser.parse_args().input.read_bytes()
    print(json.dumps(dict(search(json.loads(raw)), input_sha256=hashlib.sha256(raw).hexdigest()),
                     sort_keys=True, allow_nan=False))

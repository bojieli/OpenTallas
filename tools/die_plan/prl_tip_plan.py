"""Project guarded ASAP7 M4/M5 tip changes on one layer, in integer nm.

Use bars merged on each 48 nm track, with coordinates along the preferred
direction (y for M5). Supply both signal-only and pin-inclusive sections.
Each section maps a track center to sorted [start, end, start, end, ...].
A pair row names layer, overlap start and end, facing edges, then owners
on the lower and upper tracks (left and right on M5). Include every
1..43 nm overlap across a 24 nm gap in the pin-inclusive section.

Allowances map (track, endpoint) to (verified signal owner, available nm).
Omit fixed shapes and protected nets. Derive budgets from the same layout
including PG vias, wider straps and macro obstructions. Missing allowance
freezes that endpoint. Check both projections after planning and repeat
native and merged DRC, connectivity, extraction and timing after any edit.
This module never changes a layout or grants clearance.
"""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Pair:
    layer: str
    start: int
    end: int
    low: int
    high: int
    lower: str
    upper: str


def _validate(section):
    offset = next(iter(section), 0)
    for track, edges in section.items():
        if type(track) is not int or (track - offset) % 48:
            raise ValueError("off-grid track")
        if len(edges) % 2 or any(type(x) is not int for x in edges):
            raise ValueError("integer interval endpoints required")
        if any(a >= b for a, b in zip(edges, edges[1:])):
            raise ValueError("expected sorted disjoint merged intervals")


def _owner(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("nonblank string owner required")


def _check_signal(merged, signal, tips, allowances):
    """Signal metal may be covered by pins, never missing from the union."""
    named = {tip: owner for tip, (owner, _) in tips.items()}
    for tip, (owner, cap) in allowances.items():
        _owner(owner)
        if (not isinstance(tip, tuple) or len(tip) != 2
                or any(type(v) is not int for v in tip)
                or type(cap) is not int or cap < 0):
            raise ValueError(f"invalid allowance at {tip}")
        if named.setdefault(tip, owner) != owner:
            raise ValueError(f"inconsistent allowance at {tip}")
    for track, edges in signal.items():
        cover = merged.get(track, ())
        j = 0
        for i in range(0, len(edges), 2):
            start, end = edges[i], edges[i + 1]
            while j < len(cover) and cover[j + 1] <= start:
                j += 2
            if j == len(cover) or cover[j] > start or cover[j + 1] < end:
                raise ValueError(f"missing merged coverage at {track}, {start}")
            a = named.get((track, start))
            b = named.get((track, end))
            if a is not None and b is not None and a != b:
                raise ValueError(f"conflicting owners on signal bar at {track}, {start}")


def _tips(section, pair):
    """Orient the two opposing tips and reject stale or nested pairs."""
    p = pair
    _owner(p.lower)
    _owner(p.upper)
    if (p.layer not in ("M4", "M5")
            or any(type(v) is not int for v in (p.start, p.end, p.low, p.high))
            or p.high - p.low != 24 or not 0 < p.end - p.start < 44):
        raise ValueError(f"invalid adjacent-track pair {p}")
    bars = []
    for track, owner in ((p.low - 12, p.lower), (p.high + 12, p.upper)):
        edges = section.get(track, ())
        j = bisect_right(edges, p.start)
        if not j % 2 or edges[j] < p.end:
            raise ValueError(f"pair has no matching metal {p}")
        bars.append((edges[j-1], edges[j], track, owner))
    (a, b, t, first), (c, d, u, second) = sorted(bars)
    if not a < c == p.start < b == p.end < d:
        raise ValueError(f"pair does not match opposing tips {p}")
    # If either bar is itself too short, solving the tip distance alone
    # would overstate final overlap.
    if min(b - a, d - c) < 44:
        raise ValueError(f"short bar needs separate minimum-length repair {p}")
    return ((t, b), first), ((u, c), second)


def _facing(section, tip, direction):
    """Report shared growth budgets to the closest facing starts/ends."""
    track, pos = tip
    for other in (track - 48, track, track + 48):
        edges = section.get(other, ())
        if direction == 1:
            j = bisect_left(edges, pos)
            if j % 2:
                j += 1
        else:
            j = bisect_right(edges, pos) - 1
            if not j % 2:
                j -= 1
        if 0 <= j < len(edges):
            clearance = 48 if track == other else 40
            yield (other, edges[j]), max(0, abs(edges[j] - pos) - clearance)


def _check_projection(section, changes):
    """Fail closed on altered short runs, including pin-hidden signal ends."""
    for (track, pos), new in changes.items():
        edges = section[track]
        index = bisect_left(edges, pos) // 2 * 2
        a, b = edges[index:index+2]
        x = changes.get((track, a), a)
        y = changes.get((track, b), b)
        for other in (track - 48, track + 48):
            adjacent = section.get(other, ())
            # Adjacent tips can grow 43 nm toward this interval.
            j = bisect_left(adjacent, x - 43) // 2 * 2
            while j < len(adjacent) and adjacent[j] <= y + 43:
                c, d = adjacent[j:j+2]
                u = changes.get((other, c), c)
                v = changes.get((other, d), d)
                old = (max(a, c), min(b, d))
                current = (max(x, u), min(y, v))
                if 0 < current[1] - current[0] < 44 and current != old:
                    raise ValueError(f"unresolved overlap changed at {track}, {new}")
                j += 2


def _mask_key(name):
    _owner(name)
    # SPEF and timing names may omit DEF escapes. Overprotect ambiguous
    # aliases for exclusions only. Never use this key to assign ownership.
    key = name.replace(chr(92), "")
    _owner(key)
    return key


def plan(merged, signal, pairs, allowances, *, protected=()):
    """Return (sorted edits, residual pairs) for one layer.

    An edit is (track center, original tip, proposed tip, signal owner).
    The protected names override allowances. Matching strips backslashes
    from both sides conservatively, preserving exact names for edits.
    Residuals cover only declared pairs. No search for missing pairs is
    performed. Prefer shorter repairs, then physical order. A failed trial rolls back
    all changes it propagated. The greedy subset need not be optimal.
    """
    _validate(merged)
    _validate(signal)
    tips = {}
    requests = []
    seen = set()
    layer = None
    for pair in pairs:
        if layer is not None and layer != pair.layer:
            raise ValueError("mixed layers")
        layer = pair.layer
        (right, a), (left, b) = _tips(merged, pair)
        if pair in seen:
            raise ValueError(f"duplicate pair {pair}")
        seen.add(pair)
        for tip, meta in ((right, (a, 1)), (left, (b, -1))):
            if tips.setdefault(tip, meta) != meta:
                raise ValueError(f"inconsistent tip ownership at {tip}")
        requests.append((44 - pair.end + pair.start, pair, right, left))

    _check_signal(merged, signal, tips, allowances)
    if isinstance(protected, (str, bytes)):
        raise ValueError("expected a collection of protected names")
    excluded = {_mask_key(name) for name in protected}
    limits = {}
    conflicts = defaultdict(list)
    for tip, (owner, direction) in tips.items():
        track, pos = tip
        _, cap = allowances.get(tip, (owner, 0))
        if _mask_key(owner) in excluded:
            cap = 0
        edges = signal.get(track, ())
        j = bisect_left(edges, pos)
        if j == len(edges) or edges[j] != pos or j % 2 != (direction == 1):
            cap = 0
        for section in (merged, signal):
            for other, budget in _facing(section, tip, direction):
                cap = min(cap, budget)
                if other in tips and tips[other][1] == -direction:
                    conflicts[tip].append((other, budget))
        limits[tip] = cap

    # R + L >= need. A facing gap shared with R' imposes L <= gap - R'.
    # Propagate R >= need - gap + R' until the minimum rightward shifts
    # stabilize or exceed a cap. Every increase is an integer nm.
    dependencies = defaultdict(list)
    shifts = dict.fromkeys(tips, 0)

    def feasible(right, left, need):
        pending = [(right, need - limits[left])]
        for neighbor, gap in conflicts[left]:
            pending.append((right, need - gap + shifts[neighbor]))
        dependencies[left].append((right, need))
        previous = {}
        while pending:
            node, value = pending.pop()
            if value <= shifts[node]:
                continue
            if value > limits[node]:
                shifts.update(previous)
                dependencies[left].pop()
                return False
            previous.setdefault(node, shifts[node])
            shifts[node] = value
            for neighbor, gap in conflicts[node]:
                for target, minimum in dependencies.get(neighbor, ()):
                    pending.append((target, minimum - gap + value))
        return True

    blocked = []
    for need, pair, right, left in sorted(requests):
        if not feasible(right, left, need):
            blocked.append(pair)
    for left, deps in dependencies.items():
        shifts[left] = max([0] + [need - shifts[right] for right, need in deps])
    edits = []
    for tip, value in sorted(shifts.items()):
        if value > limits[tip] or any(value + shifts[n] > g for n, g in conflicts[tip]):
            raise ValueError(f"unsafe final tip change at {tip}")
        if value:
            track, pos = tip
            owner, direction = tips[tip]
            edits.append((track, pos, pos + direction * value, owner))
    changes = {(track, old): new for track, old, new, _ in edits}
    for section in (merged, signal):
        _check_projection(section, changes)
    return edits, blocked

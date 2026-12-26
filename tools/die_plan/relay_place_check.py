#!/usr/bin/env python3
"""relay_place_check: a die reset relay must lie where the die can really build it (plan_gate_pre class RELAYPLACE, S81 12-25).

S81 T27: 494 relays of reset.die_relays lay inside block types that were already routed.  Five counted databases were opened at 73 of these places:
none held a relay cell, and no reset pin was within 6 um.  A hop through such a place cannot be built, and nothing in the gate said so.

Good places: outside every partition; inside a street station (type street_stn*); inside a block whose DATABASE holds the relay, listed in
  reset.relay_place_proof {TYPE: {"db": <64 hex sha of the database>, "sites_um": [[x, y], ...]}}      (block frame, as measured by relay_places.py).
This check compares places with that list; it does not open the database and says so in the line.

reset.relay_place_rule decides:  "fail"  every other place is FAIL RELAYPLACE, one line per hop
                                 absent  S81 plans: one WARN line with the count (T27 / T28 carry known places); other dies: not judged
                                 "off"   not judged
A value that is none of these, or a relay row that cannot be read, is a FAIL: a typo must not switch the check off.
  python3 -I relay_place_check.py PLAN      exit 1 on a FAIL line"""
import collections
import json
import re
import sys

LEFT, RIGHT, HALF = 2.16, 6.48, 0.135      # relay cell 4.32 x 0.27 um on the place, its START twin directly right of it
TOL = 0.05


def is_s81(raw):
    d = raw.get("die")                       # an object with a label, or (small plans) just the name
    return bool(re.search(r"(?<![A-Za-z0-9])s81(?![0-9])", str(d.get("label", "") if isinstance(d, dict) else d or ""), re.I))


def boxes(raw):
    types, out = raw["partition_types"], {}
    for p in raw["partitions"]:
        w, h = types[p["type"]]["outline_um"]
        o = p.get("orient", "R0")
        if o in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        x, y = p["origin_um"]
        out[p["name"]] = (x, y, x + w, y + h, p["type"], o)
    return out


def to_block(xy, b):
    """die place -> frame of the block; None for an orientation this check does not know (never counted as proven)"""
    x, y, w, h = xy[0] - b[0], xy[1] - b[1], b[2] - b[0], b[3] - b[1]
    return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}.get(b[5])


def proven(raw, xy, b):
    p = ((raw.get("reset") or {}).get("relay_place_proof") or {}).get(b[4])
    q = to_block(xy, b)
    if not p or q is None or not re.fullmatch(r"[0-9a-f]{64}", str(p.get("db", ""))):
        return False
    return any(abs(q[0] - s[0]) <= TOL and abs(q[1] - s[1]) <= TOL for s in p.get("sites_um") or [])


def bad_places(raw):
    """{hop: [(index, xy, block, type)]} and the number of relays judged"""
    b = boxes(raw)
    grid = collections.defaultdict(list)
    for n, r in b.items():
        if r[4].startswith("street_stn"):
            continue
        for i in range(int((r[0] - 10) // 500), int((r[2] + 10) // 500) + 1):
            for j in range(int((r[1] - 10) // 500), int((r[3] + 10) // 500) + 1):
                grid[i, j].append(n)
    bad, total = {}, 0
    for hop, row in ((raw.get("reset") or {}).get("die_relays") or {}).items():
        for k, xy in enumerate(row.get("sites_um") or []):
            x, y = float(xy[0]), float(xy[1])
            total += 1
            for n in grid.get((int(x // 500), int(y // 500)), ()):
                r = b[n]
                if x - LEFT < r[2] and x + RIGHT > r[0] and y - HALF < r[3] and y + HALF > r[1] and not proven(raw, (x, y), r):
                    bad.setdefault(hop, []).append((k, (x, y), n, r[4]))
                    break
    return bad, total


def findings(raw):
    reset = raw.get("reset") or {}
    if not isinstance(reset, dict):
        return [f"FAIL RELAYPLACE-UNCHECKED reset is {type(reset).__name__}, not an object"]
    rule = reset.get("relay_place_rule")
    if rule == "off" or (rule is None and not is_s81(raw)):
        return []
    if rule not in (None, "fail"):
        return [f"FAIL RELAYPLACE reset.relay_place_rule {rule!r} is not one of 'fail', 'off'"]
    if not reset.get("die_relays"):
        return []
    try:
        bad, total = bad_places(raw)
    except (AttributeError, KeyError, TypeError, ValueError, IndexError) as e:
        return [f"FAIL RELAYPLACE-UNCHECKED {type(e).__name__}: {str(e)[:160]}"]
    if not bad:
        return []
    n = sum(len(v) for v in bad.values())
    if rule is None:
        return [f"WARN RELAYPLACE {n} of {total} die reset relays on {len(bad)} hop(s) lie inside blocks without proof that the database holds them; "
                f"such a hop cannot be built as planned (reset.relay_place_rule = 'fail' makes this a refusal)"]
    return [f"FAIL RELAYPLACE hop to {h}: {len(v)} relay(s) inside a block without proof that its database holds them: "
            + ", ".join(f"#{k} ({x:.3f}, {y:.3f}) in {b} ({t})" for k, (x, y), b, t in v[:4]) + (" ..." if len(v) > 4 else "")
            + "; move them into a street or a free strip, or list the measured places in reset.relay_place_proof" for h, v in sorted(bad.items())]


if __name__ == "__main__":
    out = findings(json.load(open(sys.argv[1])))
    print("\n".join(out) or "RELAYPLACE no finding")
    sys.exit(any(x.startswith("FAIL") for x in out))

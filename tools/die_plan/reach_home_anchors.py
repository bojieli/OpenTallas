#!/usr/bin/env python3
"""Read-only audit of R-REACH-2 face anchors against the current assigned bus windows.

Run python3 reach_home_anchors.py PLAN.json [--baseline ORIGINAL.json].
With a baseline, each original tagged (type, bus) must still have exactly
one measurable station chain, even if its note or index changed. New tagged
chains are checked too. Both inputs may be gzip files. Digests identify
the file bytes as supplied, including compression. Install ijson to
stream large plans. Exit 0 for covered, current anchors within the geometric
bound, 1 for drift or a lower bound above reach, 2 for incomplete coverage.
Distances are type-frame Manhattan distances in micrometres. No placement,
routing or timing claim follows from a lower bound inside the reach limit.
"""
import argparse
import gzip
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

import kv_start_corridor_event as corridor
import reach_rules as reach
from plan_prov import input_sha256


def types_in(path):
    try:
        import ijson
    except ImportError:
        ijson = None
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rb") as stream:
        if ijson:
            try:
                yield from ijson.kvitems(stream, "partition_types", use_float=True)
            except ijson.JSONError as exc:
                raise ValueError(f"invalid plan JSON: {exc}") from exc
        else:
            yield from json.load(stream)["partition_types"].items()


def _point(xy):
    if not isinstance(xy, (list, tuple)) or len(xy) != 2 or not all(
            type(x) in (float, int) and math.isfinite(x) for x in xy):
        raise ValueError(f"invalid coordinate pair {xy!r}")
    return xy


def measure(t, bus, station, obstacles):
    """Use the direction of fix_barrier, even if the far end happens to be closer to the face."""
    face = bus["face"]
    direction = bus["dir"]
    if direction not in ("in", "out") or face not in ("N", "E", "S", "W"):
        raise ValueError("invalid bus direction or face")
    inbound = direction == "in"
    if station.get("launch" if inbound else "capture") != "face:" + face:
        raise ValueError("missing or conflicting directional face marker")
    endpoint = "from_um" if inbound else "to_um"
    point = _point(station[endpoint])
    reg = _point(station["regs_um"][0 if inbound else -1])
    w, h = _point(t["outline_um"])
    along = int(face in ("E", "W"))
    normal = 1 - along
    lo, hi = sorted(_point(bus["window_um"]))
    if min(w, h) <= 0 or not 0 <= lo < hi <= (w, h)[along]:
        raise ValueError("invalid window or outline")
    far = face in ("N", "E")
    edge = (w, h)[normal] if far else 0
    # check._bus_targets uses a declared window midpoint. fix_barrier then
    # clips BOTH axes and projects that point out of clearance-grown obstacles.
    midpoint = [(lo + hi) / 2] * 2
    midpoint[normal] = edge
    rebuilt = corridor._free_point(reach._inside(midpoint, w, h), obstacles)

    def inset(xy):
        return edge - xy[normal] if far else xy[normal] - edge

    def gap(xy):
        return max(0, lo - xy[along], xy[along] - hi)

    def l1(a, b):
        return sum(abs(x - y) for x, y in zip(a, b))

    # Minimum over every point of the actual assigned segment, never just
    # the midpoint. This remains optimistic even before macro detours.
    lower = gap(reg) + abs(inset(reg))
    planned = l1(point, reg)
    stale = any(abs(x - y) > .0005 for x, y in zip(point, rebuilt))
    drift = []
    if stale:
        if gap(point) > reach.EPS:
            drift.append("outside_window")
        if abs(inset(point) - inset(rebuilt)) > .0005:
            drift.append("normal")
        # A regenerated midpoint can differ while the original anchor is
        # still inside the window at the expected inset.
        if not drift:
            drift.append("within_window_only")
    return dict(direction=direction, face=face, endpoint=endpoint, anchor_um=point,
                rebuilt_um=rebuilt, adjacent_register_um=reg, window_um=[lo, hi],
                window_gap_um=round(gap(point), 6),
                face_inset_um=round(inset(point), 6),
                extra_inset_um=round(max(0, inset(point) - reach.EDGE_IN_UM), 6),
                normal_drift_um=round(inset(point) - inset(rebuilt), 6),
                anchor_to_window_um=round(gap(point) + abs(inset(point)), 6),
                planned_hop_um=round(planned, 6), min_to_window_um=round(lower, 6),
                rebuilt_hop_um=round(l1(rebuilt, reg), 6),
                stale=stale, drift=drift,
                over_reach=lower > reach.REACH_UM + reach.EPS)


def audit(types, *, required=None):
    expected = set(required or ())
    seen = Counter()
    recovered = []
    rows, skipped, counts = [], [], Counter(types=0, bus_chains=0)
    for name, t in types:
        counts["types"] += 1
        homes = t.get("reach_homes") or []
        buses = {}
        for bus in t.get("buses") or []:
            # Ambiguous declarations cannot define the one assigned face window.
            key = bus["name"]
            buses[key] = bus if key not in buses else None
        obstacles = None
        for index, station in enumerate(t.get("internal_stations") or []):
            conn = station.get("conn", "")
            if not isinstance(conn, str) or not conn.startswith("bus:"):
                continue
            counts["bus_chains"] += 1
            # Generic bus chains can have unrelated internal endpoints or
            # reversed ordering. Even home membership alone is insufficient.
            note = station.get("note", "")
            bus = conn[4:]
            identity = (name, bus)
            tagged = isinstance(note, str) and re.match(r"^R-REACH-2\b", note)
            if identity in expected:
                seen[identity] += 1
            elif not tagged:
                continue
            key = dict(type=name, station_index=index, bus=bus)
            try:
                if not buses.get(bus):
                    raise ValueError("missing or ambiguous bus declaration")
                matches = [h["name"] for h in homes if bus in h["buses"] or "*" in h["buses"]]
                claimed = re.search(r" to reach_home ([^:]+):", note) if tagged else None
                if claimed and claimed[1] not in matches:
                    raise ValueError("station names an unassigned reach_home")
                if not matches:
                    raise ValueError("no matching reach_home")
                if obstacles is None:
                    obstacles = corridor.corridor_obstacles(t, 4.32, 10.8)
                rows.append(dict(key, homes=matches, bits=buses[bus].get("width", 1),
                                 **measure(t, buses[bus], station, obstacles)))
                if not tagged:
                    recovered.append(key)
            except (KeyError, TypeError, IndexError, ValueError) as exc:
                skipped.append(dict(key, reason=str(exc)))
    for name, bus in sorted(expected):
        n = seen[name, bus]
        if n != 1:
            skipped.append(dict(type=name, bus=bus, station_index=None,
                                reason=f"expected one baseline chain, found {n}"))
    counts.update(checked=len(rows), unassessed=len(skipped),
                  stale_types=len({r["type"] for r in rows if r["stale"]}),
                  outside_window=sum("outside_window" in r["drift"] for r in rows),
                  normal=sum("normal" in r["drift"] for r in rows),
                  within_window_only=sum("within_window_only" in r["drift"] for r in rows),
                  stale=sum(r["stale"] for r in rows), over_reach=sum(r["over_reach"] for r in rows))
    result = dict(schema="opentallas.reach_home_anchors.v1", reach_um=reach.REACH_UM,
                nominal_inset_um=reach.EDGE_IN_UM, counts=dict(counts), rows=rows, unassessed=skipped)
    if required is not None:
        result.update(required_chains=len(expected), recovered_without_tag=recovered)
    return result


def baseline_keys(path):
    base = audit(types_in(path))
    keys = {(r["type"], r["bus"]) for r in base["rows"]}
    if not keys or base["unassessed"] or len(keys) != len(base["rows"]):
        raise ValueError("baseline coverage is empty, incomplete or ambiguous")
    return keys


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--baseline", type=Path, help="retain the original tagged type/bus inventory")
    args = parser.parse_args(argv)
    try:
        if args.baseline:
            original = input_sha256(args.baseline)
            required = baseline_keys(args.baseline)
            if original != input_sha256(args.baseline):
                raise ValueError("baseline changed during audit")
        else:
            required = None
        candidate = input_sha256(args.plan)
        summary = audit(types_in(args.plan), required=required)
        if args.baseline:
            summary["baseline_sha256"], summary["baseline_bytes"] = original
        if candidate != input_sha256(args.plan):
            raise ValueError("plan changed during audit")
        summary["plan_sha256"], summary["plan_bytes"] = candidate
    except (KeyError, TypeError, ValueError, OSError, EOFError) as exc:
        parser.error(str(exc))
    json.dump(summary, sys.stdout, indent=2, allow_nan=False)
    print()
    counts = summary["counts"]
    if not counts["checked"] or counts["unassessed"]:
        return 2
    return int(bool(counts["stale"] or counts["over_reach"]))


if __name__ == "__main__":
    sys.exit(main())

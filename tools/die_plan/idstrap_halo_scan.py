#!/usr/bin/env python3
"""idstrap_halo_scan.py PLAN.json [--types T,...] : per type, how many ID/count strap pin sites lie inside a hard core (they move at any halo) and how many only inside the
8.64 um halo of one (they moved with the 12-23 tools, commit 1ad7d3b81c, and stay with the default halo 0).  A type with a halo-only count > 0 whose kit was bound by an rt
holding 1ad7d3b81c needs partition_types.<t>.idstrap_halo_um: 8.64 in its plan.  Read-only; prints one TSV row per type with a count > 0."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema as S  # noqa: E402
from placement_obstacles import placement_boxes  # noqa: E402


def raw_sites(t):
    out = []
    for sp in (t.get("id_straps") or []) + (t.get("count_straps") or []):
        for x, y in (sp.get("sites_um") or []):
            out.append((sp["name"], float(x), float(y)))
    return out


def scan(P, tn, halo=S.TAP_CLEAR_UM):
    t = P.types[tn]
    sites = raw_sites(t)
    if not sites:
        return 0, 0, 0
    hit = lambda boxes, x, y: any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in boxes)
    b0, bh = list(placement_boxes(t, halo=0).values()), list(placement_boxes(t, halo=halo).values())
    inside = sum(hit(b0, x, y) for _, x, y in sites)
    halo_only = sum(hit(bh, x, y) and not hit(b0, x, y) for _, x, y in sites)
    return len(sites), inside, halo_only


def main(argv):
    plan = argv[1]
    only = set(argv[argv.index("--types") + 1].split(",")) if "--types" in argv else None
    P = S.Plan(json.loads(Path(plan).read_text()), plan)
    print("type\tsites\tin_core\thalo_only\tidstrap_halo_um")
    for tn in sorted(P.types):
        if only and tn not in only:
            continue
        n, a, b = scan(P, tn)
        if a or b:
            print(f"{tn}\t{n}\t{a}\t{b}\t{P.types[tn].get('idstrap_halo_um')}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

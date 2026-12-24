#!/usr/bin/env python3
"""DIEPAD 12-24: mark the r8 pad members of a land_r8_extra table as die-top stations and print the hop plan.

    die_pad_table.py PLAN.json R8_EXTRA.json OUT_TABLE.json OUT_HOPS.tsv [--keep-inside TYPE_REGEX ...]

Every member with an addition (``fixsolve_pad`` > 0) gets ``die_pad`` = that addition.  A member WITHOUT ``fixsolve_pad``
gets die_pad 0 and keeps its whole pad inside the unit, whether or not it is new to the base table (this tool does not read
the base table, so it cannot tell a new member from a replaced one; set ``fixsolve_pad`` on a new member to move its pad), unless its sink partition's TYPE matches a --keep-inside regex (units that are rebuilt anyway: slw_su_c, ...,
where the pad may stay inside).  OUT_HOPS.tsv: per member the stations tools/die_plan/die_pad.plan_stations puts in the street
next to the sink unit's face (<= 405 um per hop).  The same function is what bind.py calls, so the table and the bound top
agree.  Needs asbuilt.land_pad_at_die (true or a regex list) next to the table in the bind's asbuilt."""
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_pad as DP  # noqa: E402


def mark(plan, table, keep_inside=()):
    import re
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    keep = [re.compile(x) for x in keep_inside]
    out, rows = [], []
    for m in table["members"]:
        add = int(m.get("fixsolve_pad", 0))
        inside = any(k.fullmatch(ptype.get(m["sink_part"], "")) for k in keep)
        m = dict(m)
        m["die_pad"] = 0 if inside else add
        m["die_pad_why"] = ("sink type is rebuilt anyway: pad stays inside" if inside else
                            "counted sink unit: pad stages are die-top stations") if add else "no addition (no fixsolve_pad): whole pad stays inside"
        out.append(m)
        if m["die_pad"]:
            sp = DP.plan_stations(plan, m["src_part"], m["sink_part"], m["die_pad"])
            width = sum(b - a + 1 for a, b in m["sink_bits"])
            rows.append([m["id"], m["sink_part"], m["src_part"], m["die_pad"], width, m["die_pad"] * width, sp["dist_um"],
                         sp["n"], ";".join(f"{s['D']}@({s['x']},{s['y']})" for s in sp["stations"]),
                         max(sp["hops_um"] or [0])])
    return dict(table, members=out), rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("table")
    ap.add_argument("out_table")
    ap.add_argument("out_hops")
    ap.add_argument("--keep-inside", action="append", default=[])
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    table, rows = mark(plan, json.load(open(a.table)), a.keep_inside)
    json.dump(table, open(a.out_table, "w"), indent=1)
    with open(a.out_hops, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["member", "sink_part", "src_part", "die_stages", "width", "flops", "dist_um", "stations", "plan", "max_hop_um"])
        w.writerows(rows)
    print(f"{len(rows)} members at die level, {sum(r[5] for r in rows)} flops, max hop "
          f"{max([r[9] for r in rows] or [0]):.1f} um")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""rows_kv_pvfix_trunk.py PLAN_IN PLAN_OUT REPORT [--tables T.json] [--types REGEX]   (KV-PVFIX 12-06, row script for row_gate)

Result-trunk control pads of the PV pairs as plan relay_depth SINK rows on the trunk nodes (soft leaves qkd_rlyi_258s
u_pv_u_T<t>Q<q>_<k>_r0 in the pv types, header u_pv<N|S>_u_RH_r0 in kv3_hub_C).  Table = trunk_ctl.py ledger (control and
stream bits only; the held join data y[255:0] gets NO pad) mapped to (type, local inst) through bind_names.json.
Needs the relay_depth D cap 128 (longest rows: 99 / 94 on the 16 epoch bits of each header, 18 on two selects).
Idempotent: rows whose note starts with "KV-PVFIX TRUNK" are removed first.  Exit 1 on: unknown type, a row overlapping
another sink row of the same inst / port, D outside 1..128."""
import collections, json, re, sys
from pathlib import Path

TAG = "KV-PVFIX TRUNK"


def main(argv):
    pin, pout, prep = argv[1:4]
    a = argv[4:]
    tabs = json.load(open(a[a.index("--tables") + 1] if "--tables" in a else Path(__file__).with_name("pvfix_trunk_rows.json")))
    sel = re.compile(a[a.index("--types") + 1] if "--types" in a else ".")
    plan = json.load(open(pin))
    types = plan["partition_types"]
    rep = dict(rows_added=collections.Counter(), flops=collections.Counter(), errors=[], skipped=[])
    for t in types.values():
        if "relay_depth" in t:
            t["relay_depth"] = [r for r in t["relay_depth"] if not str(r.get("note", "")).startswith(TAG)]
    for tn, rows in sorted(tabs["types"].items()):
        if not sel.search(tn):
            rep["skipped"].append(tn); continue
        if tn not in types:
            rep["errors"].append(f"{tn}: not a plan type"); continue
        rd = types[tn].setdefault("relay_depth", [])
        have = collections.defaultdict(list)
        for r in rd:
            if r.get("side") == "sink":
                have[r["inst"], r.get("port", "i")].append(r.get("bits") or [0, 1 << 30])
        for r in rows:
            lo, hi = r["bits"]
            if not 1 <= r["D"] <= 128:
                rep["errors"].append(f"{tn}: {r['inst']}.{r['port']} D {r['D']}"); continue
            if any(not (hi < x or lo > y) for x, y in have[r["inst"], r["port"]]):
                rep["errors"].append(f"{tn}: {r['inst']}.{r['port']}[{lo},{hi}] overlaps a sink row"); continue
            have[r["inst"], r["port"]].append([lo, hi])
            rd.append(dict(inst=r["inst"], port=r["port"], side="sink", bits=[lo, hi], D=r["D"], note=f"{TAG} {r['die_inst']}"))
            rep["rows_added"][tn] += 1
            rep["flops"][tn] += (hi - lo + 1) * r["D"]
    rep["rows_added"], rep["flops"] = dict(rep["rows_added"]), dict(rep["flops"])
    rep["total_rows"], rep["total_flops"] = sum(rep["rows_added"].values()), sum(rep["flops"].values())
    json.dump(plan, open(pout, "w"), separators=(",", ":"))
    json.dump(rep, open(prep, "w"), indent=1)
    print(f"{TAG} rows {rep['total_rows']} flops {rep['total_flops']} types {len(rep['rows_added'])} errors {len(rep['errors'])}")
    return 1 if rep["errors"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

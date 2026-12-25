#!/usr/bin/env python3
"""KV-HGRR2 3a: when is the die-ID strap of an hg tile final, against that tile's own reset release?
usage: strap_chain.py PLAN.json bind_reset.json [OUT.json]
Per hg column: the ID leaves the head tile hg_XX_0 and is passed down the chain on idhg lanes (landing rings; plan latency).  A ring
at a receiver cannot deliver before its WRITER (the upstream tile) has left reset, so
    strap_final(n) >= release(head) + sum of idhg lane cycles head -> n            (lower bound, wavefront release clocks)
and 'pipes filled before reset release' needs strap_final(n) + 2 <= release(n)."""
import json
import re
import sys

plan = json.loads(open(sys.argv[1]).read())
rst = json.loads(open(sys.argv[2]).read())["parts"]
port = {p["id"]: p for p in plan["ports"]}
hop = {}
for l in plan["lanes"]:
    p = port.get(l["ports"][0])
    if p and p["src"]["bus"] == "o_idhg_Q_N_y":
        hop[p["src"]["part"]] = (p["dst"]["part"], plan["latency"]["lanes"][l["id"]]["cycles"], l["id"])
heads = sorted(set(hop) - {v[0] for v in hop.values()})
rows = []
for h in heads:
    cur, acc = h, 0
    while cur in hop:
        nxt, cyc, lid = hop[cur]
        acc += cyc
        lo = rst[h]["release"] + acc
        rows.append(dict(tile=nxt, type=rst[nxt]["type"], head=h, head_release=rst[h]["release"], idhg_cycles_from_head=acc, lane=lid,
                         strap_final_not_before=lo, tile_release=rst[nxt]["release"], filled_before_release=lo + 2 <= rst[nxt]["release"]))
        cur = nxt
res = dict(plan=sys.argv[1], bind_reset=sys.argv[2], chains=len(heads), tiles=len(rows),
           filled_before_release=sum(r["filled_before_release"] for r in rows),
           worst_gap_cycles=max(r["strap_final_not_before"] - r["tile_release"] for r in rows), rows=rows)
if len(sys.argv) > 3:
    open(sys.argv[3], "w").write(json.dumps(res, indent=1) + "\n")
print({k: res[k] for k in ("chains", "tiles", "filled_before_release", "worst_gap_cycles")})
for r in rows:
    if r["head"].endswith("EN_0"):
        print(r["tile"], r["type"], "strap >=", r["strap_final_not_before"], "release", r["tile_release"])

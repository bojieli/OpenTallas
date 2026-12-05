#!/usr/bin/env python3
"""Bench defines for tb_head_lepk_split from a HEAD East-split plan: the die ranks of every hub <-> region bus are the
latency cycles of the lanes on its path (plan latency.lanes; the table gen.py latency writes).

  head_lep_seam_defines.py PLAN.json      -> one -DSEAM_...=N per line
"""
import json
import sys

HUB, RING, WEST = "hd_lep0N_h", "hd_lep0N", "hd_lep0N_w"


def seams(plan):
    """-> {SEAM_H2R0..: cycles}.  A bus is followed from the hub part through the ring piece (h2r1 / h2r2 and r2h1 /
    r2h2 also cross to the West type); every port on the way adds its lane's latency cycles."""
    part = {p["name"]: p["type"] for p in plan["partitions"]}
    lat = plan["latency"]["lanes"]
    got = {}
    for q in plan["ports"]:
        s, d = q["src"], q["dst"]
        types = {part.get(s["part"]), part.get(d["part"])}
        if not types <= {HUB, RING, WEST} or len(types) < 2:
            continue
        name = s["bus"]
        for kind in ("h2r", "r2h", "rs"):
            for i in range(4):
                if name.startswith("o_%s%d_" % (kind, i)):
                    lane = q["id"].rsplit("_", 1)[0]
                    key = "SEAM_%s%d" % (kind.upper(), i)
                    got[key] = got.get(key, 0) + int(lat[lane]["cycles"])
    need = ["SEAM_H2R%d" % i for i in range(4)] + ["SEAM_R2H%d" % i for i in range(4)] + ["SEAM_RS0", "SEAM_RS3"]
    missing = [k for k in need if k not in got]
    if missing:
        raise SystemExit("no ports found for %s" % missing)
    return {k: got[k] for k in need}


if __name__ == "__main__":
    print("\n".join("-D%s=%d" % kv for kv in seams(json.load(open(sys.argv[1]))).items()))

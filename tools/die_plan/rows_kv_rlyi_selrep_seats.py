#!/usr/bin/env python3
"""PROP-SEATKEY row RLYI-SEATS (C-RELAY-SEAT-KEYMISS, KV Row G): move the select-register seats of qkd_rlyi_258s to its
replicated names.

Under OT_QKD_RLYI_SELREP32 the register s_r does not exist; it is s_rc[0..8], copy k driving the selects of bits 32k..32k+31
(copy 8: bits 256, 257).  A plan relay_sites key X.s_r therefore seats nothing and the nine copies float (kv3_pv place probe:
250-720 um from their flops).  For every partition type that carries the define, each key X.s_r (X = a *_r0 landing instance)
is replaced by X.g_s_rc[k].u_cp.q, k = 0..8 (one kept module per copy: a plain kept register is folded back into one flop by synthesis), seated at the centroid of the plan seats X.b[32k..32k+31] (b is `assign b = r`, so those
are the loads of copy k); a copy whose slice has no b seat keeps the old s_r seat.  kit_istations places each at the nearest
legal free site, so coincident centroids are safe.  Keys only, 0 cycles.  An alias in kit_istations was not used: it would put
all nine copies on the one s_r seat and undo the point of the replication.

usage: rows_kv_rlyi_selrep_seats.py IN OUT REPORT"""
import hashlib
import json
import re
import sys

DEFINE = "OT_QKD_RLYI_SELREP32"
KEY = re.compile(r"^(.*_r0)\.s_r$")
COPIES, SLICE, WIDTH = 9, 32, 258


def apply(plan):
    """edit plan in place -> {type: {X: [slices that fell back to the old seat]}}"""
    done = {}
    for tn, t in sorted(plan["partition_types"].items()):
        if DEFINE not in (t.get("verilog_defines") or []):
            continue
        rs = t.get("relay_sites") or {}
        for key in [k for k in rs if KEY.match(k)]:
            x = KEY.match(key).group(1)
            old = rs.pop(key)
            fallback = []
            for k in range(COPIES):
                pts = [rs[f"{x}.b[{i}]"] for i in range(k * SLICE, min((k + 1) * SLICE, WIDTH)) if f"{x}.b[{i}]" in rs]
                if pts:
                    at = [round(sum(p[0] for p in pts) / len(pts), 3), round(sum(p[1] for p in pts) / len(pts), 3)]
                else:
                    at, fallback = list(old[:2]), fallback + [k]
                new = f"{x}.g_s_rc[{k}].u_cp.q"
                assert new not in rs, (tn, new)
                rs[new] = at + list(old[2:])
            done.setdefault(tn, {})[x] = fallback
    return done


def main(argv):
    src, dst, rep = argv
    raw = open(src, "rb").read()
    plan = json.loads(raw)
    done = apply(plan)
    if not done:
        sys.exit(f"RLYI-SEATS: no {DEFINE} type with a *_r0.s_r seat; nothing to do (is Row G applied?)")
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)
        f.write("\n")
    drops = [f"DROP partition_types.{tn}.relay_sites.{x}.s_r # C-RELAY-SEAT-KEYMISS: renamed to s_rc[0..8] under {DEFINE}"
             for tn, xs in done.items() for x in xs]
    json.dump({"row": "RLYI-SEATS", "base_sha256": hashlib.sha256(raw).hexdigest(), "types": done, "intended_drops": drops},
              open(rep, "w"), indent=1)
    print(f"RLYI-SEATS: {len(drops)} s_r seats -> {len(drops) * COPIES} s_rc seats on {len(done)} types")


if __name__ == "__main__":
    main(sys.argv[1:])

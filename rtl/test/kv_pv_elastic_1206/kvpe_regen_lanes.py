#!/usr/bin/env python3
"""PV-ELASTIC: lane files for the COMPILED-RECEIVER bench (tb_kvpe_col.sv built with DEPSEL and CMDD) from the outputs of
tools/die_plan/kv_pv_receiver_regen.py.
usage: kvpe_regen_lanes.py LANES.json BOUNDS.json BIND OUTDIR [NCOL=8] [CMDD=80]
  LANES  = physical/die_plan/qwen_kvsys/r8/kv_pv_receiver/elastic_lanes_base_m4.json  {bind: {bank: [v0, v1, e0, e1]}}
           (V half early by v against the legal take, E half late by e; EXTRACTED from the bind)
  BOUNDS = the regen's --bounds-out  {banks: {bank: {depth, ...}}}  (the per-bank table depth 32 / 64 / 128 / 256)
Per side (pv_N / pv_S = one pair, 256 banks sorted by name) and rotation r in (0, 4): bank i -> column i // 8, slot (i + r) % 8
(the slot's first-half role is not the die's bank index: both roles are run).  Per column one line: 16 V delays (CMDD - v),
16 E delays (CMDD + e), 8 command delays (CMDD), 8 tree-sum delays (i % 3), 8 depth buckets (log2(depth / 32)).
Files rl_<bind>_<side>_r<r>_g<group>.txt of NCOL columns each.  The negative control rloverflow_<bind>.txt
sets only the largest-spread bank above a DEPTH of 32 to DEPTH 32.  The long-context receiver must fault.
One bucket less was still sufficient in all measured base and m4 cases."""
import json
import sys
from pathlib import Path


def main(lanes, bounds, bind, out, ncol=8, cmdd=80):
    table = json.loads(Path(lanes).read_text())[bind]
    bk = json.loads(Path(bounds).read_text())["banks"]
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    if ncol <= 0 or 32 % ncol:
        raise ValueError("NCOL must divide the 32 columns per side")
    n = 0
    overflow = None
    for side in ("N", "S"):
        banks = sorted(k for k in table if f"_pv_{side}_" in k)
        assert len(banks) == 256 and all(b in bk for b in banks), (bind, side, len(banks))
        for rot in (0, 4):
            cols = []
            for c in range(32):
                v, e, cm, tr, ds, req = [0] * 16, [0] * 16, [cmdd] * 8, [0] * 8, [0] * 8, [0] * 8
                for j in range(8):
                    i = 8 * c + j
                    s = (j + rot) % 8
                    v0, v1, e0, e1 = table[banks[i]]
                    v[2 * s], v[2 * s + 1], e[2 * s], e[2 * s + 1] = cmdd - v0, cmdd - v1, cmdd + e0, cmdd + e1
                    tr[s] = i % 3
                    dep = bk[banks[i]]["depth"]
                    assert dep in (32, 64, 128, 256) and min(v + e) >= 0, (banks[i], dep)
                    ds[s], req[s] = (32, 64, 128, 256).index(dep), bk[banks[i]]["required"]
                cols.append((v + e + cm + tr, ds, req))
            for g in range(32 // ncol):
                grp = cols[ncol * g:ncol * (g + 1)]
                name = f"{bind}_{side}_r{rot}_g{g}.txt"
                (out / ("rl_" + name)).write_text("".join(" ".join(map(str, a + ds)) + "\n" for a, ds, _ in grp))
                n += 1
                for ci, (_, ds, req) in enumerate(grp):
                    for bank, bucket in enumerate(ds):
                        candidate = (req[bank], name, ci, bank, grp)
                        if bucket > 0 and (overflow is None or candidate[:4] > overflow[:4]):
                            overflow = candidate
    if overflow is None:
        raise ValueError(f"{bind}: no bank can be reduced to DEPTH 32 for the overflow control")
    _, _, ci, bank, grp = overflow
    negative = [(a, list(ds)) for a, ds, _ in grp]
    negative[ci][1][bank] = 0
    (out / f"rloverflow_{bind}.txt").write_text("".join(" ".join(map(str, a + ds)) + "\n" for a, ds in negative))
    print(bind, "files", n)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[2], a[3], *(int(x) for x in a[4:6]))

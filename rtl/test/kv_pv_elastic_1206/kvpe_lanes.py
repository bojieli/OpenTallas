#!/usr/bin/env python3
"""PV-ELASTIC: lane-delay files for tb_kvpe_col.sv (+mode=5 +lanes=FILE, NCOL=32) from the BOUND depths.
usage: kvpe_lanes.py BOUNDS.json OUTDIR   (BOUNDS = KV-PVALIGN elastic_bank_bounds.json: {bind: {bank: {v_skew:[2], e_late:[2]}}})
Per bind and side (pv_N / pv_S, 256 banks = one pair) and rotation r in (0, 4): banks sorted by name, bank i -> column i // 8,
slot (i + r) % 8 (the slot's first-half role HI = slot >> 2 is NOT the die's bank index: both roles are run).  Delay of a lane =
its arrival relative to the legal take + BASE: V half BASE - v_skew (early = shorter), E half BASE + e_late.  Command delay
(i * 7) % 41 and tree-sum delay i % 4 are not from the bind (the front ignores take timing; they only exercise the margins).
Also writes each pair as four 8-column files lanes8_*_g<0..3>.txt for NCOL=8 builds.
Prints one line per 32-column file: name, banks, max spread, max delay."""
import json
import sys
from pathlib import Path

BASE = 80


def lanes(banks, table, rot):
    cols = []
    for c in range(len(banks) // 8):
        v, e, cm, tr = [0] * 16, [0] * 16, [0] * 8, [0] * 8
        for j in range(8):
            i = 8 * c + j
            b = table[banks[i]]
            s = (j + rot) % 8
            for h in range(2):
                v[2 * s + h] = BASE - b["v_skew"][h]
                e[2 * s + h] = BASE + b["e_late"][h]
            cm[s], tr[s] = (i * 7) % 41, i % 4
        assert min(v + e) >= 0
        cols.append(v + e + cm + tr)
    return cols


def main(src, out):
    d = json.loads(Path(src).read_text())
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for bind, table in sorted(d.items()):
        for side in ("N", "S"):
            banks = sorted(k for k in table if f"_pv_{side}_" in k)
            assert len(banks) == 256, (bind, side, len(banks))
            for rot in (0, 4):
                cols = lanes(banks, table, rot)
                f = out / f"lanes_{bind}_{side}_r{rot}.txt"
                f.write_text("".join(" ".join(map(str, c)) + "\n" for c in cols))
                for g in range(4):   # the same pair in four 8-column groups (NCOL=8 builds)
                    (out / f"lanes8_{bind}_{side}_r{rot}_g{g}.txt").write_text(
                        "".join(" ".join(map(str, c)) + "\n" for c in cols[8 * g:8 * g + 8]))
                spread = max(max(table[b]["e_late"]) + max(table[b]["v_skew"]) for b in banks)
                print(f.name, "banks", len(banks), "max_e_late+max_v_early", spread, "max_delay", max(max(c[:32]) for c in cols))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

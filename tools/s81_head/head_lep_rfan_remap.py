#!/usr/bin/env python3
"""Re-index the hd_lep0N hub reset-fan leaf map (RFPL) after a change of KRX and/or of the hub coll0 stage count.

The hub fan has one leaf per consumer group in the order of ot_s81hd_lep0N_hub (RL_*): u_lep, u_land, lw_r, PIN, POUT,
PLW, COL0 stages, per lane i txf[KT] txr[KQ] rxf[KR] rxr[KR], (PAIR 0) one per lane, (RTG>0) u_lep root copies 1..RTR-1.
Removing stages removes their leaves and shifts the later indices.  Every surviving leaf keeps its parent (same flop,
same site, same n3 copy), so RFPM / RFPQ (n2 -> n1, n3 -> n2) are unchanged.  Only removal is supported: a new leaf has
no placement-derived parent and the tool stops.

Usage: head_lep_rfan_remap.py PARAMS.json [--krx 16'h2000] [--col0 0] [--rxa 16'h0000]
PARAMS.json = the u_core "params" object of the source plan.  Prints the new RFPL / RFPM / RFPQ / KRX / RXA, the leaf
count, the children per parent and the old->new leaf index map (for relay_sites g_leaf[l])."""
import argparse
import json
import re
import sys


def num(v):
    if isinstance(v, int):
        return v
    m = re.fullmatch(r"(?:\d+)'([hbd])([0-9a-fA-F_]+)", str(v))
    if not m:
        return int(v)
    return int(m.group(2).replace("_", ""), {"h": 16, "b": 2, "d": 10}[m.group(1)])


def leaves(p, krx, col0):
    out = [("u_lep",), ("u_land",), ("lw_r",)]
    out += [("pin", j) for j in range(p["PIN"])]
    out += [("pout", j) for j in range(p["POUT"])]
    out += [("plw", j) for j in range(p["PLW"])]
    out += [("c0", j) for j in range(col0)]
    ktx, ktr = num(p["KTX"]), num(p.get("KTR", p["KTX"]))
    for i in range(4):
        for name, n in (("txf", ktx), ("txr", ktr), ("rxf", krx), ("rxr", krx)):
            out += [(name, i, j) for j in range((n >> (4 * i)) & 15)]
    if not p.get("PAIR", 0):
        out += [("lane", i) for i in range(4)]
    if num(p.get("RTG", 0)) > 0:
        out += [("root", r) for r in range(1, p.get("RTR", 1))]
    return out


def remap(p, krx, col0):
    old = leaves(p, num(p["KRX"]), p.get("COL0", 0))
    new = leaves(p, krx, col0)
    pl = num(p["RFPL"])
    added = [x for x in new if x not in old]
    if added:
        raise SystemExit(f"rfan remap: new leaves have no parent: {added[:8]}")
    val, idx = 0, {}
    for n, leaf in enumerate(new):
        o = old.index(leaf)
        idx[o] = n
        val |= ((pl >> (8 * o)) & 255) << (8 * n)
    return old, new, val, idx


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("params")
    ap.add_argument("--krx")
    ap.add_argument("--rxa")
    ap.add_argument("--col0", type=int)
    a = ap.parse_args(argv)
    p = json.load(open(a.params))
    krx = num(a.krx) if a.krx else num(p["KRX"])
    rxa = num(a.rxa) if a.rxa else num(p.get("RXA", 0))
    col0 = p.get("COL0", 0) if a.col0 is None else a.col0
    for i in range(4):
        if (rxa >> 4 * i) & 15 > (krx >> 4 * i) & 15:
            raise SystemExit(f"rfan remap: lane {i}: RXA > KRX")
    old, new, val, idx = remap(p, krx, col0)
    par = [(val >> (8 * n)) & 255 for n in range(len(new))]
    kids = {k: par.count(k) for k in range(p.get("RFN3", 1))}
    print(json.dumps(dict(
        KRX=f"16'h{krx:04x}", RXA=f"16'h{rxa:04x}", COL0=col0, RFPL=f"512'h{val:0128x}",
        RFPM=p["RFPM"], RFPQ=p["RFPQ"], leaves_old=len(old), leaves_new=len(new), leaves_per_parent=kids,
        removed=[list(x) for x in old if x not in new],
        old_to_new={str(o): n for o, n in sorted(idx.items()) if o != n}), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""portshift.py OLD NEW [INTENDED.txt]   (seconds; json only, no tool imports)

PORT-SHIFT precheck (S81-GROWTH-PLAN 12-22): every port present in both plans must be  old + shift  or be listed as an intended
change, so a re-floor / chain stage that re-sites a port by a stray grid step is found before a gate starts, not after.

  shift    = the origin shift of the port's src (and dst) partition along the face axis (E/W face: y, N/S face: x)
  OK       = both ends moved by the same shift, window moved by exactly that shift, width unchanged
  INTENDED = port id listed in INTENDED.txt (one id per line, '#' comments): any change accepted
  UNEXPLAINED = anything else; ports only in one plan (ADDED / REMOVED) are unexplained unless listed.
Exit 1 when anything is unexplained.  Ports without window_um (geometry taken from the type) are not judged here.
Found on S81 B5s: ports xring__s_3N_C__s_2N_C__0 / sid_s_2N_C__s_3N_C__0 moved +440.64 / +449.28 while both ends moved +432
(the chain restored the pins of six types from B5rs but not the die windows of the ports that touch them): G0 'port geometry != src type geometry'.
"""
import json
import sys

EPS = 1e-3


def compare(old, new, intended=()):
    intended = set(intended)
    po = {p["name"]: p["origin_um"] for p in old["partitions"]}
    pn = {p["name"]: p["origin_um"] for p in new["partitions"]}
    mo = {q["id"]: q for q in old["ports"]}
    mn = {q["id"]: q for q in new["ports"]}
    ok = ints = 0
    bad = []
    for i, q in mn.items():
        r = mo.get(i)
        if r is None or "window_um" not in q or "window_um" not in r:
            continue
        ax = 1 if q.get("face") in ("E", "W") else 0
        s, d = q["src"]["part"], q["dst"]["part"]
        try:
            es = pn[s][ax] - po[s][ax]
            ed = pn[d][ax] - po[d][ax]
        except KeyError:
            es = ed = None          # die IO end or partition only in one plan
        sh = q["window_um"][0] - r["window_um"][0]
        dw = (q["window_um"][1] - q["window_um"][0]) - (r["window_um"][1] - r["window_um"][0])
        if es is not None and abs(es - ed) < EPS and abs(sh - es) < EPS and abs(dw) < EPS:
            ok += 1
        elif i in intended:
            ints += 1
        else:
            bad.append(dict(id=i, face=q.get("face"), window_shift=round(sh, 3), src_shift=None if es is None else round(es, 3),
                            dst_shift=None if ed is None else round(ed, 3)))
    added = sorted(set(mn) - set(mo))
    removed = sorted(set(mo) - set(mn))
    return dict(ports=len(mn), ok=ok, intended=ints, unexplained=bad,
                added_not_intended=[i for i in added if i not in intended], removed_not_intended=[i for i in removed if i not in intended],
                added=len(added), removed=len(removed))


def main(argv):
    old = json.load(open(argv[1]))
    new = json.load(open(argv[2]))
    intended = []
    if len(argv) > 3:
        for line in open(argv[3]):
            line = line.split("#")[0].strip()
            if line:
                intended.append(line)
    r = compare(old, new, intended)
    print(f"PORTSHIFT ports {r['ports']} = old+shift {r['ok']}, intended {r['intended']}, UNEXPLAINED {len(r['unexplained'])}, "
          f"added {r['added']} (not intended {len(r['added_not_intended'])}), removed {r['removed']} (not intended {len(r['removed_not_intended'])})")
    for b in r["unexplained"][:60]:
        print("  UNEXPLAINED", b)
    for i in r["added_not_intended"][:20]:
        print("  ADDED-not-intended", i)
    for i in r["removed_not_intended"][:20]:
        print("  REMOVED-not-intended", i)
    return 1 if r["unexplained"] or r["added_not_intended"] or r["removed_not_intended"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

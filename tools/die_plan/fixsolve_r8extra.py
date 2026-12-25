"""slice_*.json pads -> land_r8_extra table in the r8 member schema.  mk_r8extra.py R8_TABLE OUT.json SLICE_JSON..."""
import json, sys, collections
MODE = "bt_as_planned"
r8 = json.load(open(sys.argv[1])); out = sys.argv[2]
by = collections.defaultdict(list)
for m in r8["members"]:
    by[(m["sink"], m["sink_port"])].append(m)
acc = collections.defaultdict(int)   # member id -> pad added
bad = []
for f in sys.argv[3:]:
    for k, ranges in json.load(open(f))[MODE]["pads"].items():
        cell, port = k.split("|")
        for lo, hi, a in ranges:
            hit = False
            for m in by.get((cell, port), []):
                # members of one sink port partition its bits; every member whose bits lie in [lo,hi] gets the pad
                mb = m["sink_bits"]
                ins = [lo <= b0 and b1 <= hi for b0, b1 in mb]; ov = [not (b1 < lo or b0 > hi) for b0, b1 in mb]
                if all(ins): acc[m["id"]] += a; hit = True
                elif any(ov): bad.append(dict(cell=cell, port=port, lo=lo, hi=hi, member=m["id"], bits=mb))
            if not hit: bad.append(dict(cell=cell, port=port, lo=lo, hi=hi, member=None))
ids = {m["id"]: m for m in r8["members"]}
mem = []
for i, a in sorted(acc.items()):
    t = ids[i]; mem.append(dict(t, pad=t["pad"] + a, landed=t["landed"] + a, fixsolve_pad=a,
                                why="QC-FIXSOLVE: counted-parameter solver land pad"))
json.dump(dict(schema=r8["schema"], die=r8["die"], note="QC-FIXSOLVE land_r8_extra", members=mem), open(out, "w"), indent=1)
print(len(mem), "members;", "partial/missing:", len(bad)); [print(b) for b in bad[:8]]

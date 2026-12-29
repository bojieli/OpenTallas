#!/usr/bin/env python3
"""kv_tap_split.py ROW SEATS.json OUT_ROW.json [--limit 1000] [--target 900] [--gap 20] [--report OUT.tsv]

REVIEW-KVLEAF-GUNIT 29 Dec (COORD: add clock taps in the kv_leaf plan so the limit of 1,000 registers per tap can be met;
area and tap count are free; the limit is not raised).
Every register of SEATS (kv_leaf_seats.py output, {"relay_sites": {name: [x, y]}}) is booked on its nearest non-early tap
of ROW (L1, the same rule as kv_stage_plan.py and kv_leaf_seats.py).  While a tap carries more than --target registers,
its registers are split by k-means into ceil(load / target) groups and a new tap is added at the centre of every group
but the one nearest the old tap.  A new tap sits at the legal place nearest its group centre: its 12 x 6 um pad clear of
every hard-core halo, every channel under 60 um, every other tap pad, early taps included (--gap um, and never overlapping) and every seat (if a split gains nothing that way, the seat rule is dropped for that tap:
kv_leaf_seats.py then moves those seats off the pad).  Old taps are kept
(names, places).  OUT_ROW = ROW with the new taps appended (kind "kv_split", new: true, regs, far_um) and a
"tap_split" record.  Exit 1 if any tap is still over --limit or any new pad overlaps another tap pad.
"""
import collections, json, math, re, sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.cluster.vq import kmeans2

A = sys.argv
if len(A) < 4: sys.exit(__doc__)
opt = lambda k, d=None: A[A.index(k) + 1] if k in A else d
LIM = float(opt("--limit", 1000)); TGT = float(opt("--target", 900)); GAP = float(opt("--gap", 20))
D = json.load(open(A[1])); SEATS = json.load(open(A[2]))["relay_sites"]
W, H = D["outline_um"]; CW = 1.08; HALO = 1.08 + .02; S = 25.
B = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0], c["origin_um"][1] + c["outline_um"][1]) for c in D["hard_cores"]]
no = [(b[0] - HALO - CW, b[1] - HALO - .27, b[2] + HALO, b[3] + HALO) for b in B]
nar = []
E = [(-9, 0, 0, H), (W, 0, W + 9, H), (0, -9, W, 0), (0, H, W, H + 9)]
for a in B:            # identical to kv_leaf_seats.py / kv_stage_plan.py
    for b in B + E:
        if b is a: continue
        lo, hi = max(a[1], b[1]), min(a[3], b[3])
        if hi - lo > 0 and 0 < b[0] - a[2] < 60: nar.append((a[2] - CW, lo, b[0], hi))
        if b in E and hi - lo > 0 and 0 < a[0] - b[2] < 60: nar.append((b[2] - CW, lo, a[0], hi))
        lo, hi = max(a[0], b[0]), min(a[2], b[2])
        if hi - lo > 0 and 0 < b[1] - a[3] < 60: nar.append((lo - CW, a[3] - .27, hi, b[1]))
        if b in E and hi - lo > 0 and 0 < a[1] - b[3] < 60: nar.append((lo - CW, b[3] - .27, hi, a[1]))
GR = collections.defaultdict(list)
for q in no + nar:
    for i in range(int(q[0] // S), int(q[2] // S) + 1):
        for j in range(int(q[1] // S), int(q[3] // S) + 1): GR[i, j].append(q)
pad = lambda p: (p[0] - 6 - CW, p[1] - 3, p[0] + 6, p[1] + 3)   # the tap pad both tools reserve
ov = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def blocked(p):
    q = pad(p)
    if q[0] < 2 or q[1] < 2 or q[2] > W - 2 or q[3] > H - 2: return True
    cells = {(i, j) for i in range(int(q[0] // S), int(q[2] // S) + 1) for j in range(int(q[1] // S), int(q[3] // S) + 1)}
    return any(ov(q, b) for c in cells for b in GR.get(c, ()))


taps = [dict(t) for t in D.get("taps") or []]
NAMES = {t["name"] for t in taps}
KVS0 = max([int(m.group(1)) for m in (re.fullmatch(r"clk_kvs(\d+)", n) for n in NAMES) if m] + [0])   # new names follow the old ones
live = [t for t in taps if t.get("kind") != "early"]
# early taps carry no kv registers but their pads are real: a new pad must clear them like any other tap (#1994 review)
EARLY = np.array([t["xy"] for t in taps if t.get("kind") == "early"], float).reshape(-1, 2)
R = np.array(list(SEATS.values()), float)
seat_tree = cKDTree(R)


def free(p, tap_xy, seats_ok=False):
    if blocked(p): return False
    near = np.vstack([np.asarray(tap_xy, float).reshape(-1, 2), EARLY])
    if len(near) and np.min(np.abs(near - p).sum(1)) < GAP: return False
    if any(ov(pad(p), pad(e)) for e in near): return False   # pad overlap, whatever --gap says
    if seats_ok: return True
    q = pad(p)   # no seat inside the pad (+0.3 um)
    return not seat_tree.query_ball_point(((q[0] + q[2]) / 2, (q[1] + q[3]) / 2), r=max(q[2] - q[0], q[3] - q[1]) / 2 + .3, p=np.inf)


OFF = sorted(((a * 2.16, b * 2.16) for a in range(-60, 61) for b in range(-60, 61)), key=lambda v: abs(v[0]) + abs(v[1]))


def place(c, tap_xy, seats_ok=False):
    for dx, dy in OFF:
        p = np.array((round(c[0] + dx, 3), round(c[1] + dy, 3)))
        if free(p, tap_xy, seats_ok): return p
    return None


def assign():
    xy = np.array([t["xy"] for t in live], float)
    _, ix = cKDTree(xy).query(R, p=1)
    return xy, ix


before = None; added = []; nofit = []; prev = {}; relaxed = set()
for it in range(40):
    xy, ix = assign(); load = np.bincount(ix, minlength=len(live))
    if before is None: before = (int(load.max()), int((load > LIM).sum()), len(live))
    over = [k for k in np.argsort(-load) if load[k] > TGT]
    print("iter %d taps %d most %d over %d: %d over %d: %d" % (it, len(live), load.max(), TGT, len(over), LIM, int((load > LIM).sum())))
    if not over: break
    grew = 0
    for k in over:
        nm = live[k]["name"]
        if prev.get(nm, 9e9) <= load[k]: relaxed.add(nm)   # no gain last round: the seat-free pad was too far; let the seat tool move seats off the pad
        prev[nm] = int(load[k])
        P = R[ix == k]; n = int(math.ceil(len(P) / TGT))
        np.random.seed(len(P) * 7 + k)
        cen, _ = kmeans2(P, n, minit="++", iter=30)
        old = np.array(live[k]["xy"], float)
        order = np.argsort(np.abs(cen - old).sum(1))[1:]   # keep the old tap for the group nearest it
        txy = np.array([t["xy"] for t in live], float)
        for c in cen[order]:
            p = place(c, txy, nm in relaxed)
            if p is None: nofit.append((live[k]["name"], [round(float(v), 1) for v in c])); continue
            t = dict(name="clk_kvs%d" % (KVS0 + len(added) + 1), xy=[float(p[0]), float(p[1])], kind="kv_split", new=True, split_of=live[k]["name"], iter=it, pad_over_seats=nm in relaxed)
            live.append(t); added.append(t); txy = np.vstack([txy, p]); grew += 1
    if not grew: break
xy, ix = assign(); load = np.bincount(ix, minlength=len(live))
far = np.zeros(len(live))
np.maximum.at(far, ix, np.abs(R - xy[ix]).sum(1))
for k, t in enumerate(live): t["regs"] = int(load[k]); t["far_um"] = round(float(far[k]), 1)
byname = {t["name"]: t for t in live}
for t in taps:
    if t["name"] in byname: t.update(regs=byname[t["name"]]["regs"], far_um=byname[t["name"]]["far_um"])
out = dict(D); out["taps"] = taps + added
# self-check on the output: no new pad may overlap any other tap pad (early, old or new)
padhit = [(a["name"], b["name"]) for a in added for b in out["taps"] if b is not a and ov(pad(a["xy"]), pad(b["xy"]))]
if padhit: print("PAD OVERLAP new tap pads over other tap pads: %d %s" % (len(padhit), padhit[:8]))
out["tap_split"] = dict(pad_overlaps=len(padhit),tool="kv_tap_split.py", limit=LIM, target=TGT, seats=A[2], registers=len(R), taps_before=before[2], taps_added=len(added),
                        most_before=before[0], over_before=before[1], most_after=int(load.max()), over_after=int((load > LIM).sum()), farthest_um=round(float(far.max()), 1), no_place=nofit, pads_over_seats=sum(t.get("pad_over_seats", False) for t in added))
assert len({t["name"] for t in out["taps"]}) == len(out["taps"]), "tap names not unique"
json.dump(out, open(A[3], "w"), indent=1)
if opt("--report"):
    with open(opt("--report"), "w") as f:
        f.write("name\tx\ty\tkind\tregs\tfar_um\tsplit_of\n")
        for t in live: f.write("%s\t%.3f\t%.3f\t%s\t%d\t%.1f\t%s\n" % (t["name"], t["xy"][0], t["xy"][1], t.get("kind", "tap"), t["regs"], t["far_um"], t.get("split_of", "")))
r = out["tap_split"]
print("TAPSPLIT registers %d | taps %d -> %d (+%d) | most %d -> %d | over %d: %d -> %d | farthest register %.0f um | no legal place %d" % (
    r["registers"], r["taps_before"], r["taps_before"] + r["taps_added"], r["taps_added"], r["most_before"], r["most_after"], LIM, r["over_before"], r["over_after"], r["farthest_um"], len(nofit)))
ok = r["over_after"] == 0 and not padhit
print("TAPSPLIT PASS" if ok else "TAPSPLIT FAIL")
sys.exit(0 if ok else 1)

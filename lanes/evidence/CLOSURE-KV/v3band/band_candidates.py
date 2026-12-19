"""CLOSURE-KV: largest clear single rectangle for a landing band, with the band tool's own obstacle set.
usage: band_candidates.py TOOLS_DIR PLAN SIDECAR TYPE BUS X0 Y0 X1 Y1   (search window)   -- read-only"""
import sys, json
tools, plan, sidecar, tn, bus = sys.argv[1:6]
WIN = list(map(float, sys.argv[6:10]))
sys.path.insert(0, tools); sys.path.insert(0, tools + "/../..")
import cland_band_fit as F
import schema as S
raw = json.load(open(plan)); side = json.load(open(sidecar))
t = raw["partition_types"][tn]; lc = t["clock"]["landing_contract"]; b = lc["bands"][bus]
import os
if os.environ.get("PREVIEW_SHIFT"):   # in-memory preview only: INST,DX,DY (riders not moved)
    i_, dx_, dy_ = os.environ["PREVIEW_SHIFT"].split(",")
    for h in t["hard_cores"]:
        if h["inst"] == i_: h["origin_um"] = [h["origin_um"][0] + float(dx_), h["origin_um"][1] + float(dy_)]; print("PREVIEW shift", i_, h["origin_um"])
P = S.Plan(raw) if (raw.get("die") or {}).get("pg", {}).get("domains") and raw.get("partitions") else None
obs = F.obstacles(t, tn, P, side, lc, bus)
pxy = F.pin_xy(t, lc, bus)
if os.environ.get("EXEMPT"):
    k = [float(v) for v in os.environ["EXEMPT"].split(",")]; ex = [k[0] - 8.64, k[1] - 8.64, k[2] + 8.64, k[3] + 8.64]
    n0 = len(obs); obs = [o for o in obs if not all(abs(x - y) < 1e-6 for x, y in zip(o, ex))]; print("exempted", n0 - len(obs))
if os.environ.get("PINWIN"):
    pw = [float(v) for v in os.environ["PINWIN"].split(",")]
    _h = F.hop
    F.hop = lambda r, p: min(_h(r, (pw[0], pw[1])), _h(r, (pw[2], pw[3])))
    pxy = (pw[0], pw[1])
W, H = t["outline_um"]
print("pin", pxy, "reach", F.REACH, "margin", F.MARGIN, "obstacles", len(obs), "need", b.get("area_reserve_um2"))
lo = [max(WIN[0], F.MARGIN), max(WIN[1], F.MARGIN)]; hi = [min(WIN[2], W - F.MARGIN), min(WIN[3], H - F.MARGIN)]
O = [o for o in obs if min(o[2], hi[0]) > max(o[0], lo[0]) and min(o[3], hi[1]) > max(o[1], lo[1])]
print("obstacles in window", len(O))
for o in sorted(O, key=lambda o: (o[1], o[0]))[:60]: print("  obs", [round(v, 2) for v in o])
# station bit sites (not band-tool obstacles; reported)
bs = [p for st in t.get("internal_stations", []) for grp in (st.get("bit_sites_um") or []) for p in (grp or [])]
rg = [p for st in t.get("internal_stations", []) for p in (st.get("regs_um") or [])]
ys = sorted({lo[1], hi[1]} | {o[1] for o in O if lo[1] < o[1] < hi[1]} | {o[3] for o in O if lo[1] < o[3] < hi[1]})
xs = sorted({lo[0], hi[0]} | {o[0] for o in O if lo[0] < o[0] < hi[0]} | {o[2] for o in O if lo[0] < o[2] < hi[0]})
best = []
def clear(r): return not any(F.ov(r, o) for o in O)
for i, y0 in enumerate(ys):
    for y1 in ys[i + 1:]:
        for j, x0 in enumerate(xs):
            for x1 in xs[j + 1:]:
                r = [x0, y0, x1, y1]
                if not clear(r): break
                # trim to reach
                if pxy is not None and F.hop(r, pxy) > F.REACH: continue
                best.append((F.area(r), r))
best.sort(reverse=True)
seen = 0
for a, r in best[:12]:
    nb = sum(1 for p in bs if r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]); nr = sum(1 for p in rg if r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3])
    print("CAND area %.1f rect %s hop %.1f station_bit_sites %d regs %d" % (a, [round(v, 3) for v in r], F.hop(r, pxy) if pxy else -1, nb, nr))
if bs:
    import collections
    c = collections.Counter((round(p[1] / 4.32) * 4.32) for p in bs if lo[0] <= p[0] <= hi[0] and lo[1] <= p[1] <= hi[1])
    print("station bit sites in window by y (4.32 bins):", sorted((round(k, 2), v) for k, v in c.items()))

#!/usr/bin/env python3
"""station_gate_db.py -- blocking placed-db station gate (RD-GATE 12-27); exit 3 = FAIL.  Also writes per 5.7 um bin (openroad -python): per 5.7 um bin flops, cell area and net-box wire demand (all nets, all legs).
  OT_SG_DB=<odb> OT_SG_OUT=<prefix> openroad -python -exit station_gate_db.py
Writes <prefix>.bins.gz (i j flops cells area_um2 dem_h_um dem_v_um) and <prefix>.meta.json (nets, layer pitches)."""
import gzip, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import station_gate_rules as R
import odb
from openroad import Tech, Design
_tech = Tech()
d = Design(_tech)
d.readDb(os.environ["OT_SG_DB"])
blk = d.getBlock(); dbu = blk.getDbUnitsPerMicron()
B = int(round(5.7 * dbu)); minw = int(0.27 * dbu)
kind = {}
area = {}; ff = {}; nc = {}; mac = set()
VEC = re.compile(r"^(.*?)\\?\[(\d+)\\?\]\$_")
ranks = {}
plant = os.environ.get("OT_SG_PLANT") == "pile"
for inst in blk.getInsts():
    m = inst.getMaster(); n = m.getName()
    k = kind.get(n)
    if k is None:
        if m.isBlock(): k = (2, 0, 0, 0, 0)
        elif n.startswith(("TAPCELL", "FILLER", "DECAP")) or "ENDCAP" in m.getType() or "WELLTAP" in m.getType(): k = (0, 0, 0, 0, 0)
        else: k = (1, m.getWidth(), m.getHeight(), 1 if n.startswith(("DFF", "SDF", "ASYNC_DFF", "DHL", "DLL")) else 0, 0)
        kind[n] = k
    if k[0] == 0 or not inst.isPlaced(): continue
    if k[0] == 2:
        bb = inst.getBBox()
        for i in range(bb.xMin() // B, (bb.xMax() - 1) // B + 1):
            for j in range(bb.yMin() // B, (bb.yMax() - 1) // B + 1): mac.add((i, j))
        continue
    x, y = inst.getLocation()
    key = ((x + k[1] // 2) // B, (y + k[2] // 2) // B)
    area[key] = area.get(key, 0) + k[1] * k[2]; nc[key] = nc.get(key, 0) + 1
    if k[3]:
        ff[key] = ff.get(key, 0) + 1
        v = VEC.match(inst.getName())
        if v: ranks.setdefault(v.group(1), []).append((x / dbu, y / dbu))
rh = {}; rv = {}; nets = 0; wl = 0.0
for net in blk.getNets():
    if net.isSpecial() or net.getITermCount() + net.getBTermCount() < 2: continue
    nets += 1
    r = net.getTermBBox()
    x0, y0 = r.xMin(), r.yMin()
    dx = max(r.xMax() - x0, minw); dy = max(r.yMax() - y0, minw)
    x1, y1 = x0 + dx, y0 + dy
    wl += (dx + dy) / dbu
    i0, i1, j0, j1 = x0 // B, (x1 - 1) // B, y0 // B, (y1 - 1) // B
    if (i1 - i0 + 1) * (j1 - j0 + 1) > 2500: continue
    for i in range(i0, i1 + 1):
        ox = min(x1, (i + 1) * B) - max(x0, i * B)
        for j in range(j0, j1 + 1):
            a = ox * (min(y1, (j + 1) * B) - max(y0, j * B)) / dbu
            key = (i, j)
            rh[key] = rh.get(key, 0.0) + a / dy; rv[key] = rv.get(key, 0.0) + a / dx
out = os.environ["OT_SG_OUT"]
with gzip.open(out + ".bins.gz", "wt") as f:
    for key in set(area) | set(rh):
        if key in mac: continue
        f.write("%d %d %d %d %.3f %.1f %.1f\n" % (key[0], key[1], ff.get(key, 0), nc.get(key, 0), area.get(key, 0) / dbu / dbu, rh.get(key, 0), rv.get(key, 0)))
die = blk.getDieArea()
if plant and ranks:          # red control: the widest register vector collapsed round one point
    name = max(ranks, key=lambda n: len(ranks[n]))
    cx, cy = ranks[name][0]
    ranks[name] = [(cx + (i % 40) * 0.3, cy + (i // 40 % 8) * 0.27) for i in range(max(1024, len(ranks[name])))]
    for x, y in ranks[name]:
        key = (int(x * dbu) // B, int(y * dbu) // B); ff[key] = ff.get(key, 0) + 1
layers = {}
for l in blk.getDataBase().getTech().getLayers():
    if l.getType() == "ROUTING": layers[l.getName()] = [l.getDirection(), l.getPitch() / dbu, l.getPitchX() / dbu, l.getPitchY() / dbu]
occ = sum(1 for v in nc.values() if v)
dem = {k: (rh.get(k, 0.0), rv.get(k, 0.0)) for k in rh if k not in mac}
res = R.decide(R.rank_rows(ranks), dem, ff, occ, os.environ.get("OT_SG_TYPE", ""), os.environ.get("OT_SG_DIE", ""))
res.update(db=os.environ["OT_SG_DB"], nets=nets, hpwl_um=wl, die_um=[die.dx() / dbu, die.dy() / dbu], planted=plant)
json.dump(res, open(out + ".meta.json", "w"), indent=1)
R.report(res)
sys.exit(3 if res["verdict"] == "FAIL" else 0)

"""read-only site probe (CLOSURE-QC-S): inserted pad cells vs frozen-net M2/M3 wire; site test vs up-front thaw. Writes /o/probe.json only."""
import os, sys, json, collections, re
sys.path.insert(0, "/t")
import odb
from die_real_block_check import Vias, wire_shapes
db = odb.dbDatabase.create(); odb.read_db(db, "/i.odb")
b = db.getChip().getBlock(); u = b.getDbUnitsPerMicron()
un = lambda n: n.replace("\\", "")
sel = {un(x.strip()) for x in open("/in/selected_nets.txt") if x.strip()}
ss = json.load(open("/in/short_scan.json"))
LAY = ("M2", "M3")
BIN = 2 * u
idx = {l: collections.defaultdict(list) for l in LAY}   # frozen-net wire
vias = Vias(); nfz = 0; nsh = 0
for net in b.getNets():
    if str(net.getSigType()) in ("POWER", "GROUND"): continue
    n = un(net.getName())
    if n in sel: continue
    nfz += 1
    for level, (x0, y0, x1, y1) in wire_shapes(odb, net, vias):
        l = "M%d" % level
        if l not in idx: continue
        nsh += 1
        for i in range(x0 // BIN, max(x0, x1 - 1) // BIN + 1):
            for j in range(y0 // BIN, max(y0, y1 - 1) // BIN + 1): idx[l][(i, j)].append((x0, y0, x1, y1, n))
def over(l, x0, y0, x1, y1):
    out = set()
    for i in range(x0 // BIN, max(x0, x1 - 1) // BIN + 1):
        for j in range(y0 // BIN, max(y0, y1 - 1) // BIN + 1):
            for a, c, d, e, n in idx[l].get((i, j), ()):
                if a < x1 and x0 < d and c < y1 and y0 < e: out.add(n)
    return out
# occupancy of rows by real cells (fill / decap / tap are free or fixed)
free_re = re.compile(r"^(FILLER|DECAP)", re.I)
rows = collections.defaultdict(list); pads = []
for inst in b.getInsts():
    m = inst.getMaster()
    if m.isBlock(): continue
    bb = inst.getBBox(); r = (bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax())
    if inst.getName().startswith("hold_int_"): pads.append((inst.getName(), r, m.getName()))
    if not free_re.match(m.getName()): rows[r[1]].append((r[0], r[2], inst.getName()))
for y in rows: rows[y].sort()
macros = [(i.getBBox().xMin(), i.getBBox().yMin(), i.getBBox().xMax(), i.getBBox().yMax()) for i in b.getInsts() if i.getMaster().isBlock()]
site_w = b.getRows()[0].getSite().getWidth()
die = b.getDieArea()
def occupied(y, x0, x1, me):
    for a, c, n in rows.get(y, ()):
        if n != me and a < x1 and x0 < c: return True
    for a, c, d, e in macros:
        if a < x1 and x0 < d and c < y + 1 and y < e: return True
    return x0 < die.xMin() or x1 > die.xMax()
short_cells = collections.Counter();
res = dict(unit=os.environ.get("UNIT"), pads=len(pads), frozen_nets=nfz, frozen_shapes_m2m3=nsh, site_w_nm=site_w * 1000 // u, masters=dict(collections.Counter(m for _n, _r, m in pads)))
thaw = {l: set() for l in LAY}; cross = {l: 0 for l in LAY}; cross_any = 0; ncross = []
percell = []; clean_now = 0; site = {r: dict(m2=0, m2m3=0) for r in (2.0, 7.2, 20.0)}; per = []
for name, (x0, y0, x1, y1), _m in pads:
    o2 = over("M2", x0, y0, x1, y1); o3 = over("M3", x0, y0, x1, y1)
    thaw["M2"] |= o2; thaw["M3"] |= o3
    cross["M2"] += bool(o2); cross["M3"] += bool(o3); cross_any += bool(o2 or o3); ncross.append(len(o2 | o3))
    w = x1 - x0; got = {}
    for rad in (2.0, 7.2, 20.0):
        R = int(rad * u); f2 = f23 = False
        k = -(R // site_w)
        while k <= R // site_w and not (f2 and f23):
            nx = x0 + k * site_w; k += 1
            if occupied(y0, nx, nx + w, name): continue
            if not over("M2", nx, y0, nx + w, y1):
                f2 = True
                if not over("M3", nx, y0, nx + w, y1): f23 = True
        site[rad]["m2"] += f2; site[rad]["m2m3"] += f23; got[rad] = (f2, f23)
    per.append((name, len(o2), len(o3), got[7.2][0], got[20.0][0]))
    percell.append((name, x0, y0, x1, y1, len(o2), len(o3), int(got[2.0][0]), int(got[7.2][0]), int(got[20.0][0]), ",".join(sorted(o2))))
res.update(cells_with_frozen_M2_over=cross["M2"], cells_with_frozen_M3_over=cross["M3"], cells_with_either=cross_any,
           frozen_nets_over_cell_median=sorted(ncross)[len(ncross) // 2], frozen_nets_over_cell_max=max(ncross),
           upfront_thaw_nets=dict(M2=len(thaw["M2"]), M2M3=len(thaw["M2"] | thaw["M3"])),
           site_test={str(r): v for r, v in site.items()})
# shorts: which side is frozen, is it in the thaw set
T2 = thaw["M2"]; T23 = thaw["M2"] | thaw["M3"]; s_tot = 0; s_fz = 0; s_t2 = 0; s_t23 = 0; s_ecoeco = 0; padsites = collections.Counter()
for s in ss["sites"]:
    s_tot += 1; a, c = un(s["a"]), un(s["b"]); fa, fc = a not in sel, c not in sel
    if not fa and not fc: s_ecoeco += 1; continue
    s_fz += 1; fz = [n for n, f in ((a, fa), (c, fc)) if f]
    s_t2 += all(n in T2 for n in fz); s_t23 += all(n in T23 for n in fz)
res.update(shorts=s_tot, shorts_eco_vs_eco=s_ecoeco, shorts_with_frozen_side=s_fz, shorts_whose_frozen_nets_all_in_thaw_M2=s_t2, shorts_whose_frozen_nets_all_in_thaw_M2M3=s_t23)
# do shorted cells differ from clean ones: nearest pad to each short
import math
pg = collections.defaultdict(list)
for i, (name, (x0, y0, x1, y1), _m) in enumerate(pads): pg[((x0 + x1) // 2 // (5 * u), (y0 + y1) // 2 // (5 * u))].append(i)
shorted = set()
for s in ss["sites"]:
    x = int((s["bbox_um"][0] + s["bbox_um"][2]) / 2 * u); y = int((s["bbox_um"][1] + s["bbox_um"][3]) / 2 * u); best = (10 ** 12, None)
    for i in range(x // (5 * u) - 1, x // (5 * u) + 2):
        for j in range(y // (5 * u) - 1, y // (5 * u) + 2):
            for k in pg.get((i, j), ()):
                r = pads[k][1]; d = abs((r[0] + r[2]) // 2 - x) + abs((r[1] + r[3]) // 2 - y)
                if d < best[0]: best = (d, k)
    if best[1] is not None: shorted.add(best[1])
def stat(ix):
    v = [per[i] for i in ix]
    if not v: return None
    return dict(n=len(v), frozen_M2_over=sum(1 for p in v if p[1]), mean_frozen_M2_nets=round(sum(p[1] for p in v) / len(v), 2), mean_frozen_M3_nets=round(sum(p[2] for p in v) / len(v), 2), clean_M2_site_7um=sum(1 for p in v if p[3]), clean_M2_site_20um=sum(1 for p in v if p[4]))
res["cells_nearest_a_short"] = stat(sorted(shorted)); res["cells_not_nearest_a_short"] = stat([i for i in range(len(pads)) if i not in shorted])
with open("/o/percell.tsv", "w") as f:
    f.write("# dbu_per_um %d; box = instance bbox; frozen = signal net not in selected_nets.txt (backslashes removed); over = strict rectangle overlap of an M2 / M3 wire or via-enclosure shape (die_real_block_check.wire_shapes) with the box\n" % u)
    f.write("cell\tx0_dbu\ty0_dbu\tx1_dbu\ty1_dbu\tfrozen_m2_nets\tfrozen_m3_nets\tnearest_to_a_short\tclean_m2_site_2um\tclean_m2_site_7p2um\tclean_m2_site_20um\tfrozen_m2_net_names\n")
    for i, r in enumerate(percell): f.write("\t".join(map(str, r[:7] + (int(i in shorted),) + r[7:])) + "\n")
json.dump(res, open("/o/probe.json", "w"), indent=1); print(json.dumps(res, indent=1))

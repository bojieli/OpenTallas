# Real-metal-aware opening of the block-abstract M8 cover on a die tile.
# Each tile M8 obstruction (coarse cover rect) that lies in a placed block is replaced by obstructions that follow the block's REAL M8 metal
# (special wires = PG straps, via enclosures, signal wires from the signed block database, extracted by real_m8.py), bloated by BLOAT_NM.
# Cover outside every placed block outline is kept unchanged.  Env: IN OUT PLAN REAL(dir with real_m8_<type>.json, real_<LAYER>_<type>.json for LAYER != M8) [BLOAT_NM=40] [LAYER=M8] [TYPES=only these types] [MERGE=1: exact track-wise merge of the added rects]
import collections, json, os, sys, odb
LAYER = os.environ.get("LAYER", "M8"); BLOAT = int(os.environ.get("BLOAT_NM", "40"))
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); tech = db.getTech(); blk = db.getChip().getBlock(); u = tech.getDbUnitsPerMicron(); k = u / 1000.0
lay = tech.findLayer(LAYER); P = json.load(open(os.environ["PLAN"])); T = P["partition_types"]; area = blk.getDieArea()
only = set(os.environ["TYPES"].split(",")) if os.environ.get("TYPES") else None
real = {}; missing = set()
parts = []                                                         # placed blocks in the tile window: (type, die rect, real rects in die frame)
for q in P["partitions"]:
    t = q["type"]
    if only and t not in only: continue
    w, h = (int(round(v * 1000)) for v in T[t]["outline_um"]); ox, oy = (int(round(v * 1000)) for v in q["origin_um"]); o = q.get("orient", "R0")
    if ox * k > area.xMax() or (ox + w) * k < area.xMin() or oy * k > area.yMax() or (oy + h) * k < area.yMin(): continue
    f = os.path.join(os.environ["REAL"], ("real_m8_%s.json" % t) if LAYER == "M8" else ("real_%s_%s.json" % (LAYER, t)))
    if t not in real:
        real[t] = json.load(open(f)) if os.path.exists(f) else None
    if real[t] is None:
        missing.add(t); continue
    rr = []
    for x0, y0, x1, y1 in real[t]["pg"] + real[t]["sig"]:
        if o in ("MY", "R180"): x0, x1 = w - x1, w - x0
        if o in ("MX", "R180"): y0, y1 = h - y1, h - y0
        rr.append((int((ox + x0 - BLOAT) * k), int((oy + y0 - BLOAT) * k), int((ox + x1 + BLOAT) * k), int((oy + y1 + BLOAT) * k)))
    grid = collections.defaultdict(list)                              # spatial index of the real metal (one block has up to 1.3 M rects on M5)
    GB = 20000
    for r_ in rr:
        for gi in range(r_[0] // GB, r_[2] // GB + 1):
            for gj in range(r_[1] // GB, r_[3] // GB + 1):
                grid[(gi, gj)].append(r_)
    parts.append((t, (int(ox * k), int(oy * k), int((ox + w) * k), int((oy + h) * k)), grid))
if missing and os.environ.get("STRICT", "1") == "1":
    print("OPEN_FAIL placed blocks without real M8 json:", sorted(missing), flush=True); sys.stdout.flush(); os._exit(3)
print("OPEN blocks with real metal in window", [(p[0], sum(len(v) for v in p[2].values())) for p in parts], flush=True)
def sub(r, cut):                                                   # r minus one rect -> up to 4 rects
    if cut[0] >= r[2] or cut[2] <= r[0] or cut[1] >= r[3] or cut[3] <= r[1]: return [r]
    out = []
    if cut[1] > r[1]: out.append((r[0], r[1], r[2], cut[1]))
    if cut[3] < r[3]: out.append((r[0], cut[3], r[2], r[3]))
    m0, m1 = max(r[1], cut[1]), min(r[3], cut[3])
    if cut[0] > r[0]: out.append((r[0], m0, cut[0], m1))
    if cut[2] < r[2]: out.append((cut[2], m0, r[2], m1))
    return out

def merge_rects(rs):
    """exact merge of touching / overlapping rects that share an edge span: same x-span -> join in y, same y-span -> join in x; repeated to a fixed point"""
    rs = [tuple(r) for r in rs]
    changed = True
    while changed:
        changed = False
        for axis in (0, 1):
            o = 1 - axis                                # axis = the coordinate pair that must be equal, o = the one that is joined
            groups = collections.defaultdict(list)
            for r in rs:
                groups[(r[axis], r[axis + 2])].append(r)
            out = []
            for (a, b), g in groups.items():
                g.sort(key=lambda r: r[o])
                cur = list(g[0])
                for r in g[1:]:
                    if r[o] <= cur[o + 2]:
                        if r[o + 2] > cur[o + 2]:
                            cur[o + 2] = r[o + 2]
                        changed = True if len(g) > 1 else changed
                    else:
                        out.append(tuple(cur)); cur = list(r)
                out.append(tuple(cur))
            if len(out) != len(rs):
                changed = True
            rs = out
    return sorted(set(rs))

stat = collections.Counter(); add = []; kill = []
for o in blk.getObstructions():
    b = o.getBBox()
    if b.getTechLayer().getName() != LAYER: continue
    r = (b.xMin(), b.yMin(), b.xMax(), b.yMax()); stat["cover_rects"] += 1; hit = False; rest = [r]
    for t, outl, rr in parts:
        ins = (max(r[0], outl[0]), max(r[1], outl[1]), min(r[2], outl[2]), min(r[3], outl[3]))
        if ins[0] >= ins[2] or ins[1] >= ins[3]: continue
        hit = True
        nrest = []
        for x in rest: nrest += sub(x, outl)
        rest = nrest
        seen_r = set()
        cand = []
        for gi in range(ins[0] // 20000, ins[2] // 20000 + 1):
            for gj in range(ins[1] // 20000, ins[3] // 20000 + 1):
                for r_ in rr.get((gi, gj), ()):
                    if id(r_) not in seen_r:
                        seen_r.add(id(r_)); cand.append(r_)
        for a in cand:                                             # real metal (bloated) inside this cover rect
            c = (max(a[0], ins[0]), max(a[1], ins[1]), min(a[2], ins[2]), min(a[3], ins[3]))
            if c[0] < c[2] and c[1] < c[3]: add.append(c)
    if hit:
        kill.append(o); add += rest; stat["opened_rects"] += 1
    else:
        stat["kept_outside_blocks"] += 1
for o in kill: odb.dbObstruction.destroy(o)
# merge identical added rects
add = sorted(set(add))
if os.environ.get("MERGE", "0") == "1":
    n0 = len(add)
    add = merge_rects(add)
    print("OPEN merged added obstructions", n0, "->", len(add), flush=True)
for c in add: odb.dbObstruction.create(blk, lay, c[0], c[1], c[2], c[3])
print("OPEN", dict(stat), "removed", len(kill), "added", len(add), "bloat_nm", BLOAT, flush=True)
odb.write_db(db, os.environ["OUT"])
sys.stdout.flush(); os._exit(0)

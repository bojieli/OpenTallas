# Bay-box opening of the block-abstract cover on a die tile (QC die clock cells inside bays).
# The tile holds a block only as its abstract's OBS cover; a die clock cell placed on a legal bay (clock_free_bays map of the REAL block db: no signal metal,
# no cell, clear via columns) sits on cover rows and its M1..M8 via stack shorts against them.  This cuts each cover rect on LAYERS to the outside of
# the bay box (cell body + MARGIN_NM) and adds back only the REAL block metal that falls inside the box (REAL_BOX json: [[layer, x0, y0, x1, y1] ...] in die um),
# bloated by BLOAT_NM and clipped to the box.  Everything else stays unchanged.
# Env: IN OUT [BOXES=json file of [x0,y0,x1,y1] die um | CK=1: boxes = bbox of every ck_* instance] [CK_PREFIX=ck_] [MARGIN_NM=54] [LAYERS=M1,...,M8]
#      [ADD_ONLY=1: the cover is already cut (tile opened earlier, pristine region lost): only add the REAL_BOX metal inside the boxes, bloated by BLOAT_NM, clipped to the box]
#      [GROW_NM=n: no cut; every obstruction on LAYERS that touches a box is grown by n nm on all sides (more keep-away from the real metal behind it)]
#      [REAL_BOX=json] [BLOAT_NM=40] [MASTER=CKINVDCx16_ASAP7_75t_R: only these masters when CK=1 (empty = all ck_ instances)]
import collections, json, os, sys, odb
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); tech = db.getTech(); blk = db.getChip().getBlock(); u = tech.getDbUnitsPerMicron(); k = u / 1000.0
LAYERS = os.environ.get("LAYERS", "M1,M2,M3,M4,M5,M6,M7,M8").split(","); MARGIN = int(os.environ.get("MARGIN_NM", "54")); BLOAT = int(os.environ.get("BLOAT_NM", "40"))
boxes = []
if os.environ.get("BOXES"):
    boxes += [(int(a * 1000 * k), int(b * 1000 * k), int(c * 1000 * k), int(d * 1000 * k)) for a, b, c, d in json.load(open(os.environ["BOXES"]))]
if os.environ.get("CK") == "1":
    pre, mas = os.environ.get("CK_PREFIX", "ck_"), os.environ.get("MASTER", "CKINVDCx16_ASAP7_75t_R")
    for i in blk.getInsts():
        if i.getName().startswith(pre) and (not mas or i.getMaster().getName() == mas):
            b = i.getBBox(); boxes.append((b.xMin(), b.yMin(), b.xMax(), b.yMax()))
if not boxes:
    print("BOXOPEN_FAIL no boxes"); sys.stdout.flush(); os._exit(3)
m_ = int(MARGIN * k)
boxes = [(a - m_, b - m_, c + m_, d + m_) for a, b, c, d in boxes]
real = collections.defaultdict(list)
if os.environ.get("REAL_BOX"):
    for L, a, b, c, d in json.load(open(os.environ["REAL_BOX"])):
        real[L].append((int(a * 1000 * k), int(b * 1000 * k), int(c * 1000 * k), int(d * 1000 * k)))
grid = collections.defaultdict(list); GB = 20000
for bx in boxes:
    for gi in range(bx[0] // GB, bx[2] // GB + 1):
        for gj in range(bx[1] // GB, bx[3] // GB + 1):
            grid[(gi, gj)].append(bx)
def boxes_hit(r):
    out = {}
    for gi in range(r[0] // GB, r[2] // GB + 1):
        for gj in range(r[1] // GB, r[3] // GB + 1):
            for bx in grid.get((gi, gj), ()):
                if bx[0] < r[2] and bx[2] > r[0] and bx[1] < r[3] and bx[3] > r[1]: out[id(bx)] = bx
    return list(out.values())
def sub(r, cut):
    if cut[0] >= r[2] or cut[2] <= r[0] or cut[1] >= r[3] or cut[3] <= r[1]: return [r]
    o = []
    if cut[1] > r[1]: o.append((r[0], r[1], r[2], cut[1]))
    if cut[3] < r[3]: o.append((r[0], cut[3], r[2], r[3]))
    m0, m1 = max(r[1], cut[1]), min(r[3], cut[3])
    if cut[0] > r[0]: o.append((r[0], m0, cut[0], m1))
    if cut[2] < r[2]: o.append((cut[2], m0, r[2], m1))
    return o
def real_add(a, bx, lim, bloat):
    # a REAL_BOX rect bloated by bloat and clipped to the box bx and to lim (None = no further limit); None when empty
    c = (max(a[0] - bloat, bx[0]), max(a[1] - bloat, bx[1]), min(a[2] + bloat, bx[2]), min(a[3] + bloat, bx[3]))
    if lim: c = (max(c[0], lim[0]), max(c[1], lim[1]), min(c[2], lim[2]), min(c[3], lim[3]))
    return c if c[0] < c[2] and c[1] < c[3] else None
stat = collections.Counter(); kill = []; add = []
if os.environ.get("GROW_NM"):
    gr = int(int(os.environ["GROW_NM"]) * k)
    for o in list(blk.getObstructions()):
        b = o.getBBox(); L = b.getTechLayer().getName()
        if L in LAYERS and boxes_hit((b.xMin(), b.yMin(), b.xMax(), b.yMax())):
            kill.append(o); add.append((L, (b.xMin() - gr, b.yMin() - gr, b.xMax() + gr, b.yMax() + gr))); stat["grown_" + L] += 1
    for o in kill: odb.dbObstruction.destroy(o)
    for L, c in sorted(set(add)): odb.dbObstruction.create(blk, tech.findLayer(L), c[0], c[1], c[2], c[3])
    print("BOXOPEN grow", len(boxes), "boxes;", dict(stat), flush=True)
    odb.write_db(db, os.environ["OUT"]); sys.stdout.flush(); os._exit(0)
if os.environ.get("ADD_ONLY") == "1":
    for bx in boxes:
        for L in LAYERS:
            for a in real.get(L, ()):
                c = real_add(a, bx, None, int(BLOAT * k))
                if c: add.append((L, c)); stat["real_back_" + L] += 1
for o in ([] if os.environ.get("ADD_ONLY") == "1" else blk.getObstructions()):
    b = o.getBBox(); L = b.getTechLayer().getName()
    if L not in LAYERS: continue
    r = (b.xMin(), b.yMin(), b.xMax(), b.yMax()); hit = boxes_hit(r)
    if not hit: continue
    pieces = [r]
    for bx in hit:
        nxt = []
        for p in pieces: nxt += sub(p, bx)
        pieces = nxt
    kill.append(o); stat["cover_cut_" + L] += 1
    for p in pieces: add.append((L, p))
    for bx in hit:
        for a in real.get(L, ()):
            c = real_add(a, bx, r, int(BLOAT * k))
            if c: add.append((L, c)); stat["real_back_" + L] += 1
for o in kill: odb.dbObstruction.destroy(o)
for L, c in sorted(set(add)): odb.dbObstruction.create(blk, tech.findLayer(L), c[0], c[1], c[2], c[3])
print("BOXOPEN", len(boxes), "boxes; cover rects cut", len(kill), "; obstructions added", len(set(add)), dict(stat), flush=True)
odb.write_db(db, os.environ["OUT"])
sys.stdout.flush(); os._exit(0)

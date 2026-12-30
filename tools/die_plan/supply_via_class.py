#!/usr/bin/env python3
"""Which via-width markers of a routed database are the standard supply grid, and which are defects.

OWNER 2026-12-25 (about 19:00 PST, relayed by COORD): VDD/VSS vias of the GENERATED standard supply grid count as deck-only for V4.M5.AUX.2 and
V2.M3.AUX.2 ("V(x) must be exactly as wide as the wire above it", ASAP7 manual 3.13 / 3.15).  A signal via on a pin that is too wide keeps blocking.
The same answer names "V5.M6.AUX.2 if same form" (COORD relay of 2026-12-27): a V5 is covered only when it has that same form, i.e. it passes every
criterion below exactly as a V4 does: a cut narrower than the M6 above it, in a generated supply-grid array, under a strap of its own net.

  supply_via_class.py --odb 6_final.odb --out class.json --grid-recipe pdn.tcl [--markers new_markers.jsonl | --lyrdb core.lyrdb]

Every V2 / V4 / V5 cut of the database is compared with the merged metal above it, so the answer does not depend on how the deck counts (it reports a
marker inside a via definition once, however often the definition is used).  A narrower cut is COVERED only when ALL of this holds:
  1. layer V2, V4 or V5;
  2. the cut belongs to a via of a special net of type POWER or GROUND, drawn as grid (shape type STRIPE);
  3. the via definition is a generated array: block via VIA<a><b>_<rows>_<cols>_<pitch>_<pitch> whose cuts are exactly that array of the technology
     via's own cut (a hand-drawn definition, a plain technology via and any other shape are not);
  4. the generator puts it there: the grid is removed and made again from --grid-recipe, and the new grid has the same via at the same point on the
     same net.  Without a recipe nothing is covered;
  5. all metal at the cut, above and below, is of the same net (one other net, or a macro / block pin of another net, blocks);
  6. the connection is closed: the cut lies inside both metals, a strap of the net runs over a V4 or a V5, the next via of the
     stack stands on a V2, and another via or wire of the net meets it below.
Everything else that is narrower BLOCKS, with the first reason that failed.
The recipe must be the block's own (COORD 2026-12-25): with a kit, --kit-recipe names its pdn.tcl and the hashes must be equal; without one the recipe has
to come from the repository (--recipe-source COMMIT:PATH).  Either way the new grid must equal the old one in both directions: same net, place, via
definition, boxes of the definition and number.  One via only in the old or only in the new grid and nothing is covered.
V5.M6.AUX.2: the deck tests vertical edges on a horizontal layer and so reports a V5 that fills its M6 wire exactly.  Here V5 is judged by geometry:
as wide as the M6 = legal; narrower = BLOCKS unless it is the generated supply grid by the criteria above; a signal or clock V5 always blocks.
DECLARED REMOVALS (COORD 2026-12-26): a database from which grid vias were taken out after the grid was made (a repair) no longer equals its recipe.
--declared-removals FILE names every via taken out, one "net viadefinition x y" per line (database units, the via's origin).  Criterion 4 then holds only
when (a) no via of the database is outside the recipe grid, (b) the vias of the recipe grid that the database lacks are EXACTLY the listed ones, with
multiplicity (an unlisted removal or a listed via that is still there blocks), (c) every listed via is a form this tool would block, never a generated
array: its definition has exactly ONE cut, and (d) the supply connectivity check of sign-off (pg_connectivity.py) measures PASS on the database.
Anything else: nothing is covered.
LIMIT: only vias are compared with the recipe, not wires (with or without this option): a database whose supply straps were cut still reads as the same grid
as long as its vias match, and connectivity only asks that each net is still one network.  IR drop is not measured.
Reads only.  exit 0 = nothing blocks, 1 = something blocks, 2 = no verdict (never a pass)."""
import argparse, collections, hashlib, json, math, os, re, subprocess, sys
from pathlib import Path

SCHEMA = "opentallas.supply_via_class.v1"
IMAGE = "openroad/orfs:asap7lock-ot6"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
RULE = {"V2": "V2.M3.AUX.2", "V4": "V4.M5.AUX.2", "V5": "V5.M6.AUX.2"}
COVERABLE = frozenset({"V2", "V4", "V5"})
METALS = {"V2": ("M2", "M3"), "V4": ("M4", "M5"), "V5": ("M5", "M6")}
VERTICAL = {"M3": True, "M5": True, "M6": False}            # routing direction of the metal above the cut
ARRAY = re.compile(r"^VIA(\d)(\d)_(\d+)_(\d+)_(\d+)_(\d+)$")
SUPPLY = frozenset({"POWER", "GROUND"})


def generated_array(via, tech):
    """via = dict(name, block, boxes=[[layer, x0, y0, x1, y1]...]) ; tech = {technology via name: its boxes}.  True only for the grid's own array form"""
    m = ARRAY.match(via["name"])
    if not m or not via.get("block"):
        return False
    a, b, rows, cols, p1, p2 = map(int, m.groups())
    base = tech.get("VIA%d%d" % (a, b))
    cut = "V%d" % a
    if b != a + 1 or rows * cols < 2 or not base:
        return False
    one = [q for q in base if q[0] == cut]
    got = sorted(tuple(q[1:]) for q in via["boxes"] if q[0] == cut)
    if len(one) != 1 or len(got) != rows * cols:
        return False
    w, h = one[0][3] - one[0][1], one[0][4] - one[0][2]
    for px, py in {(p1, p2), (p2, p1)}:                      # the name gives both pitches; which one is x follows from the cuts
        for nx, ny in {(cols, rows), (rows, cols)}:
            want = sorted((round(-((nx - 1) * px + w) / 2 + i * px), round(-((ny - 1) * py + h) / 2 + j * py),
                           round(-((nx - 1) * px + w) / 2 + i * px) + w, round(-((ny - 1) * py + h) / 2 + j * py) + h) for i in range(nx) for j in range(ny))
            if want == got:
                return True
    return False


def span(cut, metal, vertical):
    """widest extent, across the wire, of the merged metal at the cut.  The cut is taken slice by slice along the wire, so metal over a part of it counts"""
    lo, hi = (0, 2) if vertical else (1, 3)
    a, b = (1, 3) if vertical else (0, 2)
    metal = [m for m in metal if m[0] <= cut[2] and m[2] >= cut[0] and m[1] <= cut[3] and m[3] >= cut[1]]
    edge = sorted({cut[a], cut[b]} | {v for m in metal for v in (m[a], m[b]) if cut[a] < v < cut[b]})
    best = (cut[lo], cut[hi])
    for u, v in zip(edge, edge[1:]):
        x0, x1 = cut[lo], cut[hi]
        seg = [(m[lo], m[hi]) for m in metal if m[a] <= u and m[b] >= v]
        grew = True
        while grew:
            grew = False
            for p, q in seg:
                if p <= x1 and q >= x0 and (p < x0 or q > x1):
                    x0, x1, grew = min(x0, p), max(x1, q), True
        best = (min(best[0], x0), max(best[1], x1))
    return best


REGEN = """# the supply grid of the database is removed and made again from the recipe; the via list of the new grid is the proof of position
read_db $::env(SVC_ODB)
set b [ord::get_db_block]
proc ot_vias {b} {
  set l {}
  foreach n [$b getNets] { foreach w [$n getSWires] { foreach z [$w getWires] { if {[$z isVia]} {
    set v [$z getTechVia]
    if {$v == "NULL"} { set v [$z getBlockVia] }
    lappend l "[$n getName] [$v getName] [$z getViaXY]" } } } }
  return $l
}
proc ot_defs {b} {
  set l {}
  foreach n [$b getNets] { foreach w [$n getSWires] { foreach z [$w getWires] { if {[$z isVia]} {
    set v [$z getTechVia]
    if {$v == "NULL"} { set v [$z getBlockVia] }
    if {[info exists seen([$v getName])]} { continue }
    set seen([$v getName]) 1
    set q {}
    foreach x [$v getBoxes] { lappend q "[[$x getTechLayer] getName],[$x xMin],[$x yMin],[$x xMax],[$x yMax]" }
    lappend l "[$v getName] [join [lsort $q] ;]" } } } }
  return $l
}
proc ot_write {name l} { set f [open $name w]; foreach q $l { puts $f $q }; close $f }
set l [ot_vias $b]
ot_write $::env(SVC_GRID).old $l
ot_write $::env(SVC_GRID).olddefs [ot_defs $b]
puts "SVC_BEFORE [llength $l]"
pdngen -ripup
puts "SVC_EMPTY [llength [ot_vias $b]]"
source $::env(SVC_RECIPE)
pdngen
set l [ot_vias $b]
puts "SVC_AFTER [llength $l]"
ot_write $::env(SVC_GRID).newdefs [ot_defs $b]
ot_write $::env(SVC_GRID) $l
"""


def grid_vias(text, lo=None, hi=None):
    """the via list of the regenerated grid (a string or lines) -> {(net, via definition, x, y)}; lo / hi keep only vias whose origin x is in that range"""
    out = set()
    for line in (text.splitlines() if isinstance(text, str) else text):
        f = line.replace("{", " ").replace("}", " ").split()
        if len(f) != 4:
            raise ValueError("unreadable line in the regenerated grid: %r" % line[:80])
        x = int(f[2])
        if (lo is None or x >= lo) and (hi is None or x <= hi):
            out.add((f[0], f[1], x, int(f[3])))
    return out


BAND_PAD = 10000                                              # database units: far more than a cut or a via is wide


def band_edges(x0, x1, n):
    """the die cut into n vertical bands -> [(lo, hi)]; the ends are open, so every x is in exactly one band"""
    e = [x0 + (x1 - x0) * i // n for i in range(1, n)]
    return list(zip([-math.inf] + e, e + [math.inf]))


def via_list(text):
    return collections.Counter(tuple(x.replace("{", " ").replace("}", " ").split()) for x in text.splitlines() if x.strip())


def read_removals(text):
    """the declared removal list -> Counter of (net, viadefinition, x, y); raises on anything that is not such a line or on an empty list"""
    got = collections.Counter()
    for line in text.splitlines():
        f = line.split()
        if not f or f[0].startswith("#"):
            continue
        if len(f) != 4:
            raise ValueError("unreadable line in the declared removals: %r" % line[:80])
        got[(f[0], f[1], str(int(f[2])), str(int(f[3])))] += 1
    if not got:
        raise ValueError("the declared removal list is empty")
    return got


def cut_count(definition):
    """"M4,..  M5,..  V4,.." -> the number of cut boxes of a via definition"""
    return sum(1 for b in re.split(r"[\s;]+", definition or "") if re.match(r"V\d+,", b))


def same_grid(old, new, old_defs, new_defs, removed=None):
    """the two via lists and the boxes of their definitions -> dict(only_old, only_new, definitions_differ, exact, examples); counts with multiplicity.
    removed = Counter of declared removals: the database (old) may then lack exactly those vias of the recipe grid (new), no other and no fewer"""
    a, b = via_list(old), via_list(new)
    d, e = (dict(x.split(" ", 1) for x in t.splitlines() if x.strip()) for t in (old_defs, new_defs))
    listed = removed or collections.Counter()
    used = {k[1] for k in a} | {k[1] for k in b - listed}       # a definition used only by listed, removed vias has nothing left to compare
    differ = sorted(k for k in used if not d.get(k) or d.get(k) != e.get(k))
    gone, more = a - b, b - a
    unlisted, still = more - listed, listed - more
    out = dict(only_old=sum(gone.values()), only_new=sum(more.values()), definitions_differ=differ, exact=bool(a) and not gone and not unlisted
               and not still and not differ, examples=[" ".join(k) for k in sorted(gone)[:5]] + ["+ " + " ".join(k) for k in sorted(more)[:5]])
    if removed is not None:
        arrays = {k: n for k, n in listed.items() if cut_count(e.get(k[1])) != 1}      # only a single-cut via may be declared removed
        out["exact"] = out["exact"] and not arrays
        out["listed_not_single_cut"] = sum(arrays.values())
        out.update(declared_removals=sum(listed.values()), unlisted_removals=sum(unlisted.values()), listed_not_removed=sum(still.values()),
                   examples=["off-recipe " + " ".join(k) for k in sorted(gone)[:5]] + ["unlisted " + " ".join(k) for k in sorted(unlisted)[:5]]
                   + ["listed, not removed " + " ".join(k) for k in sorted(still)[:5]] + ["listed, not single-cut " + " ".join(k) for k in sorted(arrays)[:5]])
    return out


def pg_connectivity(odb, out):
    """the sign-off supply connectivity check on this database -> its measurement verdict ("PASS" is the only one accepted here)"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import pg_connectivity as PG
    r = PG.run(odb, Path(out).with_suffix(".pg"), IMAGE, OPENROAD, docker="docker")
    return r.get("finding_verdict", r.get("verdict"))


def inside(cut, m):
    return m[0] <= cut[0] and m[1] <= cut[1] and m[2] >= cut[2] and m[3] >= cut[3]


def judge(cut, layer, own, up, down):
    """cut = [x0,y0,x1,y1]; own = dict(net, sig, special, shape, array, regenerated, id); up / down = [dict(box, net, sig, kind, id)] touching the cut.
    -> (class, reason): LEGAL (as wide as the wire), COVERED, BLOCKS"""
    vert = VERTICAL[METALS[layer][1]]
    lo, hi = (0, 2) if vert else (1, 3)
    got = span(cut, [s["box"] for s in up], vert)
    if not any(inside(cut, s["box"]) for s in up):
        return "BLOCKS", "the cut is not inside the metal above it"
    if got == (cut[lo], cut[hi]):
        return "LEGAL", "as wide as the metal above"
    text = "%d nm in %d nm metal" % (cut[hi] - cut[lo], got[1] - got[0])
    if own["sig"] not in SUPPLY or not own["special"]:
        return "BLOCKS", "signal or clock via, " + text
    if layer not in COVERABLE:
        return "BLOCKS", "supply via on a layer the ruling does not name, " + text
    other = sorted({s["net"] for s in up + down if s["net"] != own["net"]})
    if other:
        return "BLOCKS", "metal of another net at the cut (%s)" % other[0]
    if own["shape"] != "STRIPE" or not own["array"]:
        return "BLOCKS", "not the generated grid array (hand-made or single supply via), " + text
    if not own["regenerated"]:
        return "BLOCKS", "the regenerated grid has no such via here (placed by hand, or no recipe given), " + text
    if not any(inside(cut, s["box"]) for s in down):
        return "BLOCKS", "the cut is not inside the metal below it"
    if layer in ("V4", "V5") and not any(s["kind"] == "strap" and inside(cut, s["box"]) for s in up):
        return "BLOCKS", "no strap of the net over the cut"
    if not any(s["id"] != own["id"] for s in up):             # V2: the M3 pad carries no strap, the next via of the stack must stand on it
        return "BLOCKS", "nothing of the net above the via: the connection is open"
    if not any(s["id"] != own["id"] for s in down):
        return "BLOCKS", "nothing of the net below the via: the connection is open"
    return "COVERED", "generated supply grid, " + text


def summarize(rows, top=20):
    """rows = [(layer, class, reason, via name, sig, cut box, net)], any iterable -> the per-rule numbers and the first places"""
    rule = {}
    where = collections.defaultdict(list)
    count = 0
    for layer, cls, why, via, sig, box, net in rows:
        count += 1
        r = rule.setdefault(RULE[layer], dict(LEGAL=0, COVERED=0, BLOCKS=0, blocks_by_reason={}))
        r[cls] += 1
        if cls == "BLOCKS":
            k = "%s [%s %s]" % (why, sig, via)
            r["blocks_by_reason"][k] = r["blocks_by_reason"].get(k, 0) + 1
            if len(where[k]) < top:
                where[k].append(dict(box=list(box), net=net))
    n = sum(r["BLOCKS"] for r in rule.values())
    return dict(cuts=count, rules=rule, blocking=n, places=dict(where), verdict="NO-VERDICT" if not count else "BLOCKS" if n else "COVERED")


def split_markers(markers, rows, dbu):
    """markers = [dict(category, bbox um)] -> {category: dict(grid=n, blocks=n)}: a marker is grid only when every narrower cut under it is COVERED and there
    is one; a marker over no cut of this database (it lies inside a core) blocks"""
    out = {}
    layer_of = {v: k for k, v in RULE.items()}
    idx = collections.defaultdict(list)
    for r in rows:
        for i in range(r[5][0] // 1000, r[5][2] // 1000 + 1):
            for j in range(r[5][1] // 1000, r[5][3] // 1000 + 1):
                idx[(r[0], i, j)].append(r)
    for m in markers:
        layer = layer_of.get(m["category"])
        if layer is None:
            continue
        q = [round(v * dbu) for v in m["bbox"]]
        hit = {id(r): r for i in range(q[0] // 1000, q[2] // 1000 + 1) for j in range(q[1] // 1000, q[3] // 1000 + 1) for r in idx[(layer, i, j)]
               if r[5][0] < q[2] and r[5][2] > q[0] and r[5][1] < q[3] and r[5][3] > q[1]}.values()
        good = bool(hit) and all(r[1] == "COVERED" for r in hit)
        o = out.setdefault(m["category"], dict(grid=0, blocks=0))
        o["grid" if good else "blocks"] += int(m.get("count") or 1)
    return out


def dump(out):                                                # inside openroad -python
    """header line {block, dbu, arrays}, then one row per cut; SVC_BANDS vertical bands are held one at a time (the same rows, less memory)"""
    import odb
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from merged_landing_check import wire_patches
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["SVC_ODB"])
    b, tech = db.getChip().getBlock(), db.getTech()
    boxes = lambda v: [[q.getTechLayer().getName(), q.xMin(), q.yMin(), q.xMax(), q.yMax()] for q in v.getBoxes()]
    tv = {v.getName(): boxes(v) for v in tech.getVias()}
    arr = {v.getName(): generated_array(dict(name=v.getName(), block=True, boxes=boxes(v)), tv) for v in b.getVias()}
    need = {m for p in METALS.values() for m in p}
    step = 2000
    out.write(json.dumps(dict(block=b.getName(), dbu=b.getDbUnitsPerMicron(), arrays={k: v for k, v in arr.items() if v})) + "\n")
    die = b.getDieArea()
    for lo, hi in band_edges(die.xMin(), die.xMax(), int(os.environ.get("SVC_BANDS") or 1)):
        dump_band(odb, b, arr, need, step, boxes, wire_patches, lo, hi, out)


def dump_band(odb, b, arr, need, step, boxes, wire_patches, lo, hi, out):
    """the cuts whose left edge is in [lo, hi); only the metal that reaches [lo, hi + BAND_PAD] is held"""
    grid = set()
    if os.environ.get("SVC_GRID"):
        with open(os.environ["SVC_GRID"]) as fh:
            grid = grid_vias(fh, lo - BAND_PAD, hi + BAND_PAD)
    memo, G, cuts, n_id = {}, collections.defaultdict(list), [], [0]

    def keep_cut(layer, q, own):
        if q[2] - q[0] > BAND_PAD:
            raise ValueError("a cut wider than the band padding: %s %s" % (layer, q))
        cuts.append((layer, q, own))

    def put(layer, box, net, sig, kind, ident):
        if box[2] < lo or box[0] > hi + BAND_PAD:
            return
        s = dict(box=box, net=net, sig=sig, kind=kind, id=ident)
        for i in range(box[0] // step, box[2] // step + 1):
            for j in range(box[1] // step, box[3] // step + 1):
                G[(layer, i, j)].append(s)

    def via(v, x, y, net, sig, special, shape, block):
        n_id[0] += 1
        k = (v.getName(), block)
        if k not in memo:
            memo[k] = boxes(v)
        own = dict(net=net, sig=sig, special=special, shape=shape, array=block and arr.get(v.getName(), False), id=n_id[0], via=v.getName(), at=(x, y))
        for l, a, c, d, e in memo[k]:
            q = [x + a, y + c, x + d, y + e]
            if l in RULE:
                if lo <= q[0] < hi:
                    keep_cut(l, q, own)
            elif l in need:
                put(l, q, net, sig, "via", n_id[0])

    for n in b.getNets():
        nm, sg = n.getName(), n.getSigType()
        for w in n.getSWires():
            for z in w.getWires():
                sh = z.getWireShapeType()
                if z.isVia():
                    bv = z.getBlockVia()
                    p = z.getViaXY()
                    via(bv or z.getTechVia(), p[0], p[1], nm, sg, True, sh, bool(bv))
                else:
                    l = z.getTechLayer().getName()
                    n_id[0] += 1
                    q = [z.xMin(), z.yMin(), z.xMax(), z.yMax()]
                    if l in RULE:                             # a cut drawn as a bare shape: never the generated grid
                        if lo <= q[0] < hi:
                            keep_cut(l, q, dict(net=nm, sig=sg, special=True, shape=sh, array=False, id=n_id[0], via="drawn cut", at=(0, 0)))
                    elif l in need:
                        put(l, q, nm, sg, "strap" if sh == "STRIPE" else "special wire", n_id[0])
        w = n.getWire()
        if not w:
            continue
        it, pa, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
        it.begin(w)
        while it.getNextPath(pa):
            while it.getNextShape(ps):
                h = ps.shape
                if h.isVia():
                    p, t = ps.point, h.getTechVia()
                    via(t or h.getVia(), p.x(), p.y(), nm, sg, False, "ROUTE", not t)
                elif h.getTechLayer().getName() in need:
                    n_id[0] += 1
                    put(h.getTechLayer().getName(), [h.xMin(), h.yMin(), h.xMax(), h.yMax()], nm, sg, "wire", n_id[0])
        for l, x0, y0, x1, y1 in wire_patches(odb, w):        # the path iterator never returns the wire's RECT patches
            if l.getName() in need:
                n_id[0] += 1
                put(l.getName(), [x0, y0, x1, y1], nm, sg, "wire", n_id[0])
    for i in b.getInsts():
        if not i.getMaster().isBlock():
            continue
        for it in i.getITerms():
            net = it.getNet()
            for l, r in it.getGeometries():                   # placed coordinates
                if l.getName() in need:
                    put(l.getName(), [r.xMin(), r.yMin(), r.xMax(), r.yMax()], net.getName() if net else "(open pin)", it.getSigType(), "macro pin", 0)
    for t in b.getBTerms():
        for p in t.getBPins():
            for x in p.getBoxes():
                l = x.getTechLayer()
                if l and l.getName() in need:
                    put(l.getName(), [x.xMin(), x.yMin(), x.xMax(), x.yMax()], t.getNet().getName(), t.getSigType(), "block pin", 0)
    for layer, q, own in cuts:
        dn, up = METALS[layer]
        near = lambda l: list({id(s): s for i in range(q[0] // step, q[2] // step + 1) for j in range(q[1] // step, q[3] // step + 1) for s in G[(l, i, j)]
                               if s["box"][0] < q[2] and s["box"][2] > q[0] and s["box"][1] < q[3] and s["box"][3] > q[1]}.values())
        own["regenerated"] = (own["net"], own["via"], own["at"][0], own["at"][1]) in grid
        cls, why = judge(q, layer, own, near(up), near(dn))
        out.write(json.dumps((layer, cls, why, own["via"], own["sig"], q, own["net"])) + "\n")


def read_lyrdb(path):
    """top-level markers of a KLayout report; markers inside a via cell are left out on purpose (the geometry above judges every use of the definition)"""
    from xml.etree import ElementTree
    root = ElementTree.parse(path).getroot()
    top = (root.findtext("top-cell") or "").strip()
    got = []
    for it in root.iter("item"):
        if (it.findtext("cell") or "").strip() != top:
            continue
        for v in it.iter("value"):
            p = [tuple(map(float, c.split(","))) for c in re.findall(r"-?[\d.]+(?:e-?\d+)?,-?[\d.]+(?:e-?\d+)?", v.text or "")]
            if p:
                got.append(dict(category=it.findtext("category").strip().strip("'"), bbox=[min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p)]))
    return got


def kit_inputs(recipe, kit):
    """the kit files the recipe reads as /work/... (followed through .tcl files) -> {path in the kit: sha256, or "absent"}.  A kit's pdn.tcl may only
    `source /work/pdn_native.tcl`, so the recipe's own hash does not name what made the grid.  A file that leads out of the kit (a link) is not the
    block's own and is refused.  Only literal /work/ paths outside comment lines are seen."""
    kit, seen, todo = Path(kit).resolve(), {}, [Path(recipe)]
    while todo:
        for line in todo.pop().read_text(errors="replace").splitlines():
            if line.lstrip().startswith("#"):
                continue
            for rel in re.findall(r"(?<![\w./])/work/([\w.+/-]*\w)", line):
                if rel in seen:
                    continue
                f = kit / rel
                if not f.resolve().is_relative_to(kit):
                    raise RuntimeError("the recipe reads /work/%s, which leads out of the kit %s" % (rel, kit))
                if f.is_dir():
                    continue
                seen[rel] = hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else "absent"
                if f.is_file() and f.suffix == ".tcl":
                    todo.append(f)
    return dict(sorted(seen.items()))


def classify(odb, out, markers=None, mem_gb=20, recipe=None, kit_recipe=None, source=None, removals=None, bands=1):
    """-> the class report of one database (also written to `out`); raises when the database cannot be read"""
    odb, out = Path(odb).resolve(), Path(out).resolve()
    if bands < 1:
        raise ValueError("--bands must be 1 or more")
    raw = out.with_suffix(".rows.json")
    raw.unlink(missing_ok=True)
    base = ["docker", "run", "--rm", "--network", "none", "--memory", "%dg" % mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()), "-e", "HOME=/tmp",
            "-v", "%s:/db:ro" % odb.parent, "-v", "%s:/o" % out.parent, "-v", "%s:/tool:ro" % Path(__file__).resolve().parent, "-e", "SVC_ODB=/db/%s" % odb.name]
    regen, env = None, []
    removed = read_removals(Path(removals).read_text()) if removals else None
    if removed and not recipe:
        raise RuntimeError("declared removals need the grid recipe")
    if recipe:
        recipe = Path(recipe).resolve()
        if kit_recipe:
            if hashlib.sha256(Path(kit_recipe).read_bytes()).digest() != hashlib.sha256(recipe.read_bytes()).digest():
                raise RuntimeError("the recipe is not the kit's %s" % kit_recipe)
        elif not re.fullmatch(r"[0-9a-f]{7,40}:\S+", source or ""):
            raise RuntimeError("the recipe's origin is missing: --kit-recipe FILE, or --recipe-source COMMIT:PATH when no kit exists")
        work, inputs = [], None
        if kit_recipe:                                        # the kit's recipe reads its own files as /work/..., as in the build
            kit = Path(kit_recipe).resolve().parent
            work, inputs = ["-v", "%s:/work:ro" % kit], kit_inputs(recipe, kit)
        tcl, vias = out.with_suffix(".regen.tcl"), out.with_suffix(".regen.vias")
        tcl.write_text(REGEN)
        vias.unlink(missing_ok=True)
        r = subprocess.run(base + work + ["-v", "%s:/recipe:ro" % recipe.parent, "-e", "SVC_RECIPE=/recipe/%s" % recipe.name, "-e", "SVC_GRID=/o/%s" % vias.name,
                                   IMAGE, OPENROAD, "-no_init", "-exit", "/o/%s" % tcl.name], capture_output=True, text=True)
        n = dict(re.findall(r"^SVC_(BEFORE|EMPTY|AFTER) (\d+)$", r.stdout, re.M))
        if r.returncode or not vias.is_file() or n.get("EMPTY") != "0" or len(n) != 3:
            raise RuntimeError("the supply grid was not made again (%s): rc %d: %s" % (n, r.returncode, (r.stdout + r.stderr)[-1200:]))
        regen = dict(recipe_sha256=hashlib.sha256(recipe.read_bytes()).hexdigest(), vias_before=int(n["BEFORE"]), vias_removed_left=0, vias_after=int(n["AFTER"]),
                     recipe_source=source, kit_inputs=inputs, **same_grid(*(Path(str(vias) + k).read_text() for k in (".old", "", ".olddefs", ".newdefs")), removed=removed))
        if removed is not None:
            regen["removals_sha256"] = hashlib.sha256(Path(removals).read_bytes()).hexdigest()
            regen["removed_share_of_grid"] = round(sum(removed.values()) / max(regen["vias_after"], 1), 6)
            regen["pg_connectivity"] = pg_connectivity(odb, out) if regen["exact"] else "NOT RUN"
            regen["exact"] = regen["exact"] and regen["pg_connectivity"] == "PASS"
        regen["recipe_check"] = "recipe is the kit's file" if kit_recipe else "recipe not compared with a kit"
        ok = ", grid reproduced exactly" if removed is None else ", grid reproduced but for the %d declared removals, supply connectivity PASS" % sum(removed.values())
        regen["recipe_check"] += ok if regen["exact"] else ", grid NOT reproduced"
        env = ["-e", "SVC_GRID=/o/%s" % vias.name]
    cmd = base + env + ["-e", "SVC_BANDS=%d" % bands, "-e", "SVC_ROWS=/o/%s" % raw.name, IMAGE, OPENROAD, "-python", "-no_init", "-exit", "/tool/supply_via_class.py"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode or not raw.is_file():
        raise RuntimeError("supply via dump failed: rc %d: %s" % (r.returncode, (r.stdout + r.stderr)[-1200:]))
    with open(raw) as fh:
        d = json.loads(fh.readline())
    exact = (regen or {}).get("exact")

    def read_rows():
        with open(raw) as fh:
            fh.readline()
            for line in fh:
                r = json.loads(line)
                if not exact and r[1] == "COVERED":            # a recipe that makes another grid proves nothing about this one
                    r[1], r[2] = "BLOCKS", "the recipe does not reproduce the grid, " + r[2]
                yield r

    rows = list(read_rows()) if markers is not None else read_rows()
    totals = summarize(rows)
    h = hashlib.sha256()
    with open(odb, "rb") as fh:
        for part in iter(lambda: fh.read(1 << 22), b""):
            h.update(part)
    rep = dict(schema=SCHEMA, block=d["block"], db_sha256=h.hexdigest(), tool_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               generated_arrays=sorted(d["arrays"]), regenerated=regen, **totals)
    if markers is not None:
        rep["markers"] = split_markers(markers, rows, d["dbu"])
        if rep["verdict"] == "COVERED" and any(m["blocks"] for m in rep["markers"].values()):
            rep["verdict"] = "BLOCKS"                        # a marker this database's own cuts do not explain
    out.write_text(json.dumps(rep, indent=1))
    raw.unlink()
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--odb", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--grid-recipe", help="pdn.tcl that makes this block's supply grid; without it no via is covered")
    ap.add_argument("--kit-recipe", help="pdn.tcl of the kit that built the block; must be the same file content as --grid-recipe")
    ap.add_argument("--recipe-source", help="COMMIT:PATH of the generator the recipe comes from, when the kit no longer exists")
    ap.add_argument("--declared-removals", help="file of the grid vias taken out after the grid was made: 'net viadefinition x y' per line")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--markers", help="new_markers.jsonl of a merged DRC run of this database")
    g.add_argument("--lyrdb", help="deck report of this database")
    ap.add_argument("--mem-gb", type=int, default=20)
    ap.add_argument("--bands", type=int, default=1, help="judge the die in this many vertical bands, one at a time: the same counts, less memory, more time")
    a = ap.parse_args(argv)
    try:
        marks = [json.loads(x) for x in open(a.markers) if x.strip()] if a.markers else read_lyrdb(a.lyrdb) if a.lyrdb else None
        rep = classify(a.odb, a.out, marks, a.mem_gb, a.grid_recipe, a.kit_recipe, a.recipe_source, a.declared_removals, a.bands)
    except Exception as e:  # noqa: BLE001 - no verdict is never a pass
        print("SUPPLY_VIA NO-VERDICT %s: %s" % (type(e).__name__, str(e)[:1300]))
        return 2
    g = rep["regenerated"] or {}
    note = " DECLARED-REMOVALS %d of %d grid vias (%.3f%%)" % (g["declared_removals"], g["vias_after"], 100 * g["removed_share_of_grid"]) if "removed_share_of_grid" in g else ""
    print("SUPPLY_VIA %s %s %s cuts %d %s%s" % (rep["verdict"], rep["block"], rep["db_sha256"][:12], rep["cuts"],
          json.dumps({k: {c: v[c] for c in ("LEGAL", "COVERED", "BLOCKS")} for k, v in sorted(rep["rules"].items())}), note))
    return {"COVERED": 0, "BLOCKS": 1}.get(rep["verdict"], 2)


if __name__ == "__main__":
    if os.environ.get("SVC_ROWS"):
        with open(os.environ["SVC_ROWS"], "w") as fh:
            dump(fh)
        sys.exit(0)
    sys.exit(main())

#!/usr/bin/env python3
"""Which via-width markers of a routed database are the standard supply grid, and which are defects.

OWNER 2026-12-25 (about 19:00 PST, relayed by COORD): VDD/VSS vias of the GENERATED standard supply grid count as deck-only for V4.M5.AUX.2 and
V2.M3.AUX.2 ("V(x) must be exactly as wide as the wire above it", ASAP7 manual 3.13 / 3.15).  A signal via on a pin that is too wide keeps blocking.

  supply_via_class.py --odb 6_final.odb --out class.json [--markers new_markers.jsonl | --lyrdb core.lyrdb]

Every V2 / V4 / V5 cut of the database is compared with the merged metal above it, so the answer does not depend on how the deck counts (it reports a
marker inside a via definition once, however often the definition is used).  A narrower cut is COVERED only when ALL of this holds:
  1. layer V4 or V2 (V5 never: see below);
  2. the cut belongs to a via of a special net of type POWER or GROUND, drawn as grid (shape type STRIPE);
  3. the via definition is a generated array: block via VIA<a><b>_<rows>_<cols>_<pitch>_<pitch> whose cuts are exactly that array of the technology
     via's own cut (a hand-drawn definition, a plain technology via and any other shape are not);
  4. all metal at the cut, above and below, is of the same net (one other net, or a macro / block pin of another net, blocks);
  5. the connection is closed: the cut lies inside both metals, a strap of the net runs over a V4, the next via of the
     stack stands on a V2, and another via or wire of the net meets it below.
Everything else that is narrower BLOCKS, with the first reason that failed.
V5.M6.AUX.2: the deck tests vertical edges on a horizontal layer and so reports a V5 that fills its M6 wire exactly.  Here V5 is judged by geometry:
as wide as the M6 = legal; narrower = BLOCKS, supply or not (the owner's answer does not name that form).
Reads only.  exit 0 = nothing blocks, 1 = something blocks, 2 = no verdict (never a pass)."""
import argparse, collections, hashlib, json, os, re, subprocess, sys
from pathlib import Path

SCHEMA = "opentallas.supply_via_class.v1"
IMAGE = "openroad/orfs:asap7lock-ot6"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
RULE = {"V2": "V2.M3.AUX.2", "V4": "V4.M5.AUX.2", "V5": "V5.M6.AUX.2"}
COVERABLE = frozenset({"V2", "V4"})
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
    """extent, across the wire, of the merged metal that holds the cut; metal = boxes that cover the cut along the wire"""
    lo, hi = (0, 2) if vertical else (1, 3)
    a, b = (1, 3) if vertical else (0, 2)
    seg = sorted((m[lo], m[hi]) for m in metal if m[a] <= cut[a] and m[b] >= cut[b])
    x0, x1 = cut[lo], cut[hi]
    grew = True
    while grew:
        grew = False
        for s, e in seg:
            if s <= x1 and e >= x0 and (s < x0 or e > x1):
                x0, x1, grew = min(x0, s), max(x1, e), True
    return x0, x1


def inside(cut, m):
    return m[0] <= cut[0] and m[1] <= cut[1] and m[2] >= cut[2] and m[3] >= cut[3]


def judge(cut, layer, own, up, down):
    """cut = [x0,y0,x1,y1]; own = dict(net, sig, special, shape, array, id); up / down = [dict(box, net, sig, kind, id)] touching the cut.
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
    if not any(inside(cut, s["box"]) for s in down):
        return "BLOCKS", "the cut is not inside the metal below it"
    if layer == "V4" and not any(s["kind"] == "strap" and inside(cut, s["box"]) for s in up):
        return "BLOCKS", "no strap of the net over the cut"
    if not any(s["id"] != own["id"] for s in up):             # V2: the M3 pad carries no strap, the next via of the stack must stand on it
        return "BLOCKS", "nothing of the net above the via: the connection is open"
    if not any(s["id"] != own["id"] for s in down):
        return "BLOCKS", "nothing of the net below the via: the connection is open"
    return "COVERED", "generated supply grid, " + text


def summarize(rows, top=20):
    """rows = [(layer, class, reason, via name, sig, cut box, net)] -> the per-rule numbers and the first places"""
    rule = {}
    where = collections.defaultdict(list)
    for layer, cls, why, via, sig, box, net in rows:
        r = rule.setdefault(RULE[layer], dict(LEGAL=0, COVERED=0, BLOCKS=0, blocks_by_reason={}))
        r[cls] += 1
        if cls == "BLOCKS":
            k = "%s [%s %s]" % (why, sig, via)
            r["blocks_by_reason"][k] = r["blocks_by_reason"].get(k, 0) + 1
            if len(where[k]) < top:
                where[k].append(dict(box=list(box), net=net))
    n = sum(r["BLOCKS"] for r in rule.values())
    return dict(cuts=len(rows), rules=rule, blocking=n, places=dict(where), verdict="NO-VERDICT" if not rows else "BLOCKS" if n else "COVERED")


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


def dump():                                                   # inside openroad -python
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["SVC_ODB"])
    b, tech = db.getChip().getBlock(), db.getTech()
    boxes = lambda v: [[q.getTechLayer().getName(), q.xMin(), q.yMin(), q.xMax(), q.yMax()] for q in v.getBoxes()]
    tv = {v.getName(): boxes(v) for v in tech.getVias()}
    arr = {v.getName(): generated_array(dict(name=v.getName(), block=True, boxes=boxes(v)), tv) for v in b.getVias()}
    memo, G, cuts = {}, collections.defaultdict(list), []
    need = {m for p in METALS.values() for m in p}
    step, n_id = 2000, [0]

    def put(layer, box, net, sig, kind, ident):
        s = dict(box=box, net=net, sig=sig, kind=kind, id=ident)
        for i in range(box[0] // step, box[2] // step + 1):
            for j in range(box[1] // step, box[3] // step + 1):
                G[(layer, i, j)].append(s)

    def via(v, x, y, net, sig, special, shape, block):
        n_id[0] += 1
        k = (v.getName(), block)
        if k not in memo:
            memo[k] = boxes(v)
        own = dict(net=net, sig=sig, special=special, shape=shape, array=block and arr.get(v.getName(), False), id=n_id[0], via=v.getName())
        for l, a, c, d, e in memo[k]:
            q = [x + a, y + c, x + d, y + e]
            if l in RULE:
                cuts.append((l, q, own))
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
                        cuts.append((l, q, dict(net=nm, sig=sg, special=True, shape=sh, array=False, id=n_id[0], via="drawn cut")))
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
    rows = []
    for layer, q, own in cuts:
        dn, up = METALS[layer]
        near = lambda l: list({id(s): s for i in range(q[0] // step, q[2] // step + 1) for j in range(q[1] // step, q[3] // step + 1) for s in G[(l, i, j)]
                               if s["box"][0] < q[2] and s["box"][2] > q[0] and s["box"][1] < q[3] and s["box"][3] > q[1]}.values())
        cls, why = judge(q, layer, own, near(up), near(dn))
        rows.append((layer, cls, why, own["via"], own["sig"], q, own["net"]))
    return dict(block=b.getName(), dbu=b.getDbUnitsPerMicron(), rows=rows, arrays={k: v for k, v in arr.items() if v})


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


def classify(odb, out, markers=None, mem_gb=20):
    """-> the class report of one database (also written to `out`); raises when the database cannot be read"""
    odb, out = Path(odb).resolve(), Path(out).resolve()
    raw = out.with_suffix(".rows.json")
    raw.unlink(missing_ok=True)
    cmd = ["docker", "run", "--rm", "--network", "none", "--memory", "%dg" % mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()), "-e", "HOME=/tmp",
           "-v", "%s:/db:ro" % odb.parent, "-v", "%s:/o" % out.parent, "-v", "%s:/tool:ro" % Path(__file__).resolve().parent,
           "-e", "SVC_ODB=/db/%s" % odb.name, "-e", "SVC_ROWS=/o/%s" % raw.name, IMAGE, OPENROAD, "-python", "-no_init", "-exit", "/tool/supply_via_class.py"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode or not raw.is_file():
        raise RuntimeError("supply via dump failed: rc %d: %s" % (r.returncode, (r.stdout + r.stderr)[-1200:]))
    d = json.loads(raw.read_text())
    raw.unlink()
    h = hashlib.sha256()
    with open(odb, "rb") as fh:
        for part in iter(lambda: fh.read(1 << 22), b""):
            h.update(part)
    rep = dict(schema=SCHEMA, block=d["block"], db_sha256=h.hexdigest(), tool_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               generated_arrays=sorted(d["arrays"]), **summarize(d["rows"]))
    if markers is not None:
        rep["markers"] = split_markers(markers, d["rows"], d["dbu"])
    out.write_text(json.dumps(rep, indent=1))
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--odb", required=True)
    ap.add_argument("--out", required=True)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--markers", help="new_markers.jsonl of a merged DRC run of this database")
    g.add_argument("--lyrdb", help="deck report of this database")
    ap.add_argument("--mem-gb", type=int, default=20)
    a = ap.parse_args(argv)
    try:
        marks = [json.loads(x) for x in open(a.markers) if x.strip()] if a.markers else read_lyrdb(a.lyrdb) if a.lyrdb else None
        rep = classify(a.odb, a.out, marks, a.mem_gb)
    except Exception as e:  # noqa: BLE001 - no verdict is never a pass
        print("SUPPLY_VIA NO-VERDICT %s: %s" % (type(e).__name__, str(e)[:1300]))
        return 2
    print("SUPPLY_VIA %s %s %s cuts %d %s" % (rep["verdict"], rep["block"], rep["db_sha256"][:12], rep["cuts"],
          json.dumps({k: {c: v[c] for c in ("LEGAL", "COVERED", "BLOCKS")} for k, v in sorted(rep["rules"].items())})))
    return {"COVERED": 0, "BLOCKS": 1}.get(rep["verdict"], 2)


if __name__ == "__main__":
    if os.environ.get("SVC_ROWS"):
        d = dump()
        Path(os.environ["SVC_ROWS"]).write_text(json.dumps(d))
        sys.exit(0)
    sys.exit(main())

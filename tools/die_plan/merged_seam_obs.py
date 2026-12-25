#!/usr/bin/env python3
"""merged_seam_obs: parent routing blockages + rip list for the merged-layout DRC markers a tip trim cannot repair (S81-MDRC-R3 12-03,
generalised from S81-G2G-R3 seam_obs.py).  merged_seam_trim.py pulls 1..MAX_NM RECT patch tips back; longer patch tips (11 nm M4/M5.S.5),
vias at the macro edge (V4.S.*, V4.M5.AUX.2) and width runs (M4.W.*) need the owning parent net re-routed around the spot.
  openroad -python merged_seam_obs.py   env: ODB routed parent, MARKERS new_markers.jsonl, OUT dir, [WITNESS net_witness.json]
                                         [TRIM_MARKERS new_markers.jsonl of the same routed DB: the 1..MAX_NM patch tips]
TRIM_MARKERS: the tip trim of merged_seam_trim.py applied to the routed database itself (::seam_trim in obs.tcl, applied by
eco2_session.tcl by re-encoding the net's wire), because a database rebuilt from a trimmed DEF loses the pin-access records
and detailed_route crashes on it (drt::io::Parser::setAccessPoints).
Writes OUT/obs.tcl (defines ::seam_obs and ::seam_nets for eco2_session.tcl OT_ECO2_SEAM_TCL) and OUT/obs.json.
Only HARDCORE markers; same-pin witnessed SHORT markers are skipped; every marker without an owning parent shape is reported
(a marker pair has a parent edge and a child edge, so one side of a pair normally has none).  Nothing is excluded from the DRC judge:
the caller re-runs the full merged DRC on the result."""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(globals().get("__file__", "/tool/merged_seam_obs.py"))))

TOL = 1.0          # nm
BIN = 2000


def select(markers, witnessed=()):
    """HARDCORE markers that gate: all categories, minus the same-pin witnessed SHORT rows (category, bbox_dbu, window)"""
    w = set(witnessed)
    out = []
    for m in markers:
        if m.get("zone") != "HARDCORE":
            continue
        if (m["category"], tuple(m["bbox_dbu"]), m.get("window")) in w:
            continue
        c = m["category"]
        layer = "V4" if c.startswith("V4.") else c.split(".")[1] if c.startswith("SHORT.") else c.split(".")[0]
        out.append(dict(category=c, layer=layer, nm=tuple(v / 4.0 for v in m["bbox_dbu"]), master=m.get("master")))
    return out


def match(m, rect):
    """parent shape rect (x0, y0, x1, y1 nm, on m['layer']) -> blockage rect for marker m, or None.
    S.5: the marker is the zero-height (M4) / zero-width (M5) projection line on a shape edge; block the parent piece under it.
    Everything else (vias, width, shorts): any parent shape touching the marker box is blocked whole (via) / over the box (wire)."""
    a, b, c, d = m["nm"]
    x0, y0, x1, y1 = rect
    layer = m["layer"]
    if m["category"].endswith("S.5") and layer in ("M4", "M5"):
        if layer == "M4":
            if d - b < 2 and (abs(y0 - b) < TOL or abs(y1 - b) < TOL):
                lo, hi = max(int(a), x0), min(int(c + 0.999), x1)
                if hi > lo:
                    return (lo, y0, hi, y1)
        elif c - a < 2 and (abs(x0 - a) < TOL or abs(x1 - a) < TOL):
            lo, hi = max(int(b), y0), min(int(d + 0.999), y1)
            if hi > lo:
                return (x0, lo, x1, hi)
        return None
    if not (min(c + TOL, x1) >= max(a - TOL, x0) and min(d + TOL, y1) >= max(b - TOL, y0)):
        return None
    if layer.startswith("V"):
        return rect
    lo, hi = max(int(a - TOL), x0), min(int(c + TOL + 0.999), x1)
    lo2, hi2 = max(int(b - TOL), y0), min(int(d + TOL + 0.999), y1)
    if hi > lo and hi2 > lo2:
        return (lo, lo2, hi, hi2)
    return None


class Index:
    def __init__(self, markers):
        self.m = markers
        self.q = collections.defaultdict(list)
        for i, m in enumerate(markers):
            a, b, c, d = m["nm"]
            for g in range(int(a - 50) // BIN, int(c + 50) // BIN + 1):
                for h in range(int(b - 50) // BIN, int(d + 50) // BIN + 1):
                    self.q[m["layer"], g, h].append(i)
        self.hits = [[] for _ in markers]

    def add(self, net, layer, rect, kind, *, matched=None):
        seen = set()
        for g in range(rect[0] // BIN, rect[2] // BIN + 1):
            for h in range(rect[1] // BIN, rect[3] // BIN + 1):
                for i in self.q.get((layer, g, h), ()):
                    if i in seen:
                        continue
                    seen.add(i)
                    r = match(self.m[i], rect)
                    if r:
                        self.hits[i].append((net, r, kind))
                        if matched is not None:
                            matched.append(i)


def emit(idx, trims=()):
    """-> (tcl text, report dict)"""
    obs, nets, rows = set(), set(), []
    for m, hits in zip(idx.m, idx.hits):
        for net, rc, _k in hits:
            obs.add((m["layer"], rc))
            nets.add(net)
        rows.append(dict(category=m["category"], nm=m["nm"], master=m["master"], parent=[[n, list(r), k] for n, r, k in hits]))
    tcl = ["set ::seam_obs {}"]
    for layer, (a, b, c, d) in sorted(obs):
        tcl.append("lappend ::seam_obs [odb::dbObstruction_create [ord::get_db_block] [[ord::get_db_tech] findLayer %s] %d %d %d %d]" % (layer, a, b, c, d))
    tcl.append("set ::seam_nets {%s}" % " ".join("{%s}" % n for n in sorted(nets)))
    tcl.append("set ::seam_trim {}")
    for net, k, old, new in trims:
        tcl.append("lappend ::seam_trim [list {%s} %d {%s} {%s}]" % (net, k, " ".join(map(str, old)), " ".join(map(str, new))))
    miss = [r for r in rows if not r["parent"]]
    rep = dict(schema="opentallas.merged_seam_obs.v1", markers=len(rows), obstructions=len(obs), nets=len(nets), trims=len(trims),
               without_parent=dict(collections.Counter(r["category"] for r in miss)), rows=rows)
    return "\n".join(tcl) + "\n", rep


def trim_edit(layer, pt, data, marks):
    """RECT patch at point pt with stored offsets data (a, b, c, d: any corner order) -> new offsets in the same order, or None"""
    import merged_seam_trim as T
    x, y = pt
    a, b, c, d = data
    r = [x + min(a, c), y + min(b, d), x + max(a, c), y + max(b, d)]
    t = T.trim_for(layer, r, marks)
    if not t:
        return None
    i, v = t
    if not 0 < abs(v - r[i]) <= T.MAX_NM:
        return None
    new = list(r)
    new[i] = v
    if new[2] <= new[0] or new[3] <= new[1]:
        return None
    out = list(data)
    k = {0: (0 if a <= c else 2), 2: (2 if a <= c else 0), 1: (1 if b <= d else 3), 3: (3 if b <= d else 1)}[i]
    out[k] += v - r[i]
    return out


def walk(odb_path, idx, tmarks=None, trims=None, *, on_patch=None, clock_nets=None):
    import odb
    db = odb.dbDatabase.create()
    r = odb.read_db(db, odb_path)
    blk = (r if r is not None and hasattr(r, "getChip") else db).getChip().getBlock()
    if blk.getDbUnitsPerMicron() != 1000:
        raise SystemExit("merged_seam_obs: expect 1000 DBU per um")
    D = odb.dbWireDecoder
    pitr, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    decoder, vc = D(), {}

    def vrects(v, tag):
        k = (tag, v.getId())
        if k not in vc:
            vc[k] = [(s.getTechLayer().getName(), s.xMin(), s.yMin(), s.xMax(), s.yMax()) for s in v.getBoxes() if s.getTechLayer() is not None]
        return vc[k]

    for n in blk.getNets():
        w = n.getWire()
        if w is None:
            continue
        net = n.getName()
        if clock_nets is not None and n.getSigType() == "CLOCK":
            clock_nets.add(net)
        pitr.begin(w)
        while pitr.getNextPath(path):
            while pitr.getNextShape(ps):
                s = ps.shape
                if s.isVia():
                    v, tag = s.getTechVia(), "tech"
                    if v is None:
                        v, tag = s.getVia(), "block"
                    x, y = s.getViaXY()
                    for layer, a, b, c, d in vrects(v, tag):
                        idx.add(net, layer, (x + a, y + b, x + c, y + d), "via")
                else:
                    idx.add(net, s.getTechLayer().getName(), (s.xMin(), s.yMin(), s.xMax(), s.yMax()), "segment")
        decoder.begin(w)
        pt, nrect = None, -1
        while True:
            op = decoder.next()
            if op == D.END_DECODE:
                break
            if op == D.POINT:
                pt = decoder.getPoint()
            elif op == D.POINT_EXT:
                pt = decoder.getPoint_ext()[:2]
            elif op == D.RECT and pt is not None:
                j = decoder.getJunctionId()
                a, b, c, d = (w.getData(j + i) for i in range(4))
                x, y = pt
                layer = decoder.getLayer().getName()
                nrect += 1
                rect = (x + min(a, c), y + min(b, d), x + max(a, c), y + max(b, d))
                matched = [] if on_patch is not None else None
                idx.add(net, layer, rect, "rect_patch", matched=matched)
                if matched and layer in ("M4", "M5"):
                    on_patch(net, nrect, layer, (x, y), (a, b, c, d), n.getSigType(), matched)
                if tmarks and layer in ("M4", "M5"):
                    new = trim_edit(layer, (x, y), (a, b, c, d), tmarks)
                    if new:
                        trims.append((net, nrect, (a, b, c, d), tuple(new)))
            elif op == D.RECT:
                nrect += 1


def main():
    e = os.environ
    wit = []
    if e.get("WITNESS"):
        wit = [(r["category"], tuple(r["bbox_dbu"]), r.get("window")) for r in json.load(open(e["WITNESS"])).get("witnessed", [])]
    marks = select([json.loads(x) for x in open(e["MARKERS"]) if x.strip()], wit)
    idx = Index(marks)
    tmarks, trims = None, []
    if e.get("TRIM_MARKERS"):
        import merged_seam_trim as T
        tmarks = T.load(e["TRIM_MARKERS"])
    walk(e["ODB"], idx, tmarks, trims)
    tcl, rep = emit(idx, trims)
    rep["trim_markers"] = len(tmarks or ())
    with open(os.path.join(e["OUT"], "obs.tcl"), "w") as f:
        f.write(tcl)
    with open(os.path.join(e["OUT"], "obs.json"), "w") as f:
        json.dump(rep, f, indent=1)
    print("SEAM_OBS markers %d obstructions %d nets %d trims %d without_parent %s" % (rep["markers"], rep["obstructions"], rep["nets"], rep["trims"], rep["without_parent"]))
    sys.stdout.flush()


if __name__ in ("__main__", "builtins"):
    if "ODB" in os.environ:
        main()

#!/usr/bin/env python3
"""clock_leaf_report: per-net before/after table for a clock-leaf (or any net) re-route, and a marker file from die-spot shapes.

HEAD-FIX 12-12 (COORD: one script for he_epc, hd_host_n, hd_st_k5 and QC-SWEEP-FIX t20_19; same output columns for every lane).

  1) marks   python3 clock_leaf_report.py marks --hits SPOTOBJ.hits --out marks.rpt [--only-clock]
        SPOTOBJ.hits = lines "OBJ spot <i> sig <Mn> <net> shape_um x0 y0 x1 y1" (HEAD-FIX spotobj output).  Writes one check_drc-style marker
        per shape ("violation type: Metal Spacing / srcs: net:<net> / bbox = (x0, y0) - (x1, y1) on Layer Mn") for eco_reroute.py --drc-rpt
        with --rungs clock.  --only-clock keeps nets whose name contains "clk"/"clock".
  2) report  OT_CLR_ARGS="--before B.odb --after A.odb (--nets FILE | --marks FILE) [--out OUT.tsv]" openroad -python -exit clock_leaf_report.py
        One row per net (names from --nets, one per line, or from the "net:" sources of a marker file).  Columns (CLR_COLUMNS):
        net, before_len_um, after_len_um, delta_len_um, before_vias, after_vias, delta_vias, before_layers, after_layers,
        before_R, after_R, before_C, after_C, before_delay_est, after_delay_est, basis
        length = centreline length of every wire rectangle (long side minus short side), vias counted from the wire opcodes.
        R, C, delay: ESTIMATE from the tech layer values stored in the database (resistance per square x length / width, area
        capacitance x length x width, delay = 0.5 R C of the net total): a RELATIVE before/after comparison in the tech file units, never an
        STA delay (no SDC, no extracted RC, no via resistance).  "basis" says so in every row.
"""
import argparse
import re
import sys

CLR_COLUMNS = ("net", "before_len_um", "after_len_um", "delta_len_um", "before_vias", "after_vias", "delta_vias", "before_layers",
               "after_layers", "before_R", "after_R", "before_C", "after_C", "before_delay_est", "after_delay_est", "basis")
BASIS = "ESTIMATE: tech-layer RC as stored, no SDC, no extraction, relative only"
HIT = re.compile(r"^OBJ spot (\d+) sig (M\d+) (\S+) shape_um (\S+) (\S+) (\S+) (\S+)")


def marks_from_hits(lines, only_clock=True):
    """-> check_drc-style marker text (one marker per spotobj shape); shapes are de-duplicated"""
    seen, out = set(), []
    for line in lines:
        m = HIT.match(line.strip())
        if not m:
            continue
        spot, layer, net, x0, y0, x1, y1 = m.groups()
        if only_clock and not re.search(r"clk|clock", net):
            continue
        key = (layer, net, x0, y0, x1, y1)
        if key in seen:
            continue
        seen.add(key)
        out.append("violation type: Metal Spacing\n\tsrcs: net:%s\n\tbbox = (%s, %s) - (%s, %s) on Layer %s\n" % (net, x0, y0, x1, y1, layer))
    return "".join(out)


def nets_from_marks(text):
    """net names of the 'net:' sources of a marker file, in first-seen order"""
    seen, out = set(), []
    for m in re.finditer(r"net:(\S+)", text):
        if m.group(1) not in seen:
            seen.add(m.group(1))
            out.append(m.group(1))
    return out


def net_metrics(shapes, rc):
    """shapes: iterable of (layer, x0, y0, x1, y1, is_via) in um (is_via shapes carry no length);
    rc: {layer: (res_per_sq, cap_per_area, width_um)}.  -> dict length/vias/layers/R/C/delay"""
    length, vias, per = 0.0, 0, {}
    R = C = 0.0
    for layer, x0, y0, x1, y1, is_via in shapes:
        if is_via:
            vias += 1
            continue
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        ln = max(dx, dy) - min(dx, dy)
        w = min(dx, dy)
        per[layer] = per.get(layer, 0.0) + ln
        length += ln
        r, c, w0 = rc.get(layer, (0.0, 0.0, w))
        wid = w if w > 0 else w0
        if wid > 0:
            R += r * ln / wid
            C += c * ln * wid
    return {"length": length, "vias": vias, "layers": per, "R": R, "C": C, "delay": 0.5 * R * C}


def fmt_layers(per):
    return ";".join("%s:%.3f" % (k, per[k]) for k in sorted(per)) or "-"


def rows(names, before, after):
    """before/after: {net: metrics}; -> list of tuples in CLR_COLUMNS order"""
    z = {"length": 0.0, "vias": 0, "layers": {}, "R": 0.0, "C": 0.0, "delay": 0.0}
    out = []
    for n in names:
        b, a = before.get(n, z), after.get(n, z)
        out.append((n, "%.3f" % b["length"], "%.3f" % a["length"], "%.3f" % (a["length"] - b["length"]), b["vias"], a["vias"], a["vias"] - b["vias"],
                    fmt_layers(b["layers"]), fmt_layers(a["layers"]), "%.4g" % b["R"], "%.4g" % a["R"], "%.4g" % b["C"], "%.4g" % a["C"],
                    "%.4g" % b["delay"], "%.4g" % a["delay"], BASIS))
    return out


def render(rws):
    return "\n".join(["\t".join(CLR_COLUMNS)] + ["\t".join(str(x) for x in r) for r in rws]) + "\n"


def collect(db_path, names):
    """OpenROAD python only: {net: metrics} read from the database wires"""
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, db_path)
    blk = db.getChip().getBlock()
    u = float(blk.getDbUnitsPerMicron())
    rc = {}
    for lay in db.getTech().getLayers():
        if lay.getType() == "ROUTING":
            rc[lay.getName()] = (lay.getResistance(), lay.getCapacitance(), lay.getWidth() / u)
    res = {}
    for nm in names:
        net = blk.findNet(nm) or blk.findNet(nm.replace("\\[", "[").replace("\\]", "]"))
        shapes = []
        if net is not None and net.getWire():
            it = odb.dbWirePathItr()
            it.begin(net.getWire())
            path, ps = odb.dbWirePath(), odb.dbWirePathShape()
            while it.getNextPath(path):
                while it.getNextShape(ps):
                    s = ps.shape
                    if s.isVia():
                        shapes.append(("", 0, 0, 0, 0, True))
                        continue
                    r = s.getBox()
                    shapes.append((s.getTechLayer().getName() if s.getTechLayer() else "", r.xMin() / u, r.yMin() / u, r.xMax() / u, r.yMax() / u, False))
        res[nm] = net_metrics(shapes, rc)
    return res


def main(argv=None):
    import os
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["marks"]:
        ap = argparse.ArgumentParser(prog="clock_leaf_report marks")
        ap.add_argument("--hits", required=True)
        ap.add_argument("--out", required=True)
        ap.add_argument("--all-nets", action="store_true", help="keep non-clock nets too")
        a = ap.parse_args(argv[1:])
        text = marks_from_hits(open(a.hits).read().splitlines(), only_clock=not a.all_nets)
        open(a.out, "w").write(text)
        print("MARKS %d markers, nets: %s" % (text.count("violation type"), " ".join(nets_from_marks(text))))
        return 0
    if not argv and os.environ.get("OT_CLR_ARGS"):
        import shlex
        argv = shlex.split(os.environ["OT_CLR_ARGS"])
    ap = argparse.ArgumentParser(prog="clock_leaf_report")
    ap.add_argument("--before", required=True)
    ap.add_argument("--after", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--nets")
    g.add_argument("--marks")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    names = [x.strip() for x in open(a.nets) if x.strip()] if a.nets else nets_from_marks(open(a.marks).read())
    txt = render(rows(names, collect(a.before, names), collect(a.after, names)))
    if a.out:
        open(a.out, "w").write(txt)
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())

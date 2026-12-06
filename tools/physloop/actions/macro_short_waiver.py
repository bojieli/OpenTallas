#!/usr/bin/env python3
"""macro_short_waiver: gate rule for fresh drt::check_drc `Short` markers between a NET and a hard-core INSTANCE (COL-TILES 12-06, COORD).

The all-layer short scan (physloop short_scan.py) compares net against net; a fresh-DRC marker `srcs: net:X inst:I` is a net-vs-macro-blockage short it never sees.
Rule (waive only this, fail everything else):
  a Short marker whose two sources are exactly one NET X and one INSTANCE I is WAIVED when its bbox lies inside a pin shape of instance I, on the marker layer,
  and that pin is connected to net X (the net's own wire landing on its own pin over the bloated abstract OBS).  The record lists, per waiver, the instance,
  master, pin, net, layer and whether the master's GDS is declared empty (then the real layout under the pin is unchecked and the waiver is on the abstract only).
  Anything else (net/net, inst/inst, net with an instance whose pin on that layer is another net or does not contain the marker, unparsable) FAILS.
  python3 macro_short_waiver.py classify REPORT.rpt PINS.json [--empty MASTER,MASTER] [--out record.json]     (pure; PINS.json from `pins`)
  openroad -python macro_short_waiver.py pins DB.odb REPORT.rpt OUT_PINS.json                                   (pin shapes of the instances named in Short markers)"""
import json
import re
import sys


def parse_report(text):
    """drt::check_drc report -> [{type, srcs:[(kind,name)], layer, bbox:[x0,y0,x1,y1] um}]"""
    out, cur = [], None
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("violation type:"):
            cur = dict(type=s.split(":", 1)[1].strip(), srcs=[], layer=None, bbox=None); out.append(cur)
        elif cur is not None and s.startswith("srcs:"):
            cur["srcs"] = [tuple(x.split(":", 1)) for x in s[5:].split()]
        elif cur is not None and s.startswith("bbox"):
            m = re.match(r"bbox\s*=\s*\(([-\d.]+),\s*([-\d.]+)\)\s*-\s*\(([-\d.]+),\s*([-\d.]+)\)\s*on Layer (\w+)", s)
            if m:
                cur["bbox"] = [float(m[i]) for i in range(1, 5)]; cur["layer"] = m[5]
    return out


def inside(b, r, tol=0.0005):
    return r[0] - tol <= b[0] and r[1] - tol <= b[1] and b[2] <= r[2] + tol and b[3] <= r[3] + tol


def classify(markers, pins, empty=()):
    """pins = {inst: {master, pins: [{pin, net, layer, rect[um]}]}} -> (waived, failed): lists of dicts"""
    waived, failed = [], []
    for m in markers:
        if m["type"] != "Short":
            continue
        kinds = sorted(k for k, _ in m["srcs"])
        why = None
        if kinds != ["inst", "net"] or m["bbox"] is None:
            why = "not a net-vs-instance marker (srcs %s)" % (m["srcs"],)
        else:
            net = next(n for k, n in m["srcs"] if k == "net").replace("\\", "")
            inst = next(n for k, n in m["srcs"] if k == "inst")
            rec = pins.get(inst)
            hit = None
            if rec is None:
                why = "instance %s has no pin data" % inst
            else:
                for p in rec["pins"]:
                    if p["layer"] == m["layer"] and p["net"] == net and inside(m["bbox"], p["rect"]):
                        hit = p; break
                if hit is None:
                    why = "marker is not inside a pin of %s on %s connected to net %s" % (inst, m["layer"], net)
        row = dict(bbox=m["bbox"], layer=m["layer"], srcs=m["srcs"])
        if why:
            failed.append(dict(row, reason=why))
        else:
            master = pins[inst]["master"]
            waived.append(dict(row, inst=inst, master=master, pin=hit["pin"], net=net, pin_rect=hit["rect"],
                               gds="declared-empty (abstract only)" if master in set(empty) else "real GDS present"))
    return waived, failed


def collect_pins(db_path, report_path, out_path):
    import odb
    o = odb.dbDatabase.create(); odb.read_db(o, db_path); b = o.getChip().getBlock(); u = float(b.getDbUnitsPerMicron())
    marks = [m for m in parse_report(open(report_path).read()) if m["type"] == "Short"]
    pins = {}
    for m in marks:
        for k, n in m["srcs"]:
            if k != "inst" or n in pins: continue
            inst = b.findInst(n)
            if inst is None: continue
            rows = []
            for it in inst.getITerms():
                net = it.getNet()
                for mp in it.getMTerm().getMPins():
                    for g in mp.getGeometry():
                        if g.getTechLayer() is None: continue
                        bb = inst.getBBox(); o_ = str(inst.getOrient())
                        fx, fy = o_ in ("MY", "R180"), o_ in ("MX", "R180")
                        if o_ not in ("R0", "MY", "MX", "R180"):
                            raise SystemExit("orientation %s of %s not handled" % (o_, n))
                        xs = sorted((bb.xMax() - g.xMax(), bb.xMax() - g.xMin()) if fx else (bb.xMin() + g.xMin(), bb.xMin() + g.xMax()))
                        ys = sorted((bb.yMax() - g.yMax(), bb.yMax() - g.yMin()) if fy else (bb.yMin() + g.yMin(), bb.yMin() + g.yMax()))
                        r = type("R", (), dict(xMin=lambda self: xs[0], xMax=lambda self: xs[1], yMin=lambda self: ys[0], yMax=lambda self: ys[1]))()
                        rows.append(dict(pin=it.getMTerm().getName(), net=net.getName() if net else None, layer=g.getTechLayer().getName(),
                                         rect=[r.xMin() / u, r.yMin() / u, r.xMax() / u, r.yMax() / u]))
            pins[n] = dict(master=inst.getMaster().getName(), pins=rows)
    json.dump(pins, open(out_path, "w"))
    print("PINS", {k: len(v["pins"]) for k, v in pins.items()})


def main(argv):
    if argv[1] == "pins":
        collect_pins(argv[2], argv[3], argv[4]); return 0
    empty = ()
    if "--empty" in argv:
        empty = argv[argv.index("--empty") + 1].split(",")
    markers = parse_report(open(argv[2]).read())
    waived, failed = classify(markers, json.load(open(argv[3])), empty)
    rec = dict(schema="opentallas.macro_short_waiver.v1", shorts=sum(1 for m in markers if m["type"] == "Short"), waived=waived, failed=failed,
               verdict="PASS" if not failed else "FAIL")
    if "--out" in argv:
        json.dump(rec, open(argv[argv.index("--out") + 1], "w"), indent=1)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in rec.items()}))
    for f in failed: print("FAIL", f["reason"], f["bbox"], f["layer"])
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

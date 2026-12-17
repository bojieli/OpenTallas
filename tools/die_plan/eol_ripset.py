#!/usr/bin/env python3
"""EOL-RIPSET 12-16: a unit's drc_truth keep-all marker list -> the inputs of the frozen-net rip-and-reroute (HEAD-DRC-REPAIR fixfz.sh).

Class handled: the TWO-NET Lef58EolKeepOut marker that drc_truth keeps as a real candidate (the EOL net and the blocker net are both
named in the marker's srcs).  Rule (COORD 12-16): rip BOTH nets of the marker; a marker with a clock net is SKIPPED with the reason (the clock
is frozen) unless ECO_ALLOW_CLOCK=1 is set deliberately (env or --allow-clock).  Same-net keep-out markers (own-metal cover) are not this tool's
class; they are reported as `not_this_class` and never ripped.

Two steps, because only the second one needs OpenROAD:
    openroad -python -no_init -exit eol_ripset.py netinfo ODB MARKS_JSON NETINFO_JSON      # per net: clock?, top wire layer, top guide layer
    python3 -I eol_ripset.py plan MARKS_JSON NETINFO_JSON OUTDIR [--allow-clock] [--block] [--default-top M7] [--drt-log ROUTE_LOG]
OUTDIR gets: nets.txt (Tcl list, the `@file` of fixfz.sh), ft.txt (OT_HEI_FORCE_TOP, empty = kit/guide ceiling), fz_skip.txt (OT_FZ_SKIP),
block.tsv (OT_HEI_BLOCK_TSV rows in um; only with --block), plan.json (which marker, which nets, why).

Layer ceiling: max(default M7, top wire layer of the ripped nets + margin); margin 0 reproduces the validated hand picks (M7/M7/M7/M8), +1 would not.  DRT-0155 fallback: a route log that says a guide sits above the forced
ceiling means FORCE_TOP is dropped (ft.txt empty = the kept guides' layer is allowed, as the hd_host_e f13b run did) and the plan says so.
"""
import argparse
import collections
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

RULE = "Lef58EolKeepOut"
CLOCK_RE = re.compile(r"(^|/)(clk|clknet|fclk|otstb_cnet|cts_|clkbuf)")       # fixfz.sh freezes the same prefixes at the start of the name; here also after a hierarchy slash (skipping is the safe side)
DEFAULT_TOP = "M7"
DRT0155 = re.compile(r"DRT-0155\].*uses layer (M\d+).*outside the allowed routing range \[(M\d+)[^\]]*?(M\d+)")


def lvl(layer):
    m = re.fullmatch(r"M(\d+)", str(layer or ""))
    return int(m.group(1)) if m else 0


def net_srcs(m):
    return [s[4:] for s in m.get("srcs", ()) if s.startswith("net:")]


def is_two_net_eol(m):
    ns = net_srcs(m)
    return m.get("rule") == RULE and len(ns) == 2 and len(m["srcs"]) == 2 and ns[0] != ns[1]


def real_marker_ids(marks):
    """indices of the markers drc_truth keeps as REAL-CANDIDATE, decided by drc_truth's own judge+classify (class E needs the class-D patches
    of the whole report, so each marker is classified together with those patches and counted as the difference)."""
    import drc_truth as T
    patches = [x for x in marks if x.get("rule") in ("Min Width", "Min Step") and len(net_srcs(x)) == 1 and len(x["srcs"]) == 1]
    base = T.classify(patches)["real_candidates"]
    out = set()
    for i, m in enumerate(marks):
        if m.get("rule") != RULE:
            continue
        if T.classify(patches + [m])["real_candidates"] - base == 1:
            out.add(i)
    return out


def is_clock(name, info):
    i = info.get(name) or {}
    return bool(i.get("clock")) or bool(CLOCK_RE.search(name))


def plan(marks, netinfo, allow_clock=False, default_top=DEFAULT_TOP, block=False, drt_text=None, margin=0):
    info = netinfo.get("nets", netinfo)
    real = real_marker_ids(marks)
    rows, ripped, skipped = [], [], []
    for i, m in enumerate(marks):
        if m.get("rule") != RULE or i not in real:
            continue
        ns = net_srcs(m)
        row = dict(index=i, layer=m.get("layer"), box=m.get("box"), nets=ns)
        if not is_two_net_eol(m):
            row.update(action="not_this_class", why="%d net(s) in srcs (same-net keep-out is the own-metal-cover class, not ripped here)" % len(ns))
            skipped.append(row)
            rows.append(row)
            continue
        missing = [n for n in ns if n not in info]
        if missing:
            row.update(action="skipped", why="net not found in the netinfo/odb: %s" % ",".join(missing))
            skipped.append(row)
            rows.append(row)
            continue
        clk = [n for n in ns if is_clock(n, info)]
        if clk and not allow_clock:
            row.update(action="skipped", why="clock net %s is frozen (set ECO_ALLOW_CLOCK=1 to rip it deliberately)" % ",".join(clk))
            skipped.append(row)
            rows.append(row)
            continue
        row.update(action="rip", why="two-net EOL keep-out: rip both the EOL net and the blocker net", clock=clk)
        rows.append(row)
        for n in ns:
            if n not in ripped:
                ripped.append(n)
    top_wire = max([lvl((info.get(n) or {}).get("top_wire")) for n in ripped] or [0])
    ceil = max(lvl(default_top), top_wire + margin if top_wire else 0)
    ft = "M%d" % ceil if ripped else ""
    notes = []
    gtop = lvl(netinfo.get("max_guide")) if isinstance(netinfo, dict) and "nets" in netinfo else 0
    if ripped and gtop > ceil:
        notes.append("block has guides up to M%d above the forced ceiling %s: DRT-0155 is possible; if it fires use --drt-log to drop the force" % (gtop, ft))
    fallback = None
    if block and len({r["layer"] for r in rows if r["action"] == "rip"}) > 1:
        notes.append("--block: the rip markers span several layers; one fixfz run blocks all rows on all layers of its list, so only block_<layer>.tsv per layer are written (no block.tsv)")
    if drt_text and ft:
        hit = None
        for h in DRT0155.finditer(drt_text):
            if lvl(h.group(1)) > lvl(h.group(3)):            # a guide ABOVE the allowed range (one below it is another problem)
                hit = h
                break
        if hit:
            fallback = dict(guide_layer=hit.group(1), range_top=hit.group(3), dropped_force=ft)
            notes.append("DRT-0155 fallback: a guide on %s is outside the allowed range up to %s: FORCE_TOP %s dropped, the kept-guide layer is allowed" % (hit.group(1), hit.group(3), ft))
            ft = ""
    fz_skip = [n for r in rows if r["action"] == "rip" for n in r["nets"] if n in ripped and is_clock(n, info)]
    spots = []
    if block:
        for r in rows:
            if r["action"] == "rip" and r["box"]:
                x0, y0, x1, y1 = [v / 1000.0 for v in r["box"]]
                spots.append((r["layer"], x0 - 0.020, y0 - 0.020, x1 + 0.020, y1 + 0.020))
    return dict(schema="opentallas.eol_ripset.v1", markers=rows, ripped_nets=ripped, skipped=skipped, ft=ft, force_top_ceiling=ceil, fz_skip=sorted(set(fz_skip)),
                block_spots=spots, notes=notes, drt0155_fallback=fallback, allow_clock=bool(allow_clock))


def tcl_word(n):
    return "{%s}" % n


def write_outputs(p, outdir):
    d = Path(outdir)
    d.mkdir(parents=True, exist_ok=True)
    (d / "nets.txt").write_text(" ".join(tcl_word(n) for n in p["ripped_nets"]) + "\n")
    (d / "ft.txt").write_text(p["ft"] + ("\n" if p["ft"] else ""))
    (d / "fz_skip.txt").write_text(" ".join(tcl_word(n) for n in p["fz_skip"]) + ("\n" if p["fz_skip"] else ""))
    layers = [f for f in d.glob("block_M*.tsv") if re.fullmatch(r"block_M[0-9]+\.tsv", f.name)]
    for old in [d / "block.tsv", d / "block_layers.txt", *layers]:
        old.unlink(missing_ok=True)                           # a rerun never leaves the last run's obstructions behind
    by = collections.defaultdict(list)
    for sp in p["block_spots"]:
        by[sp[0]].append("%.3f %.3f %.3f %.3f" % sp[1:])
    for layer, rows in by.items():
        (d / ("block_%s.tsv" % layer)).write_text("\n".join(sorted(set(rows))) + "\n")
    if len(by) == 1:                                          # fixfz.sh blocks every row on EVERY layer of one list: only a one-layer plan maps onto one run
        layer = next(iter(by))
        (d / "block.tsv").write_text((d / ("block_%s.tsv" % layer)).read_text())
        (d / "block_layers.txt").write_text(layer + "\n")
    (d / "plan.json").write_text(json.dumps(p, indent=1) + "\n")


def netinfo_from_odb(odb_path, marks):
    import odb                                                      # only inside openroad -python
    db = odb.dbDatabase.create()
    odb.read_db(db, odb_path)
    blk = db.getChip().getBlock()
    want = sorted({n for m in marks if m.get("rule") == RULE for n in net_srcs(m)})
    out = {}
    for n in want:
        net = blk.findNet(n) or blk.findNet(n.replace("\\", ""))
        if net is None:
            continue
        top = 0
        w = net.getWire()
        if w:
            it, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
            it.begin(w)
            while it.getNextPath(path):
                while it.getNextShape(ps):
                    s = ps.shape
                    if not s.isVia():
                        top = max(top, lvl(s.getTechLayer().getName()))
        gt = max([lvl(g.getLayer().getName()) for g in net.getGuides()] or [0])
        out[n] = dict(clock=str(net.getSigType()) == "CLOCK", top_wire="M%d" % top if top else "", top_guide="M%d" % gt if gt else "")
    mg = 0
    for net in blk.getNets():
        for g in net.getGuides():
            mg = max(mg, lvl(g.getLayer().getName()))
    return dict(schema="opentallas.eol_netinfo.v1", odb=odb_path, nets=out, max_guide="M%d" % mg if mg else "")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("netinfo")
    a.add_argument("odb")
    a.add_argument("marks")
    a.add_argument("out")
    b = sub.add_parser("plan")
    b.add_argument("marks")
    b.add_argument("netinfo")
    b.add_argument("outdir")
    b.add_argument("--allow-clock", action="store_true", default=os.environ.get("ECO_ALLOW_CLOCK") == "1")
    b.add_argument("--block", action="store_true", help="also emit the marker sites as routing obstructions on the marker layer (off: the hand picks used none)")
    b.add_argument("--default-top", default=DEFAULT_TOP)
    b.add_argument("--drt-log", default=None)
    b.add_argument("--margin", type=int, default=0, help="layers added above the ripped nets' own top wire layer (default 0)")
    ns = ap.parse_args(argv)
    marks = json.load(open(ns.marks))
    if ns.cmd == "netinfo":
        json.dump(netinfo_from_odb(ns.odb, marks), open(ns.out, "w"), indent=1)
        return 0
    drt_text = Path(ns.drt_log).read_text(errors="replace") if ns.drt_log else None       # a missing file is an error, never "no fallback"
    p = plan(marks, json.load(open(ns.netinfo)), ns.allow_clock, ns.default_top, ns.block, drt_text, ns.margin)
    write_outputs(p, ns.outdir)
    if not p["ripped_nets"]:
        print("EOL_RIPSET nothing to rip (%d markers skipped): exit 3" % len(p["skipped"]))
        return 3
    print("EOL_RIPSET rip %d nets from %d markers, skipped %d, ft=%s" % (len(p["ripped_nets"]), sum(1 for r in p["markers"] if r["action"] == "rip"), len(p["skipped"]), p["ft"] or "-"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

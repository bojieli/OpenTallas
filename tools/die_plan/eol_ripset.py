#!/usr/bin/env python3
"""EOL-RIPSET 12-16: a unit's drc_truth keep-all marker list -> the inputs of the frozen-net rip-and-reroute (HEAD-DRC-REPAIR fixfz.sh).

Class handled: the TWO-NET Lef58EolKeepOut marker that drc_truth keeps as a real candidate (the EOL net and the blocker net are both
named in the marker's srcs).  POWER and GROUND nets always stay frozen, even with clock overrides.
Rule (COORD 12-16): rip BOTH nets of the marker; a marker with a clock net is SKIPPED with the reason (the clock
is frozen) unless ECO_ALLOW_CLOCK=1 is set deliberately (env or --allow-clock).  Same-net keep-out markers (own-metal cover) are not this tool's
class; they are reported as `not_this_class` and never ripped.

CLOCK-LEAF 12-19 (COORD ruling): `--allow-clock-leaf` rips a marker's clock net ONLY when the net is a leaf, decided by its LOADS (netinfo: loads,
n_buffer_loads, is_leaf), never by its name: a net qualifies only if no load instance drives another clock-pattern or CLOCK-sigtype net.  A net with a
buffer/inverter load (trunk, mid-tree) is skipped "not a leaf (N buffer load)".  ECO_ALLOW_CLOCK=1 / --allow-clock keep their meaning (any clock net); the wave
uses only the new flag, which ignores the env.  `gate5 NETDIFF_JSON PLAN_JSON` checks after the route that only the ripped nets changed.
The credit step compares the re-sign with the counted record: signoff_compare.py.

Two steps, because only the second one needs OpenROAD:
    openroad -python -no_init -exit eol_ripset.py netinfo ODB MARKS_JSON NETINFO_JSON      # per net: clock?, top wire layer, top guide layer
    python3 -I eol_ripset.py plan MARKS_JSON NETINFO_JSON OUTDIR [--allow-clock] [--block] [--default-top M7] [--drt-log ROUTE_LOG]
OUTDIR gets: nets.txt (Tcl list, the `@file` of fixfz.sh), ft.txt (OT_HEI_FORCE_TOP, empty = kit/guide ceiling), fz_skip.txt (OT_FZ_SKIP),
block.tsv (OT_HEI_BLOCK_TSV rows in um; only with --block), plan.json (which marker, which nets, why).

Classes (--classes, default two-net only; DRC-RECIPE (b) 12-19):
  two-net   the class above.  A two-net marker at the SAME layer+box as in the previous result's marks (--prev-marks) is also given a block spot (marker box +30 nm).
  same-net  one-net Lef58EolKeepOut that drc_truth keeps (own-metal cover < 0.999): rip that net, block spot = marker box grown 30 nm on the marker layer.
  corner    Corner Spacing M2 that drc_truth keeps: rip the marker net(s), TWO spots with vx = marker x0 - 14 nm and y0 = marker y0:
            M2 [vx-80, y0-36, vx+80, y0+34] and M3 [vx-27, y0-116, vx+28, y0+104] (an M2-only rect did not clear it).
  Metal Spacing on M1 and M6 (real) is reported `no_lever` and never ripped; so is Corner Spacing off M2.  Clock nets stay skipped.
  A frozen neighbour net whose wire (marker `near`) lies in a block spot of the new recipes is added to the rip set (h16_n9_s11: a rerouted net
  was laid over a frozen neighbour = Short); the wave must still run the merged short scan and stop on shorts > 0.
  Default path (--classes two-net, no --prev-marks) is byte-identical to before EXCEPT: ft.txt/plan.json `ft` is empty (with a note) whenever
  netinfo max_guide is above the computed ceiling (DRT-0155 plan-time rule below).  plan.json keys `classes`, row `rule`, row `spots`, and
  block_manifest.tsv appear only with --classes other than two-net or --prev-marks.
  Spots are written per layer (block_<layer>.tsv + block_manifest.tsv) for OT_HEI_BLOCK_DIR of hold_eco_internal_route.tcl.

Layer ceiling: max(default M7, top wire layer of the ripped nets + margin); margin 0 reproduces the validated hand picks (M7/M7/M7/M8), +1 would not.  DRT-0155 plan-time rule: when the block's highest guide (netinfo max_guide) is above the computed ceiling the force is NOT written (ft.txt empty; DRT-0155 fires on a
KEPT net's guide above the forced range: cbf_q11 net86834, sle_stm_v1 _004720_) and the plan says so.  DRT-0155 fallback: a route log that says a guide sits above the forced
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
CORNER_RULE = "Corner Spacing"
SPACING_RULE = "Metal Spacing"
CLASSES = ("two-net", "same-net", "corner")
DEFAULT_CLASSES = ("two-net",)
NO_LEVER_SPACING_LAYERS = ("M1", "M6")
SAME_NET_GROW_NM = 30
TWO_NET_GROW_NM = 20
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


def real_marker_ids(marks, rules=(RULE,)):
    """indices of the markers of `rules` that drc_truth keeps as REAL-CANDIDATE, decided by drc_truth's own judge+classify (class E needs the class-D patches
    of the whole report, so each marker is classified together with those patches and counted as the difference)."""
    import drc_truth as T
    patches = [x for x in marks if x.get("rule") in ("Min Width", "Min Step") and len(net_srcs(x)) == 1 and len(x["srcs"]) == 1]
    base = T.classify(patches)["real_candidates"]
    out = set()
    for i, m in enumerate(marks):
        if m.get("rule") not in rules:
            continue
        if T.classify(patches + [m])["real_candidates"] - base == 1:
            out.add(i)
    return out


def is_supply(name, info):
    """Older netinfo lacks sig_type. Recognize conventional rail names there too."""
    return ((info.get(name) or {}).get("sig_type") in ("POWER", "GROUND")
            or name.rsplit("/", 1)[-1].upper() in ("VDD", "VSS", "VCC", "GND"))


def is_clock(name, info):
    i = info.get(name) or {}
    return bool(i.get("clock")) or bool(CLOCK_RE.search(name))


def leaf_problem(name, info):
    """None when the clock net is a leaf by its LOADS (no load drives another clock net); else why not.  The name is never consulted."""
    i = info.get(name) or {}
    nb, loads = i.get("n_buffer_loads"), i.get("loads")
    if nb is None or i.get("is_leaf") is None or not loads:
        return "no load census for the net (netinfo lacks loads/n_buffer_loads/is_leaf)"
    if nb != 0 or i["is_leaf"] is not True:
        return "not a leaf (%d buffer load%s)" % (nb, "" if nb == 1 else "s")
    return None


def grow_spot(layer, box, nm):
    return (layer, box[0] - nm, box[1] - nm, box[2] + nm, box[3] + nm)


def corner_spots(box):
    """Corner Spacing M2 recipe (nm, ints): vx = marker x0 - 14, y0 = marker y0; M2 [vx-80, y0-36, vx+80, y0+34], M3 [vx-27, y0-116, vx+28, y0+104]"""
    vx, y0 = box[0] - 14, box[1]
    return [("M2", vx - 80, y0 - 36, vx + 80, y0 + 34), ("M3", vx - 27, y0 - 116, vx + 28, y0 + 104)]


def spots_um(spots):
    return [(l, x0 / 1000.0, y0 / 1000.0, x1 / 1000.0, y1 / 1000.0) for l, x0, y0, x1, y1 in spots]


def legacy_spots(rows, block):
    """the default path's --block spots, computed as before the recipes existed (same float values in plan.json)"""
    return [(r["layer"], r["box"][0] / 1000.0 - 0.020, r["box"][1] / 1000.0 - 0.020, r["box"][2] / 1000.0 + 0.020, r["box"][3] / 1000.0 + 0.020)
            for r in rows if block and r["action"] == "rip" and r["box"]]


def frozen_neighbours(marker, spots, ripped_names):
    """signal nets whose `near` wire/via/rect overlaps a block spot (spots in nm) of the marker's layer: a reroute would be laid over them"""
    out = []
    for sh in marker.get("near") or ():
        if sh.get("kind") == "swire" or not sh.get("box") or sh.get("owner") in ripped_names or sh.get("owner") in out:
            continue
        bx = sh["box"]
        if any(bx[0] < s[3] and s[1] < bx[2] and bx[1] < s[4] and s[2] < bx[3] for s in spots if s[0] == marker.get("layer")):
            out.append(sh["owner"])
    return out


def plan(marks, netinfo, allow_clock=False, default_top=DEFAULT_TOP, block=False, drt_text=None, margin=0, classes=("two-net",), prev_marks=None,
         allow_clock_leaf=False):
    unknown = [c for c in classes if c not in CLASSES]
    if unknown:
        raise ValueError("unknown class %s (known: %s)" % (",".join(unknown), ",".join(CLASSES)))
    info = netinfo.get("nets", netinfo)
    recipe = tuple(classes) != DEFAULT_CLASSES or prev_marks is not None       # the default path writes exactly what it wrote before the recipes
    rules = (RULE, CORNER_RULE, SPACING_RULE) if recipe else (RULE,)
    real = real_marker_ids(marks, rules)
    prev_boxes = {(m.get("layer"), tuple(m.get("box") or ())) for m in (prev_marks or ()) if m.get("rule") == RULE}
    rows, ripped, skipped = [], [], []
    pending = []                                     # (row, marker) of the new recipes, for the frozen-neighbour pass
    for i, m in enumerate(marks):
        if m.get("rule") not in rules or i not in real:
            continue
        ns = net_srcs(m)
        rule, layer = m.get("rule"), m.get("layer")
        row = dict(index=i, layer=layer, box=m.get("box"), nets=ns)
        if recipe:
            row["rule"] = rule
        spots, kind = [], None
        if rule == SPACING_RULE:
            if layer in NO_LEVER_SPACING_LAYERS:
                row.update(action="no_lever", why="Metal Spacing on %s has no rip/obstruction recipe (reported, never ripped)" % layer)
            else:
                row.update(action="not_this_class", why="Metal Spacing on %s is not a rip class" % layer)
        elif rule == CORNER_RULE:
            if "corner" not in classes:
                row.update(action="not_this_class", why="Corner Spacing needs --classes corner")
            elif layer != "M2":
                row.update(action="no_lever", why="Corner Spacing on %s: the recipe is M2 only (reported, never ripped)" % layer)
            elif not (1 <= len(ns) <= 2) or not m.get("box") or len(m["srcs"]) != len(ns):
                row.update(action="not_this_class", why="Corner Spacing marker without 1-2 net sources / box")
            else:
                kind = "corner"
                spots = corner_spots(m["box"])
        elif is_two_net_eol(m):
            if "two-net" not in classes:
                row.update(action="not_this_class", why="two-net EOL needs --classes two-net")
            else:
                kind = "two-net"
                if m.get("box") and (layer, tuple(m["box"])) in prev_boxes:
                    spots = [grow_spot(layer, m["box"], SAME_NET_GROW_NM)]
                    row["repeat"] = True
                elif block and m.get("box"):
                    spots = [grow_spot(layer, m["box"], TWO_NET_GROW_NM)]
        elif len(ns) == 1 and len(m["srcs"]) == 1 and rule == RULE:
            if "same-net" not in classes:
                row.update(action="not_this_class", why="1 net(s) in srcs (same-net keep-out is the own-metal-cover class, not ripped here)")
            elif not m.get("box"):
                row.update(action="not_this_class", why="same-net marker without a box")
            else:
                kind = "same-net"
                spots = [grow_spot(layer, m["box"], SAME_NET_GROW_NM)]
        else:
            row.update(action="not_this_class", why="%d net(s) in srcs (same-net keep-out is the own-metal-cover class, not ripped here)" % len(ns))
        if kind is not None:
            missing = [n for n in ns if n not in info]
            supplies = [n for n in ns if is_supply(n, info)]
            clk = [n for n in ns if is_clock(n, info)]
            if missing:
                row.update(action="skipped", why="net not found in the netinfo/odb: %s" % ",".join(missing))
            elif supplies:
                row.update(action="skipped", why="supply net %s is frozen" % ",".join(supplies))
            elif clk and not allow_clock and not allow_clock_leaf:
                row.update(action="skipped", why="clock net %s is frozen (set ECO_ALLOW_CLOCK=1 to rip it deliberately)" % ",".join(clk))
            elif clk and not allow_clock and any(leaf_problem(n, info) for n in clk):
                row.update(action="skipped", why="clock net %s" % "; ".join("%s: %s" % (n, leaf_problem(n, info)) for n in clk if leaf_problem(n, info)))
            else:
                row.update(action="rip", why={"two-net": "two-net EOL keep-out: rip both the EOL net and the blocker net",
                                              "same-net": "same-net EOL keep-out (own-metal cover < 0.999): rip the net, block the marker spot",
                                              "corner": "Corner Spacing M2: rip the marker net(s), block the M2+M3 corner spots"}[kind], clock=clk, spots=spots)
                for n in ns:
                    if n not in ripped:
                        ripped.append(n)
                if kind != "two-net" or row.get("repeat"):
                    pending.append((row, m))
        if row["action"] in ("skipped", "not_this_class", "no_lever"):
            skipped.append(row)
        rows.append(row)
    notes = []
    for row, m in pending:                          # the falsifier of the recipe: a rerouted net laid over a FROZEN neighbour
        for n in frozen_neighbours(m, row["spots"], set(ripped)):
            if n not in info:
                notes.append("frozen neighbour %s sits in the block spot of marker %d but is not in the netinfo: not ripped, check the merged short scan" % (n, row["index"]))
            elif is_supply(n, info):
                notes.append("frozen supply neighbour %s at marker %d stays untouched" % (n, row["index"]))
            elif is_clock(n, info) and not allow_clock and not (allow_clock_leaf and leaf_problem(n, info) is None):
                notes.append("frozen CLOCK neighbour %s sits in the block spot of marker %d: not ripped (frozen), check the merged short scan" % (n, row["index"]))
            else:
                ripped.append(n)
                row.setdefault("neighbours_ripped", []).append(n)
                notes.append("frozen neighbour %s sits in the block spot of marker %d: added to the rip set" % (n, row["index"]))
    top_wire = max([lvl((info.get(n) or {}).get("top_wire")) for n in ripped] or [0])
    ceil = max(lvl(default_top), top_wire + margin if top_wire else 0)
    ft = "M%d" % ceil if ripped else ""
    gtop = lvl(netinfo.get("max_guide")) if isinstance(netinfo, dict) and "nets" in netinfo else 0
    if ripped and gtop > ceil:
        # DRT-0155 fires on a KEPT net's guide above the forced range (cbf_q11 net86834, sle_stm_v1 _004720_, neither ripped): do not force
        notes.append("block has guides up to M%d above the computed ceiling %s: the force is NOT written (ft empty, DRT-0155 avoided at plan time)" % (gtop, ft))
        ft = ""
    fallback = None
    spots = [sp for r in rows if r["action"] == "rip" for sp in r.get("spots", ())]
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
    for r in rows:
        if recipe:
            r["spots"] = [list(sp) for sp in r.get("spots", ())]
        else:
            r.pop("spots", None)
    return dict(schema="opentallas.eol_ripset.v1", markers=rows, ripped_nets=ripped, skipped=skipped, ft=ft, force_top_ceiling=ceil, fz_skip=sorted(set(fz_skip)),
                block_spots=spots_um(spots) if recipe else legacy_spots(rows, block), notes=notes, drt0155_fallback=fallback, allow_clock=bool(allow_clock), **(dict(allow_clock_leaf=True) if allow_clock_leaf else {}), **(dict(classes=list(classes)) if recipe else {}))


def tcl_word(n):
    return "{%s}" % n


def write_outputs(p, outdir):
    d = Path(outdir)
    d.mkdir(parents=True, exist_ok=True)
    (d / "nets.txt").write_text(" ".join(tcl_word(n) for n in p["ripped_nets"]) + "\n")
    (d / "ft.txt").write_text(p["ft"] + ("\n" if p["ft"] else ""))
    (d / "fz_skip.txt").write_text(" ".join(tcl_word(n) for n in p["fz_skip"]) + ("\n" if p["fz_skip"] else ""))
    layers = [f for f in d.glob("block_M*.tsv") if re.fullmatch(r"block_M[0-9]+\.tsv", f.name)]
    for old in [d / "block.tsv", d / "block_layers.txt", d / "block_manifest.tsv", *layers]:
        old.unlink(missing_ok=True)                           # a rerun never leaves the last run's obstructions behind
    by = collections.defaultdict(list)
    for sp in p["block_spots"]:
        by[sp[0]].append("%.3f %.3f %.3f %.3f" % sp[1:])
    for layer, rows in by.items():
        (d / ("block_%s.tsv" % layer)).write_text("\n".join(sorted(set(rows))) + "\n")
    if by and "classes" in p:                                 # new-recipe plans only: the default path writes no manifest; the per-layer manifest the route (OT_HEI_BLOCK_DIR) is checked against
        (d / "block_manifest.tsv").write_text("".join("%s\tblock_%s.tsv\t%d\n" % (l, l, len(set(by[l]))) for l in sorted(by, key=lvl)))
    if len(by) == 1:                                          # fixfz.sh blocks every row on EVERY layer of one list: only a one-layer plan maps onto one run
        layer = next(iter(by))
        (d / "block.tsv").write_text((d / ("block_%s.tsv" % layer)).read_text())
        (d / "block_layers.txt").write_text(layer + "\n")
    (d / "plan.json").write_text(json.dumps(p, indent=1) + "\n")


def is_register_load(inst):
    """a sink: the instance's master is sequential (flop/latch) or a macro block.  Unknown (no master, no isSequential) = not a sink, fail closed."""
    m = inst.getMaster() if hasattr(inst, "getMaster") else None
    if m is None:
        return False
    return bool(getattr(m, "isSequential", lambda: False)()) or bool(getattr(m, "isBlock", lambda: False)())


def clock_load_info(net, clock_name=None):
    """loads / n_buffer_loads / is_leaf of one CLOCK net from the odb (duck-typed: getITerms, getBTerms, isInputSignal, getInst, getMaster).
    EXACT RULE.  Every input iterm on the net is a load; every BTerm (top-level port) on the net is a load AND counts as non-leaf (the net leaves the block).
    A load is a buffer load (non-leaf) when its instance
      (a) drives any other net that is CLOCK-sigtype or named like a clock (a clock buffer/inverter/gate, whatever its master), or
      (b) is not a register or macro (master not sequential and not a block) and has any signal output: a combinational cell on a clock net is
          treated as a tree element, because the driven net may be SIGNAL-typed and plainly named (fail closed).
    Only registers/macros (and cells with no signal output) are sinks.  is_leaf = there is at least one load and n_buffer_loads == 0.
    Not run against a real odb in CI: one real run is a post-merge check."""
    clock_name = clock_name or (lambda n: bool(CLOCK_RE.search(n)))
    loads, nbuf = [], 0
    for it in net.getITerms():
        if not it.isInputSignal():
            continue
        inst = it.getInst()
        loads.append(inst.getName() + "/" + it.getMTerm().getName())
        outs = [o for o in inst.getITerms() if o.isOutputSignal() and o.getNet() is not None and o.getNet() is not net]
        drives_clock = any(str(o.getNet().getSigType()) == "CLOCK" or clock_name(o.getNet().getName()) for o in outs)
        nbuf += bool(drives_clock or (outs and not is_register_load(inst)))
    bterms = list(net.getBTerms()) if hasattr(net, "getBTerms") else []
    for b in bterms:
        loads.append("PORT/" + b.getName())
        nbuf += 1
    return dict(loads=len(loads), n_buffer_loads=nbuf, is_leaf=bool(loads) and nbuf == 0)


def netinfo_from_odb(odb_path, marks):
    import odb                                                      # only inside openroad -python
    db = odb.dbDatabase.create()
    odb.read_db(db, odb_path)
    blk = db.getChip().getBlock()
    want = sorted({n for m in marks if m.get("rule") in (RULE, CORNER_RULE, SPACING_RULE) for n in net_srcs(m)}
                  | {sh["owner"] for m in marks if m.get("rule") in (RULE, CORNER_RULE) for sh in m.get("near") or () if sh.get("kind") != "swire" and sh.get("owner")})
    out = {}
    for n in want:
        net = blk.findNet(n) or blk.findNet(n.replace("\\", ""))
        if net is None:
            continue
        sig_type = str(net.getSigType())
        out[n] = dict(sig_type=sig_type, clock=sig_type == "CLOCK", top_wire="", top_guide="")
        if is_supply(n, out):
            continue  # A rail can have hundreds of thousands of terminals.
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
            # A patch on the upper landing also sets the reroute ceiling.
            dec = odb.dbWireDecoder()
            dec.begin(w)
            for _op_index in range(w.length() + 1):
                op = dec.next()
                if op == dec.END_DECODE:
                    break
                if op == dec.RECT:
                    top = max(top, lvl(dec.getLayer().getName()))
            else:
                raise RuntimeError("wire decoder exceeded opcode count")
        gt = max([lvl(g.getLayer().getName()) for g in net.getGuides()] or [0])
        out[n].update(top_wire="M%d" % top if top else "", top_guide="M%d" % gt if gt else "")
        out[n].update(clock_load_info(net))
    mg = 0
    for net in blk.getNets():
        for g in net.getGuides():
            mg = max(mg, lvl(g.getLayer().getName()))
    return dict(schema="opentallas.eol_netinfo.v1", odb=odb_path, nets=out, max_guide="M%d" % mg if mg else "")


class Gate5Error(ValueError):
    pass


def gate5(netdiff, plan_json):
    """netdiff is the real producer's output (netdiff.py: {"stats", "nets_a", "nets_b", "changed_nets": [...], "n_changed": N}).  Only `changed_nets`
    is read; a missing key, a non-list, or n_changed absent/disagreeing with the list raises Gate5Error (fail CLOSED, CLI exit 2).
    PASS only when the changed set is exactly the ripped nets; FAIL names every extra changed net and every ripped net that did not change."""
    if not isinstance(netdiff, dict) or not isinstance(netdiff.get("changed_nets"), list):
        raise Gate5Error("netdiff has no changed_nets list (keys: %s)" % sorted(netdiff) if isinstance(netdiff, dict) else "netdiff is not an object")
    if not isinstance(netdiff.get("n_changed"), int) or netdiff["n_changed"] != len(netdiff["changed_nets"]):
        raise Gate5Error("n_changed %r does not match len(changed_nets) %d" % (netdiff.get("n_changed"), len(netdiff["changed_nets"])))
    ripped = set(plan_json.get("ripped_nets", ()))
    changed = set(netdiff["changed_nets"])
    extra, lost = sorted(changed - ripped), sorted(ripped - changed)
    ok = bool(ripped) and not extra and not lost
    return dict(verdict="PASS" if ok else "FAIL", n_changed=netdiff["n_changed"], n_ripped=len(ripped), changed_not_ripped=extra, ripped_not_changed=lost)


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
    b.add_argument("--allow-clock", action="store_true")
    b.add_argument("--allow-clock-leaf", action="store_true", help="rip a marker's clock net only if it is a leaf by its loads (no load drives a clock net); never reads the env")
    b.add_argument("--block", action="store_true", help="also emit the marker sites as routing obstructions on the marker layer (off: the hand picks used none)")
    b.add_argument("--default-top", default=DEFAULT_TOP)
    b.add_argument("--drt-log", default=None)
    b.add_argument("--classes", default="two-net", help="comma list of %s (default two-net: the old behaviour)" % ",".join(CLASSES))
    b.add_argument("--prev-marks", default=None, help="the marks of the previous result: a two-net marker still at the same layer+box gets a +30 nm block spot")
    b.add_argument("--margin", type=int, default=0, help="layers added above the ripped nets' own top wire layer (default 0)")
    g = sub.add_parser("gate5", help="GATE-5 after the route: the netdiff changed exactly the ripped nets")
    g.add_argument("netdiff")
    g.add_argument("plan")
    ns = ap.parse_args(argv)
    if ns.cmd == "gate5":
        try:
            r = gate5(json.load(open(ns.netdiff)), json.load(open(ns.plan)))
        except (Gate5Error, ValueError, OSError) as e:
            print("GATE5 INCOMPLETE: %s" % e)
            return 2
        print(json.dumps(r))
        return 0 if r["verdict"] == "PASS" else 1
    marks = json.load(open(ns.marks))
    if ns.cmd == "netinfo":
        json.dump(netinfo_from_odb(ns.odb, marks), open(ns.out, "w"), indent=1)
        return 0
    drt_text = Path(ns.drt_log).read_text(errors="replace") if ns.drt_log else None       # a missing file is an error, never "no fallback"
    if ns.allow_clock and ns.allow_clock_leaf:
        ap.error("--allow-clock (any clock net) and --allow-clock-leaf (leaf nets only) are mutually exclusive: pick one")
    allow_clock = ns.allow_clock or (os.environ.get("ECO_ALLOW_CLOCK") == "1" and not ns.allow_clock_leaf)       # --allow-clock-leaf ignores the env: the leaf rule alone decides
    classes = tuple(c for c in ns.classes.split(",") if c)
    prev = json.load(open(ns.prev_marks)) if ns.prev_marks else None
    p = plan(marks, json.load(open(ns.netinfo)), allow_clock, ns.default_top, ns.block, drt_text, ns.margin, classes, prev, ns.allow_clock_leaf)
    write_outputs(p, ns.outdir)
    if not p["ripped_nets"]:
        print("EOL_RIPSET nothing to rip (%d markers skipped): exit 3" % len(p["skipped"]))
        return 3
    print("EOL_RIPSET rip %d nets from %d markers, skipped %d, ft=%s" % (len(p["ripped_nets"]), sum(1 for r in p["markers"] if r["action"] == "rip"), len(p["skipped"]), p["ft"] or "-"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

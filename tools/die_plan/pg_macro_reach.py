#!/usr/bin/env python3
"""pg_macro_reach: build-time check that every hard-macro (master isBlock) supply pin shape reaches the block PG grid.

PG-AUDIT/EARLYCHK 2026-12-03 (OWNER: unpowered blocks stay uncounted and are rebuilt with power connected; COORD: check at
floorplan / place so a rebuild cannot route unpowered).  pg_macro_reach.tcl dumps geometry from the open ODB right after
pdngen and at the end of detailed place; this file judges it (union-find over special wires, vias, block-terminal boxes and
macro pin boxes; shapes of one LEF PORT are connected inside the macro).

A macro supply pin shape is connected when its component holds a same-net block terminal OR is the net's main grid (the
component with the most special wires and vias; terminals may be published later).  STOP (exit 21) only when at least one
shape is measured unconnected.  Everything else is report-only (exit 0): no macro, unreadable dump (NOT_RUN), macro without
supply pins, supply ITerm without a net whose shapes still touch a grid, islands with their own block terminals, floating
stubs without a macro pin.  This is not the sign-off check (tools/die_plan/pg_connectivity): no std-cell census, no PSM.

  pg_macro_reach.py judge DUMP|- --stage floorplan|place --out DIR
  pg_macro_reach.py patch ORFS_SCRIPTS_DIR KIT_DIR      (disposable container copies of pdn.tcl / detail_place.tcl)
"""
import argparse
import collections
import json
import os
import re
import sys
from pathlib import Path

SCHEMA = "opentallas.pg_macro_reach.v1"
STOP_RC = 21
CELL = 4000                     # spatial hash cell, DBU
FIRST_N = 20
MARK = "OT_PG_MACRO_REACH"
GAP = 50000                     # DBU (50 um): longest stretch of a core's supply strap that may go without a via from above


def parse(lines):
    """dump lines -> (insts {name: (master, n supply mterms)}, nets {net: dict(w, v, t, m)}, nogrid [open iterms])"""
    insts, nogrid, done = {}, [], False
    nets = collections.defaultdict(lambda: dict(w=[], v=[], t=[], m=[]))
    for line in lines:
        p = line.rstrip("\n").split("\t")
        k = p[0]
        if k == "W":
            nets[p[1]]["w"].append((p[2], (int(p[3]), int(p[4]), int(p[5]), int(p[6]))))
        elif k == "V":
            nets[p[1]]["v"].append((p[2], p[3], (int(p[4]), int(p[5]), int(p[6]), int(p[7]))))
        elif k == "T":
            nets[p[1]]["t"].append((p[2], (int(p[3]), int(p[4]), int(p[5]), int(p[6]))))
        elif k == "M":      # M net inst master mterm open port layer x0 y0 x1 y1
            nets[p[1]]["m"].append((p[2], p[3], p[4], p[5] == "1", p[6], p[7], (int(p[8]), int(p[9]), int(p[10]), int(p[11]))))
        elif k == "I":
            insts[p[1]] = (p[2], int(p[3]))
        elif k == "O":      # supply ITerm without a net and no supply net of its type exists
            nogrid.append((p[1], p[2], p[3], int(p[4])))
        elif k == "END":
            done = True
        elif line.strip():
            raise ValueError(f"unknown dump record: {line[:80]!r}")
    if not done:                # a truncated dump must never be judged (it would look unconnected)
        raise ValueError("incomplete dump: no END record")
    return insts, dict(nets), nogrid


def components(net, own=None):
    """-> (root of node i, nodes) ; nodes: wires, vias, terminals, macro pin boxes, each (layers, box)"""
    nodes = [((ly,), b) for ly, b in net["w"]] + [((lo, hi), b) for lo, hi, b in net["v"]]
    nodes += [((ly,), b) for ly, b in net["t"]] + [((m[5],), m[6]) for m in net["m"]]
    par = list(range(len(nodes)))

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i

    grid = {}
    for i, (layers, b) in enumerate(nodes):
        x0, y0, x1, y1 = b
        for ly in layers:
            for cx in range(x0 // CELL, x1 // CELL + 1):
                for cy in range(y0 // CELL, y1 // CELL + 1):
                    cell = grid.get((ly, cx, cy))
                    if cell is None:
                        grid[(ly, cx, cy)] = [i]
                        continue
                    for j in cell:
                        c = nodes[j][1]
                        if x0 <= c[2] and c[0] <= x1 and y0 <= c[3] and c[1] <= y1:
                            a, d = find(i), find(j)
                            if a != d:
                                par[a] = d
                    cell.append(i)
    base = len(nodes) - len(net["m"])
    if own is not None:                         # the roots before shapes of one port are joined
        own.extend(find(i) for i in range(len(nodes)))
    port = {}                                   # one LEF PORT: connected inside the macro
    for k, m in enumerate(net["m"]):
        key = (m[0], m[2], m[4])
        if key in port:
            a, d = find(base + k), find(port[key])
            if a != d:
                par[a] = d
        else:
            port[key] = base + k
    return [find(i) for i in range(len(nodes))]


def strap_gaps(net):
    """(inst, master, layer) -> [stretches longer than GAP, longest] on the core's own highest supply layer, without a via going up.

    A strap inside a core can look connected (one via somewhere) and still be left out by pdngen for hundreds of um (hd_lep0N:
    365 um).  Report only."""
    top, metal = {}, [(m, int(m[5][1:])) for m in net["m"] if re.fullmatch(r"M\d+", m[5])]     # a pin on any other layer is no strap
    for m, n in metal:
        key = (m[0], m[2])
        top[key] = max(top.get(key, 0), n)
    pins = [m for m, n in metal if n == top[(m[0], m[2])] and max(m[6][2] - m[6][0], m[6][3] - m[6][1]) > GAP]
    if not pins:
        return {}
    layers, grid = {m[5] for m in pins}, collections.defaultdict(list)
    for lo, _hi, b in net["v"]:
        if lo in layers:
            grid[(lo, (b[0] + b[2]) // 2 // CELL, (b[1] + b[3]) // 2 // CELL)].append(b)
    out = {}
    for inst, master, _mterm, _open, _port, ly, (x0, y0, x1, y1) in pins:
        tall = y1 - y0 >= x1 - x0
        at = {((b[1] + b[3]) // 2 if tall else (b[0] + b[2]) // 2)
              for cx in range(x0 // CELL - 1, x1 // CELL + 2) for cy in range(y0 // CELL - 1, y1 // CELL + 2)
              for b in grid.get((ly, cx, cy), ()) if b[0] < x1 and x0 < b[2] and b[1] < y1 and y0 < b[3]}
        ends = [y0 if tall else x0] + sorted(at) + [y1 if tall else x1]
        over = [b - a for a, b in zip(ends, ends[1:]) if b - a > GAP]
        if over:
            e = out.setdefault((inst, master, ly), [0, 0])
            e[0] += len(over)
            e[1] = max(e[1], max(over))
    return out


def judge(lines):
    insts, nets, nogrid = parse(lines)
    per = collections.OrderedDict()             # (inst, mterm) -> dict
    netinfo, notes, gaps, port_only = {}, [], [], 0
    for name, net in sorted(nets.items()):
        own = []
        root = components(net, own)
        nw, nv, nt = len(net["w"]), len(net["v"]), len(net["t"])
        grid = collections.Counter(root[:nw + nv])
        main = max(grid, key=lambda r: grid[r]) if grid else None
        term = set(root[nw + nv:nw + nv + nt])
        pins = root[nw + nv + nt:]
        owned = collections.Counter(own[:nw + nv])
        owngrid = max(owned, key=lambda r: owned[r]) if owned else None
        reached = set(own[nw + nv:nw + nv + nt]) | {owngrid}
        port_only += sum(r_port in (term | {main}) and r_own not in reached for r_port, r_own in zip(pins, own[nw + nv + nt:]))
        gaps += [dict(inst=i, master=m, net=name, layer=ly, stretches=n, longest_um=round(longest / 1000, 1))
                 for (i, m, ly), (n, longest) in sorted(strap_gaps(net).items())]
        withpin = set(pins)
        comps = set(root)
        netinfo[name] = dict(special_wires=nw, special_vias=nv, terminal_boxes=nt, macro_pin_shapes=len(net["m"]),
                             components=len(comps),
                             islands_with_own_terminal=len(term - {main}),
                             floating_pieces_without_macro_pin=len(set(grid) - term - withpin - {main}))
        for m, r in zip(net["m"], pins):
            inst, master, mterm, is_open = m[0], m[1], m[2], m[3]
            e = per.setdefault((inst, mterm), dict(inst=inst, master=master, pin=mterm, open=is_open, nets={}))
            c = e["nets"].setdefault(name, [0, 0])
            c[0] += 1
            c[1] += 0 if (r in term or r == main) else 1
    bad = []
    for e in per.values():
        net, (total, unc) = min(e["nets"].items(), key=lambda kv: kv[1][1])   # an open ITerm: its best candidate net
        rec = dict(inst=e["inst"], master=e["master"], pin=e["pin"], net=None if e["open"] else net,
                   pin_shapes=total, unconnected=unc)
        if unc:
            bad.append(rec)
        elif e["open"]:
            notes.append(f"supply ITerm {e['inst']}/{e['pin']} has no net (its shapes touch grid {net}): binding, not reach")
    for inst, master, mterm, n in nogrid:
        if n:
            bad.append(dict(inst=inst, master=master, pin=mterm, net=None, pin_shapes=n, unconnected=n))
    if port_only:
        notes.append(f"{port_only} core supply pin shape(s) count as connected only through another shape of the same LEF port")
    nopg = sorted({m for m, k in insts.values() if not k})
    if nopg:
        notes.append(f"macro master(s) without a supply pin: {', '.join(nopg[:8])}")
    for name, v in netinfo.items():
        if v["islands_with_own_terminal"]:
            notes.append(f"net {name}: {v['islands_with_own_terminal']} island(s) with own block terminals (die must tie them)")
        if v["floating_pieces_without_macro_pin"]:
            notes.append(f"net {name}: {v['floating_pieces_without_macro_pin']} floating grid piece(s) without a macro pin")
    return dict(schema=SCHEMA, verdict="STOP" if bad else "PASS", macros=len(insts),
                macros_unconnected=len({b["inst"] for b in bad}),
                pin_shapes=sum(max(c[0] for c in e["nets"].values()) for e in per.values()) + sum(x[3] for x in nogrid),
                unconnected_pin_shapes=sum(b["unconnected"] for b in bad), unconnected=bad, nets=netinfo, notes=notes,
                port_only_pin_shapes=port_only, strap_gaps=sorted(gaps, key=lambda g: -g["longest_um"]))


def report(res, stage):
    """-> log lines; the first one is the verdict"""
    if res["verdict"] == "NOT_RUN":
        return [f"{MARK} {stage} NOT_RUN (report only): {res['reason']}"]
    if res["verdict"] == "PASS":
        out = [f"{MARK} {stage} PASS: {res['macros']} hard macro(s), {res['pin_shapes']} supply pin shapes connected"]
    else:
        out = [f"{MARK} {stage} STOP: {res['macros_unconnected']} of {res['macros']} hard macro(s) have supply pins NOT connected "
               f"to the block PG grid ({res['unconnected_pin_shapes']}/{res['pin_shapes']} pin shapes); fix the PDN (macro grid / "
               "vias) before placement and routing"]
        out += [f"{MARK}   {b['inst']} ({b['master']}) pin {b['pin']} net {b['net'] or 'NONE'}: {b['unconnected']}/{b['pin_shapes']} "
                "pin shapes unconnected" for b in res["unconnected"][:FIRST_N]]
        if len(res["unconnected"]) > FIRST_N:
            out.append(f"{MARK}   ... {len(res['unconnected']) - FIRST_N} more macro pins in pg_macro_reach_{stage}.json")
    gaps = res["strap_gaps"]
    if gaps:
        out.append(f"{MARK} {stage} WARNING (report only): supply strap over core without via for more than {GAP // 1000} um: "
                   f"{sum(g['stretches'] for g in gaps)} stretch(es) on {len({g['inst'] for g in gaps})} core(s); "
                   f"all in pg_macro_reach_{stage}.json")
        out += [f"{MARK}   WARNING {g['inst']} ({g['master']}) net {g['net']} {g['layer']}: {g['stretches']} stretch(es), longest "
                f"{g['longest_um']} um" for g in gaps[:FIRST_N]]
    return out + [f"{MARK} {stage} NOTE (report only): {n}" for n in res["notes"][:FIRST_N]]


def _independent(lines):
    # For the opt-in trial, an adjacent shape on the same LEF port must
    # not conceal a gap in the parent grid.
    for i, line in enumerate(lines):
        if line.startswith("M\t"):
            fields = line.split("\t")
            fields[6] = str(i)
            line = "\t".join(fields)
        yield line


def run_judge(dump, stage, outdir, gunit=False):
    """Default runs stop on measured opens. Opt-in Gunit also requires a complete check."""
    try:
        if str(dump) == "-":
            res = judge(_independent(sys.stdin) if gunit else sys.stdin)
        else:
            with open(dump) as fh:
                res = judge(_independent(fh) if gunit else fh)
    except Exception as exc:  # noqa: BLE001 - paperwork never blocks: a check that cannot run is report-only
        res = dict(schema=SCHEMA, verdict="NOT_RUN", reason=f"{type(exc).__name__}: {str(exc)[:200]}")
    if gunit:
        res["independent_ports"] = True
        if res["verdict"] == "PASS" and (res["notes"] or
                res["macros"] != 22 or res["pin_shapes"] != 3518 or set(res["nets"]) != {"VDD", "VSS"}
                or any(n["components"] != 1 or not n["terminal_boxes"] or n["macro_pin_shapes"] != 1759
                       for n in res["nets"].values())):
            res.update(verdict="NOT_RUN", reason="incomplete or split Gunit supply grid")
    res["stage"] = stage
    lines = report(res, stage)
    print("\n".join(lines), flush=True)
    try:
        out = Path(outdir)
        rec = out / f"pg_macro_reach_{stage}.json"
        n = 1
        while rec.exists():                     # an earlier verdict is never overwritten
            n += 1
            rec = out / f"pg_macro_reach_{stage}.{n}.json"
        rec.write_text(json.dumps(res, indent=1) + "\n")
        if res["verdict"] == "STOP":
            with open(out / "FAIL_PREFLOOR", "a") as fh:
                fh.write(f"FAIL_PREFLOOR pg_macro_unpowered ({stage}): {lines[0]} ({rec.name})\n")
    except OSError as exc:
        print(f"{MARK} {stage} NOTE (report only): verdict file not written: {exc}")
        if gunit:
            return 1
    if str(dump) == "-":                        # the writer must not get EPIPE after an early parse failure
        for _ in sys.stdin:
            pass
    if gunit and res["verdict"] not in ("PASS", "STOP"):
        return 1
    return STOP_RC if res["verdict"] == "STOP" else 0


# (script, anchor = the stage's own DB write, failed-DB name)
HOOKS = (("pdn.tcl", "2_4_floorplan_pdn", "floorplan"), ("detail_place.tcl", "3_5_place_dp", "place"))


def patch(scripts, kit, required=False):
    """Install immediately before both DB writes. Require exact hooks for the explicit trial."""
    required = required or os.environ.get("OT_GUNIT_BF_PG") == "1"
    out = []
    if required:
        for helper in ("pg_macro_reach.tcl", "pg_macro_reach.py", "pg_gunit.tcl", "pg_gunit.py"):
            path = Path(kit) / helper
            if not path.is_file() or not path.stat().st_size:
                raise ValueError(f"missing Gunit helper {helper}")
        reach = (Path(kit) / "pg_macro_reach.tcl").read_text()
        if "STAGE1-FAST skip OT_PG_MACRO_REACH" in reach or "OT_GUNIT_BF_PG $stage PASS" not in reach:
            raise ValueError("stale or guarded Gunit PG hook")
    for name, db, stage in HOOKS:
        target = Path(scripts) / name
        try:
            text = target.read_text()
            anchor = re.compile(rf"(?m)^[ \t]*orfs_write_db[ \t]+\$::env\(RESULTS_DIR\)/{db}\.odb[ \t]*$")
            if len(anchor.findall(text)) != 1:
                raise ValueError(f"anchor for {db}.odb not found exactly once")
            if required:
                hook = (f"# {MARK} required Gunit {stage}\n"
                        'if {![info exists ::env(OT_GUNIT_BF_PG)] || $::env(OT_GUNIT_BF_PG) ne "1"} '
                        '{error "missing OT_GUNIT_BF_PG from make"}\n'
                        f"source {kit}/pg_macro_reach.tcl\n"
                        f"set ot_pg_result [ot_pg_macro_reach {stage} {kit} $::env(RESULTS_DIR)/{db}-failed.odb]\n"
                        f'if {{$ot_pg_result ne "OT_GUNIT_BF_PG {stage} PASS"}} {{error "missing Gunit PG receipt"}}\n')
            else:
                hook = (f"# {MARK} (tools/die_plan/pg_macro_reach.py)\n"
                        f"if {{[catch {{source {kit}/pg_macro_reach.tcl}} ot_pg_mr_e]}} {{ "
                        f"if {{[info exists ::env(OT_GUNIT_BF_PG)] && $::env(OT_GUNIT_BF_PG) eq \"1\"}} "
                        f"{{error $ot_pg_mr_e}}; puts \"{MARK} {stage} NOT_RUN (report only): $ot_pg_mr_e\" }} "
                        f"else {{ ot_pg_macro_reach {stage} {kit} $::env(RESULTS_DIR)/{db}-failed.odb }}\n")
            if MARK in text:
                if required and (text.count(MARK) != 1 or not text[:anchor.search(text).start()].endswith(hook)):
                    raise ValueError("stale or misplaced Gunit hook")
                out.append(f"{name}: already patched")
                continue
            updated = anchor.sub(lambda match: hook + match.group(0), text, count=1)
            target.write_text(updated)
            if target.read_text() != updated:
                raise ValueError("hook readback mismatch")
            out.append(f"{name}: patched")
        except (OSError, ValueError) as exc:
            if required:
                raise ValueError(f"{name}: {exc}") from exc
            out.append(f"{name}: NOT_RUN (report only): {exc}")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("judge")
    j.add_argument("dump")
    j.add_argument("--gunit", action="store_true")
    j.add_argument("--stage", required=True)
    j.add_argument("--out", required=True)
    p = sub.add_parser("patch")
    p.add_argument("scripts")
    p.add_argument("kit")
    p.add_argument("--require-gunit", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "judge":
        return run_judge(a.dump, a.stage, a.out, a.gunit)
    try:
        installed = patch(a.scripts, a.kit, a.require_gunit)
    except (ValueError, OSError) as exc:
        print(f"OT_GUNIT_BF_PG installation failed: {exc}", file=sys.stderr)
        return 1
    for line in installed:
        if "already patched" not in line:
            print(f"{MARK} hook {line}", flush=True)
    if a.require_gunit:
        print("OT_GUNIT_BF_PG installed floorplan place")
    return 0


if __name__ == "__main__":
    sys.exit(main())

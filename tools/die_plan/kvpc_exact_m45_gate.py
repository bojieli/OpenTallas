#!/usr/bin/env python3
"""kvpc_exact_m45_gate: REAL-DATA gate for kvpc_exact_m45.py's v4 own-wire rule, run on the signed core before any merge
(COORD 12-17, after #162 passed its unit tests and still opened foreign / PG metal on the real pcc and pcf views).

Unit tests use pins that are real metal; the published kvpc pin shapes also carry abstract stubs and false ports that are not
(pcc ft_ck_i_1, pcf ck[0]).  Only the real views show what a rule does to them, so this gate regenerates a view from its real
inputs twice -- without the v4 cut (the reference, = the published 1125c form) and with it -- and judges EVERY removed piece
against the signed core's own metal.

  1. dump the core's real M4/M5 metal (inside the ORFS image, read-only):
       docker run --rm -v <odb dir>:/d:ro -v <out dir>:/o -e ODB=/d/6_final.odb -e OUT=/o/shapes.tsv <image> \\
         /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /o/kvpc_exact_m45_gate.py
     (copy this file into <out dir> first; with $ODB set it dumps and exits)
  2. judge:
       python3 -I kvpc_exact_m45_gate.py check --base <1119 view>.lef --detail <exact_b0>.lef --shapes shapes.tsv \\
         [--expect-before-sha <published LEF sha256>] [--out gate.json]
  exit 0 = PASS, 1 = FAIL (any FOREIGN, PG-CUT, NO-PIN-UNEXPLAINED or ADDED piece, or check_ok false), 2 = could not run.

Classes of a removed region (before minus after, touching pieces merged):
  HALO-OWN             metal inside it belongs only to a signal pin within 50 nm (the pin's own wire core: accepted trade-off)
  HALO-EMPTY           no metal inside it and a signal pin within 50 nm (pure grow halo)
  SLIVER-RESIDUE       no pin within 50 nm, no metal inside, no metal-grown-by-grow inside, and its narrow side <= --sliver-max-um
                       (default 0.024 = min width): a fix_slivers regrow of the reference that lay outside the grow of every
                       real shape (pcc M4: 22 such pieces, 3-18 nm, x ~6.3-6.7)
  FOREIGN              metal of a net that is not a nearby signal pin's            -> FAIL
  PG-CUT               supply metal (--pg-nets, default VDD,VSS)                    -> FAIL
  NO-PIN-UNEXPLAINED   anything else without a nearby pin                           -> FAIL
ADDED (after minus before) must be empty -> FAIL otherwise.

First recorded run (12-17, intel3 KV-PV-REBUILD/pcc_regen; signed ODBs pcc c303603e63ad / pcf bd980c620872, base = 1119 views,
reference = byte-identical to the published 1125c LEFs pcc 5dda73a74b7f / pcf cfdba87cc9bd):
  pcc PASS  M4 HALO-OWN 1923, HALO-EMPTY 21, SLIVER-RESIDUE 22; M5 HALO-OWN 2030, HALO-EMPTY 18; ADDED 0
  pcf PASS  M4 HALO-OWN 298; M5 HALO-OWN 332, HALO-EMPTY 3; ADDED 0
  negative control, contact-is-own rule of #162: pcc FAIL (M5 FOREIGN 9, PG-CUT 1, NO-PIN-UNEXPLAINED 4),
  pcf FAIL (M5 FOREIGN 4, PG-CUT 2)
"""
import argparse
import collections
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path


def dump(odb_path, out_path, layers=("M4", "M5")):
    """inside openroad -python: every M4/M5 wire, special-wire and block-pin shape -> TSV kind net layer x0 y0 x1 y1 (dbu)"""
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, odb_path)
    blk = db.getChip().getBlock()
    n = 0
    path, pshape, itr = odb.dbWirePath(), odb.dbWirePathShape(), odb.dbWirePathItr()
    with open(out_path, "w") as out:
        for net in blk.getNets():
            nm = net.getName()
            w = net.getWire()
            if w:
                itr.begin(w)
                while itr.getNextPath(path):
                    while itr.getNextShape(pshape):
                        sh = pshape.shape
                        ly = sh.getTechLayer()
                        if sh.isVia() or ly is None or ly.getName() not in layers:
                            continue
                        out.write(f"WIRE\t{nm}\t{ly.getName()}\t{sh.xMin()}\t{sh.yMin()}\t{sh.xMax()}\t{sh.yMax()}\n")
                        n += 1
            for sw in net.getSWires():
                for b in sw.getWires():
                    ly = b.getTechLayer()
                    if b.isVia() or ly is None or ly.getName() not in layers:
                        continue
                    out.write(f"SWIRE\t{nm}\t{ly.getName()}\t{b.xMin()}\t{b.yMin()}\t{b.xMax()}\t{b.yMax()}\n")
                    n += 1
        for bt in blk.getBTerms():
            for bp in bt.getBPins():
                for b in bp.getBoxes():
                    ly = b.getTechLayer()
                    if ly is None or ly.getName() not in layers:
                        continue
                    nm = bt.getNet().getName() if bt.getNet() else bt.getName()
                    out.write(f"BPIN\t{nm}\t{ly.getName()}\t{b.xMin()}\t{b.yMin()}\t{b.xMax()}\t{b.yMax()}\n")
                    n += 1
    print("KVPC_GATE DUMP shapes", n, "dbu", blk.getDbUnitsPerMicron())


def _inter(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _regions(K, rects):
    ix = K.RectIndex(rects)
    seen, comps = set(), []
    for i in range(len(rects)):
        if i in seen:
            continue
        stack, comp = [i], []
        seen.add(i)
        while stack:
            j = stack.pop()
            comp.append(rects[j])
            r = rects[j]
            for k in ix.near(r):
                q = rects[k]
                if k not in seen and q[0] <= r[2] and r[0] <= q[2] and q[1] <= r[3] and r[1] <= q[3]:
                    seen.add(k)
                    stack.append(k)
        comps.append(comp)
    return comps


def judge(K, before_lef, after_lef, shapes, dbu=1000, grow_nm=48, sliver_max_nm=24, pg=("VDD", "VSS"), layers=("M4", "M5")):
    """-> dict(counts {layer: {class: n}}, examples, added, verdict)"""
    scale = 1000.0 / dbu
    ob = K._parse(Path(before_lef).read_text())[2]
    oa = K._parse(Path(after_lef).read_text())[2]
    metal, pins = collections.defaultdict(list), collections.defaultdict(list)
    for ln in open(shapes):
        kind, net, lay, *xy = ln.rstrip("\n").split("\t")
        r = tuple(int(round(int(v) * scale)) for v in xy)
        metal[lay].append((r, net))
        if kind == "BPIN" and net not in pg:
            pins[lay].append((r, net))
    counts, examples, added = {}, collections.defaultdict(list), {}
    for L in layers:
        B, A = ob.get(L, []), oa.get(L, [])
        added[L] = len(K.union_minus(A, B))
        mix = K.RectIndex([m[0] for m in metal[L]])
        pix = K.RectIndex([p[0] for p in pins[L]])
        c = collections.Counter()
        for comp in _regions(K, K.union_minus(B, A)):
            bb = (min(r[0] for r in comp), min(r[1] for r in comp), max(r[2] for r in comp), max(r[3] for r in comp))
            box50 = (bb[0] - 50, bb[1] - 50, bb[2] + 50, bb[3] + 50)
            near = {pins[L][k][1] for k in pix.near(box50) if _inter(pins[L][k][0], box50)}
            nets, grown_hit = set(), False
            for r in comp:
                rg = (r[0] - grow_nm, r[1] - grow_nm, r[2] + grow_nm, r[3] + grow_nm)
                for k in mix.near(rg):
                    m, net = metal[L][k]
                    if _inter(m, r):
                        nets.add(net)
                    if _inter((m[0] - grow_nm, m[1] - grow_nm, m[2] + grow_nm, m[3] + grow_nm), r):
                        grown_hit = True
            narrow = min(min(r[2] - r[0], r[3] - r[1]) for r in comp) if len(comp) == 1 else min(bb[2] - bb[0], bb[3] - bb[1])
            if nets & set(pg):
                cls = "PG-CUT"
            elif nets and not nets <= near:
                cls = "FOREIGN"
            elif near:
                cls = "HALO-OWN" if nets else "HALO-EMPTY"
            elif not nets and not grown_hit and narrow <= sliver_max_nm:
                cls = "SLIVER-RESIDUE"
            else:
                cls = "NO-PIN-UNEXPLAINED"
            c[cls] += 1
            if len(examples[(L, cls)]) < (20 if cls in ("FOREIGN", "PG-CUT", "NO-PIN-UNEXPLAINED") else 3):
                examples[(L, cls)].append(dict(bbox_um=[round(v / 1000, 3) for v in bb], pins=sorted(near)[:3],
                                               metal_nets=sorted(nets)[:4]))
        counts[L] = dict(sorted(c.items()))
    bad = sum(counts[L].get(k, 0) for L in layers for k in ("FOREIGN", "PG-CUT", "NO-PIN-UNEXPLAINED")) + sum(added.values())
    return dict(counts=counts, added=added, examples={f"{k[0]} {k[1]}": v for k, v in examples.items()},
                verdict="PASS" if bad == 0 else "FAIL")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check(a):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import kvpc_exact_m45 as K
    with tempfile.TemporaryDirectory(dir=a.work) as d:
        before, after = Path(d) / "before.lef", Path(d) / "after.lef"
        rb = K.run(a.base, a.detail, before, Path(d) / "rb.json", own_cut=False)
        ra = K.run(a.base, a.detail, after, Path(d) / "ra.json", own_cut=True)
        rec = json.loads((Path(d) / "ra.json").read_text())
        res = judge(K, before, after, a.shapes, a.dbu, int(round(rec["grow_merge"]["grow_um"] * 1000)),
                    int(round(a.sliver_max_um * 1000)), tuple(a.pg_nets.split(",")))
        res.update(tool=dict(kvpc_exact_m45=_sha(K.__file__), gate=_sha(__file__)),
                   inputs=dict(base=_sha(a.base), detail=_sha(a.detail), shapes=_sha(a.shapes)),
                   before_sha256=_sha(before), after_sha256=_sha(after), check_rc=dict(before=rb, after=ra),
                   own_wire_rects={L: rec["grow_merge"]["stats"][L].get("own_wire_rects") for L in ("M4", "M5")})
        if a.expect_before_sha and res["before_sha256"] != a.expect_before_sha:
            res["verdict"] = "FAIL"
            res["before_mismatch"] = f"reference {res['before_sha256'][:16]} != expected {a.expect_before_sha[:16]}"
        if rb != 0 or ra != 0:
            res["verdict"] = "FAIL"
        if a.after_out:
            Path(a.after_out).write_bytes(after.read_bytes())
    txt = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(txt + "\n")
    print(f"KVPC_GATE {res['verdict']} before {res['before_sha256'][:16]} after {res['after_sha256'][:16]} "
          f"counts {json.dumps(res['counts'])} added {json.dumps(res['added'])} check_rc {json.dumps(res['check_rc'])}")
    for k, v in res["examples"].items():
        if any(c in k for c in ("FOREIGN", "PG-CUT", "UNEXPLAINED")):
            for e in v:
                print(f"  {k}: {e}")
    return 0 if res["verdict"] == "PASS" else 1


def main(argv=None):
    if os.environ.get("ODB") and os.environ.get("OUT") and not (argv or sys.argv[1:]):
        dump(os.environ["ODB"], os.environ["OUT"])
        return 0
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--base", required=True)
    c.add_argument("--detail", required=True)
    c.add_argument("--shapes", required=True)
    c.add_argument("--dbu", type=int, default=1000)
    c.add_argument("--sliver-max-um", type=float, default=0.024)
    c.add_argument("--pg-nets", default="VDD,VSS")
    c.add_argument("--expect-before-sha", default="")
    c.add_argument("--work", default=None)
    c.add_argument("--out")
    c.add_argument("--after-out", help="keep the regenerated LEF here (a NEW view dir; never a published view)")
    a = ap.parse_args(argv)
    try:
        return check(a)
    except Exception as exc:  # noqa: BLE001 - a gate that could not run is never a pass
        print(f"KVPC_GATE NOT-RUN {type(exc).__name__}: {exc}")
        return 2


if __name__ == "__main__":
    rc = main()
    sys.stdout.flush()
    os._exit(rc)

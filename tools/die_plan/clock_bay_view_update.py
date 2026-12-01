#!/usr/bin/env python3
"""clock_bay_view_update.py -- the die-clock view update of ONE built block type, privately (DIE-INTEG CLKBAY).  Tooling only:
it reads the signed database and writes into a NEW output directory; applying a result to a record is a separate decision.

  clock_bay_view_update.py apply --odb 6_final.odb --type T --map T.json.gz --plan PLAN.json --tree TREE.json --out NEW
                                 [--lef T.lef] [--image IMG]
  clock_bay_view_update.py drc --dir NEW [--end-iter 3] [--control-iter 2] [--threads 16]
  clock_bay_view_update.py addendum --dir NEW

THE MODEL (why a type master keeps holes).  One type has one layout for all its instances, but each instance needs die clock
cells at different bays.  So the MASTER is the signed block with the filler / decap removed over the UNION of the bays any
instance uses (the parts of a removed filler outside the bays are re-filled in the master), and the DIE ASSEMBLY places, per
instance, the clock cells on its bays and filler cells over the rest of the union (assembly_fill.json.gz).  The assembled
layout then has no empty site, and only filler cells differ from the signed block.  Logic instances, ports, signal / clock /
PG routing are unchanged (checked by fingerprint).

apply   union = the tree's cells inside any instance of T, in type frame; every cell must be a free bay of the map and the map
        must come from this database (sha).  Writes updated.odb / updated.def, abstract/<lef> with the bays opened on M1-M8,
        assembly_fill.json.gz, drc_points/*.json (the union split into sets without overlap), m8.json, apply.json.
drc     two kinds.  CHECK-ONLY (drt::check_drc, nothing is repaired) on the signed database and on updated.odb: the filler
        edit itself must add no violation.  BAY sessions: one detail-route session per drc_points set on a copy of updated.odb
        with a real clock cell on EVERY bay of the set, its pins routed to free M8 landings (clock_bay_proof.py), after a
        control session on the signed database.  A bay session is clean only with no violation naming a die net AND no block net
        rewired (a repair that moves block wires changes timing: a repair session is never a way to pass a signed view).
addendum  addendum.json: what changed, sha256 before / after, the DRC result.  The signed record is not touched.
"""
import argparse
import collections
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clock_free_bays as B

BW, BH, SITE = B.BODY_W, B.BODY_H, B.SITE
SCHEMA = "ot_clock_bay_view_update/1"


# ------------------------------------------------------------------ pure geometry (unit-tested)
def merge(spans):
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def subtract(span, holes):
    """[a, b) minus merged [hole) intervals"""
    a, b = span
    out = []
    for h0, h1 in holes:
        if h1 <= a or h0 >= b:
            continue
        if h0 > a:
            out.append((a, h0))
        a = max(a, h1)
    if a < b:
        out.append((a, b))
    return out


def tile(x0, x1, fillers):
    """exact greedy tiling of [x0, x1) with fillers [(width_nm, master)], widest first; the narrowest must be one site"""
    out, x = [], x0
    for w, m in sorted(fillers, reverse=True):
        while x + w <= x1:
            out.append((x, m))
            x += w
    if x != x1:
        raise ValueError(f"gap [{x0}, {x1}) cannot be tiled by {sorted(w for w, _ in fillers)}")
    return out


def row_windows(cells):
    """{row y: merged [x0, x1)} of bay bodies [(x, y)]"""
    by = collections.defaultdict(list)
    for x, y in cells:
        by[y].append((x, x + BW))
    return {y: merge(v) for y, v in by.items()}


def assembly_fill(union, per_instance, fillers):
    """{instance: [[x, y, master]]}: the union windows minus the instance's own clock cells, tiled"""
    win = row_windows(union)
    out = {}
    for inst, cells in per_instance.items():
        own = row_windows(cells)
        rows = []
        for y, spans in sorted(win.items()):
            for span in spans:
                for a, b in subtract(span, own.get(y, [])):
                    rows += [[x, y, m] for x, m in tile(a, b, fillers)]
        out[inst] = rows
    return out


def disjoint_sets(points):
    """split bay positions into sets without overlapping bodies (greedy, left to right per row)"""
    sets = []                                              # each {y: last occupied x1}
    for x, y in sorted(points, key=lambda p: (p[1], p[0])):
        for s in sets:
            if s[0].get(y, -1) <= x:
                s[0][y] = x + BW
                s[1].append([x, y])
                break
        else:
            sets.append(({y: x + BW}, [[x, y]]))
    return [s[1] for s in sets]


def union_cells(P, tree, tname, bay_map):
    """-> (sorted union [(x, y)] type frame nm, {instance: [(x, y)]}); raises on a cell that is not a free bay"""
    import clock_bay_legal as L
    parts = L.Parts(P)
    per = collections.defaultdict(list)
    bad = []
    for cell, (x, y) in tree["sites"].items():
        n = parts.at(x, y)
        if n is None or P.parts[n]["type"] != tname:
            continue
        u, v = parts.to_type_ll(n, x, y)
        u, v = round(u * 1000), round(v * 1000)
        orient = "FS" if parts.flipped_y(n) else "N"
        row = bay_map.rows.get(v)
        if not bay_map.free(u, v) or row is None or row[0] != orient:
            bad.append((cell, n, u, v))
        per[n].append((u, v))
    if bad:
        raise SystemExit(f"{tname}: {len(bad)} die clock cells are not on a free, rail-matching bay of the map (build the tree "
                         f"with --bay-maps holding this map); first {bad[:5]}")
    for n, cells in per.items():
        s = sorted(cells, key=lambda p: (p[1], p[0]))
        for (a, ya), (b, yb) in zip(s, s[1:]):
            if ya == yb and b < a + BW:
                raise SystemExit(f"{tname}: instance {n} has overlapping clock cells at {(a, ya)} / {(b, yb)}")
    return sorted({c for v in per.values() for c in v}), dict(per)


def m8_signal(def_path):
    """block M8 signal geometry [[x0, y0, x1, y1]] (nm) of a DEF's NETS section (die landing avoidance)"""
    sec, out = False, []
    for ln in B.open_text(def_path):
        s = ln.strip()
        if s.startswith("NETS "):
            sec = True
            continue
        if s.startswith("END NETS"):
            break
        if not sec or not (s.startswith("NEW ") or s.startswith("+ ROUTED") or s.startswith("+ FIXED")):
            continue
        q = s.split(None, 3)[2:] if s.startswith("+") else s[4:].split(None, 1)
        layer, rest = q[0], q[1] if len(q) > 1 else ""
        via = re.search(r"\b(VIA78|VIA89|via[78]_\S+|VIA7\S*|VIA8\S*)", rest)
        if layer != "M8" and not via:
            continue
        last = None
        for a, c in re.findall(r"\(\s*(-?\d+|\*)\s+(-?\d+|\*)(?:\s+-?\d+)?\s*\)", rest.split("RECT")[0]):
            x = last[0] if a == "*" else int(a)
            y = last[1] if c == "*" else int(c)
            if layer == "M8" and last and (x, y) != last:
                out.append([min(x, last[0]) - 20, min(y, last[1]) - 20, max(x, last[0]) + 20, max(y, last[1]) + 20])
            last = (x, y)
        if last and via:
            out.append([last[0] - 25, last[1] - 25, last[0] + 25, last[1] + 25])
        elif last and layer == "M8" and "RECT" in rest:
            out.append([last[0] - 40, last[1] - 20, last[0] + 40, last[1] + 20])
    return out


# ------------------------------------------------------------------ inside OpenROAD
def in_openroad():
    import struct
    import odb
    from openroad import Design, Tech
    out = os.environ["OT_VU_OUT"]
    req = json.load(open(f"{out}/union.json"))
    t = Tech()
    d = Design(t)
    d.readDb(os.environ["OT_ODB"])
    block = d.getBlock()
    db = block.getDb()
    PG = ("POWER", "GROUND")

    def fingerprint():
        h = hashlib.sha256()
        n_i = n_n = 0
        for i in sorted(block.getInsts(), key=lambda i: i.getName()):
            if not i.getMaster().getName().startswith(B.FILLER):
                h.update(repr((i.getName(), i.getMaster().getName(), tuple(i.getOrigin()), str(i.getOrient()))).encode())
                n_i += 1
        for n in sorted(block.getNets(), key=lambda n: n.getName()):
            if str(n.getSigType()) in PG:
                continue
            w = n.getWire()
            h.update(repr((n.getName(), sorted((x.getInst().getName(), x.getMTerm().getName()) for x in n.getITerms()),
                           sorted(x.getName() for x in n.getBTerms()))).encode())
            if w is not None:
                for k in range(w.length()):
                    op = w.getOpcode(k)
                    op = ord(op) if isinstance(op, (str, bytes)) else int(op)
                    h.update(struct.pack("<II", op & 255, int(w.getData(k)) & 0xffffffff))
            n_n += 1
        return dict(sha256=h.hexdigest(), nonfiller_instances=n_i, signal_nets=n_n, block_obstructions=len(list(block.getObstructions())))
    before = fingerprint()
    win = {int(y): v for y, v in req["windows"].items()}
    victims = []
    for i in block.getInsts():
        bb = i.getBBox()
        spans = win.get(bb.yMin())
        if spans and any(bb.xMin() < b and bb.xMax() > a for a, b in spans):
            name = i.getMaster().getName()
            if not name.startswith(B.FILLER):
                raise SystemExit(f"non-filler {i.getName()} ({name}) under a bay: the map is not of this database")
            victims.append(i)
    # rows crossing a window from below (taller cells) cannot exist among fillers / std cells: all are one row high
    widths = {}
    for lib in db.getLibs():
        for m in lib.getMasters():
            n = m.getName()
            if n.startswith(B.FILLER) and m.getHeight() == BH:
                widths[n] = m.getWidth()
    used = collections.Counter(i.getMaster().getName() for i in victims)
    # fillers of the block's own VT flavour only: the ones it already instantiates
    flavour = {n.rsplit("_ASAP7_75t_", 1)[-1] for n in used}
    fillers = [(w, n) for n, w in widths.items() if n.rsplit("_ASAP7_75t_", 1)[-1] in flavour]
    refill = []
    for i in victims:
        bb = i.getBBox()
        for a, b in subtract((bb.xMin(), bb.xMax()), win[bb.yMin()]):
            refill.append((a, b, bb.yMin(), str(i.getOrient()), i.getMaster().getName().rsplit("_ASAP7_75t_", 1)[-1]))
        odb.dbInst.destroy(i)
    vdd, vss = block.findNet("VDD"), block.findNet("VSS")
    added = collections.Counter()
    k = 0
    for a, b, y, orient, vt in refill:
        for x, m in tile(a, b, [(w, n) for w, n in fillers if n.endswith(vt)]):
            inst = odb.dbInst_create(block, db.findMaster(m), f"ot_vu_fill_{k}")
            k += 1
            inst.setOrient(orient)
            inst.setLocation(x, y)
            inst.setPlacementStatus("PLACED")
            for pin, net in (("VDD", vdd), ("VSS", vss)):
                it = inst.findITerm(pin)
                if it is not None and net is not None:
                    it.connect(net)
            added[m] += 1
    # no instance may overlap a window now
    for i in block.getInsts():
        bb = i.getBBox()
        spans = win.get(bb.yMin())
        if spans and any(bb.xMin() < b and bb.xMax() > a for a, b in spans):
            raise SystemExit(f"{i.getName()} still under a bay")
    after = fingerprint()
    json.dump(dict(before=before, after=after, unchanged=before == after, filler_removed=sum(used.values()), removed_by_master=used,
                   filler_added=sum(added.values()), added_by_master=added, fillers=fillers), open(f"{out}/openroad.json", "w"), indent=1)
    d.writeDb(f"{out}/updated.odb")
    d.evalTclString(f"write_def {out}/updated.def")
    if before != after:
        raise SystemExit("logic instances / routing changed: refused")
    print("OT_VU_DONE", flush=True)


# ------------------------------------------------------------------ host side
def docker(mounts, env, script, log, image, mem=None):
    cmd = ["docker", "run", "--rm", "--user", f"{os.getuid()}:{os.getgid()}"] + (["--memory", f"{mem}g"] if mem else [])
    for a, b in mounts:
        cmd += ["-v", f"{a}:{b}"]
    for k, v in env.items():
        cmd += ["-e", f"{k}={v}"]
    cmd += [image, B.OPENROAD, "-python", "-no_splash", "-exit", script]
    with open(log, "w") as fh:
        return subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT).returncode


def apply(a):
    import schema as S
    import abstract_cutout as AC
    out = Path(a.out).resolve()
    odb = Path(a.odb).resolve()
    if out.exists() or odb.parent == out or odb.parent in out.parents:
        raise SystemExit(f"--out {out}: must be a new directory outside the database's own directory")
    bm = B.BayMap(B.load_json(a.map), a.map)
    sha = B.sha256_file(odb)
    if bm.type != a.type or (bm.d.get("source") or {}).get("sha256") != sha:
        raise SystemExit(f"{a.map}: not the map of {a.type} from this database (map source sha "
                         f"{(bm.d.get('source') or {}).get('sha256')}, database {sha})")
    P = S.Plan(S.load(a.plan), Path(a.plan))
    tree = json.loads(Path(a.tree).read_text())
    union, per = union_cells(P, tree, a.type, bm)
    if not union:
        raise SystemExit(f"{a.type}: the tree places no clock cell on this type: no view update needed")
    out.mkdir(parents=True)
    (out / "union.json").write_text(json.dumps(dict(windows=row_windows(union))) + "\n")
    tool = out / "tool"
    tool.mkdir()
    for f in ("clock_bay_view_update.py", "clock_free_bays.py", "clock_bay_proof.py"):
        (tool / f).write_bytes((HERE / f).read_bytes())
    rc = docker([(out, "/o"), (odb.parent, "/db:ro")], dict(OT_VU="1", OT_VU_OUT="/o", OT_ODB=f"/db/{odb.name}"),
                "/o/tool/clock_bay_view_update.py", out / "openroad.log", a.image)
    if rc or "OT_VU_DONE" not in (out / "openroad.log").read_text():
        raise SystemExit(f"OpenROAD step failed (rc {rc}): see {out / 'openroad.log'}")
    got = json.loads((out / "openroad.json").read_text())
    fillers = [tuple(x) for x in got["fillers"]]
    # one filler flavour per window: the block's most used one
    base_vt = collections.Counter({m.rsplit("_ASAP7_75t_", 1)[-1]: n for m, n in got["removed_by_master"].items()}).most_common(1)[0][0]
    fill = assembly_fill(union, per, [(w, m) for w, m in fillers if m.endswith(base_vt)])
    B.write_json(out / "assembly_fill.json.gz", dict(schema="ot_clock_bay_assembly_fill/1", type=a.type, frame="type, nm; row orientation of the map",
                 instances={n: dict(clock_cells=per[n], fill=fill[n]) for n in sorted(per)}))
    sets = disjoint_sets(union)
    (out / "drc_points").mkdir()
    for k, s in enumerate(sets):
        (out / "drc_points" / f"set{k}.json").write_text(json.dumps(dict(points=s)) + "\n")
    B.write_json(out / "bay_map.json.gz", bm.d)
    (out / "m8.json").write_text(json.dumps(dict(sig=m8_signal(out / "updated.def"))) + "\n")
    lef = None
    if a.lef:
        wins = [(x0 / 1000, y / 1000, x1 / 1000, (y + BH) / 1000) for y, v in row_windows(union).items() for x0, x1 in v]
        txt, st = AC.cut_lef_text(Path(a.lef).read_text(), wins, layers=tuple(f"M{i}" for i in range(1, 9)))
        (out / "abstract").mkdir()
        f = out / "abstract" / Path(a.lef).name
        f.write_text(txt)
        lef = dict(source=str(Path(a.lef).resolve()), source_sha256=B.sha256_file(a.lef), updated=str(f), updated_sha256=B.sha256_file(f), **st)
    rec = dict(schema=SCHEMA, step="apply", type=a.type, odb=str(odb), odb_sha256=sha, map=str(a.map), map_sha256=B.sha256_file(a.map),
               plan_sha256=B.sha256_file(a.plan), tree=str(a.tree), tree_sha256=B.sha256_file(a.tree), instances=len(per),
               cells_all_instances=sum(len(v) for v in per.values()), union_bays=len(union), drc_sets=[len(s) for s in sets],
               assembly_fill_cells=sum(len(v) for v in fill.values()), openroad=got, abstract=lef,
               updated_odb_sha256=B.sha256_file(out / "updated.odb"), updated_def_sha256=B.sha256_file(out / "updated.def"),
               tool_sha256=B.sha256_file(__file__), image=a.image)
    (out / "apply.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: rec[k] for k in ("type", "instances", "cells_all_instances", "union_bays", "drc_sets", "assembly_fill_cells")}
                     | dict(filler_removed=got["filler_removed"], filler_added=got["filler_added"], logic_unchanged=got["unchanged"])))
    return 0


def check_only(out, name, dbdir, dbname, image, threads, mem=None):
    """drt::check_drc of a database: -> {drc_total, drc_by_type}; no route, no repair"""
    run = out / "drc" / name
    if not (run / "result.json").is_file():
        run.mkdir(parents=True, exist_ok=True)
        (run / "check.tcl").write_text(f"read_db /db/{dbname}\nset_thread_count {threads}\nset_routing_layers -signal M2-M8\n"
                                       f"drt::check_drc -output_file /o/drc/{name}/drc.rpt\nputs OT_CHECK_DONE\n")
        cmd = ["docker", "run", "--rm", "--user", f"{os.getuid()}:{os.getgid()}"] + (["--memory", f"{mem}g"] if mem else []) + \
              ["-v", f"{out}:/o", "-v", f"{dbdir}:/db:ro", image, B.OPENROAD, "-no_splash", "-exit", f"/o/drc/{name}/check.tcl"]
        with open(run / "proof.log", "w") as fh:
            subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT)
        if "OT_CHECK_DONE" not in (run / "proof.log").read_text():
            return
        txt = (run / "drc.rpt").read_text() if (run / "drc.rpt").is_file() else ""
        types = collections.Counter(b.split("\n", 1)[0].strip() for b in txt.split("violation type:")[1:])
        (run / "result.json").write_text(json.dumps(dict(check_only=True, drc_total=sum(types.values()), drc_by_type=types)) + "\n")


def drc(a):
    out = Path(a.dir).resolve()
    rec = json.loads((out / "apply.json").read_text())
    odb = Path(rec["odb"])
    check_only(out, "check_signed", odb.parent, odb.name, rec["image"], a.threads, a.mem)
    check_only(out, "check_updated", out, "updated.odb", rec["image"], a.threads, a.mem)
    sessions = [("control", odb.parent, odb.name, None, a.control_iter)]
    sessions += [(p.stem, out, "updated.odb", p, a.end_iter) for p in sorted((out / "drc_points").glob("*.json"))]
    for name, dbdir, dbname, pts, it in sessions:
        run = out / "drc" / name
        if (run / "result.json").is_file():
            continue
        run.mkdir(parents=True, exist_ok=True)
        env = dict(OT_ODB=f"/db/{dbname}", OT_OUT=f"/o/drc/{name}", OT_THREADS=str(a.threads), OT_END_ITER=str(it))
        if pts is None:
            env["OT_CONTROL"] = "1"
        else:
            env.update(OT_MAP="/o/bay_map.json.gz", OT_POINTS=f"/o/drc_points/{pts.name}", OT_M8="/o/m8.json", OT_EXACT="1")
        docker([(out, "/o"), (dbdir, "/db:ro")], env, "/o/tool/clock_bay_proof.py", run / "proof.log", rec["image"], a.mem)
    return addendum(a)


def addendum(a):
    out = Path(a.dir).resolve()
    rec = json.loads((out / "apply.json").read_text())
    res = {p.parent.name: json.loads(p.read_text()) for p in sorted(out.glob("drc/*/result.json"))}
    want = ["check_signed", "check_updated", "control"] + [f"set{k}" for k in range(len(rec["drc_sets"]))]
    missing = [n for n in want if n not in res]
    base = res.get("control", {}).get("drc_total")
    cs, cu = (res.get(n, {}).get("drc_total") for n in ("check_signed", "check_updated"))
    sets = {n: dict(cells=r.get("cells"), drc_total=r.get("drc_total"), naming_die_nets=r.get("drc_naming_die_nets"),
                    beyond_control=None if base is None else r.get("drc_total") - base,
                    block_nets_changed=r.get("original_nets_changed"), unrouted=len(r.get("unrouted") or []))
            for n, r in res.items() if n.startswith("set")}
    why = []
    if cs is not None and cu is not None and cu > cs:
        why.append(f"the filler edit adds {cu - cs} check-only violations")
    for n, v in sets.items():
        if v["naming_die_nets"] or v["unrouted"] or (v["beyond_control"] or 0) > 0:
            why.append(f"{n}: {v['naming_die_nets']} violations naming die nets, {v['unrouted']} unrouted, "
                       f"{v['beyond_control']} beyond the control")
        if v["block_nets_changed"]:
            why.append(f"{n}: the route session rewired {v['block_nets_changed']} block nets")
    verdict = "VIOLATIONS" if why else ("INCOMPLETE" if missing else "CLEAN")
    add = dict(schema=SCHEMA, step="addendum", type=rec["type"], signed_odb=rec["odb"], sha_before=dict(odb=rec["odb_sha256"]),
               sha_after=dict(odb=rec["updated_odb_sha256"], def_=rec["updated_def_sha256"],
                              lef=(rec.get("abstract") or {}).get("updated_sha256")),
               changed=dict(filler_removed=rec["openroad"]["filler_removed"], filler_added=rec["openroad"]["filler_added"],
                            union_bays=rec["union_bays"], logic_and_routing_unchanged=rec["openroad"]["unchanged"],
                            abstract_cut=rec.get("abstract") is not None),
               die=dict(plan_sha256=rec["plan_sha256"], tree_sha256=rec["tree_sha256"], instances=rec["instances"],
                        cells=rec["cells_all_instances"], assembly_fill="assembly_fill.json.gz"),
               drc=dict(check_only=dict(signed=cs, updated=cu), control_total=base, sessions=sets, missing=missing, why=why),
               verdict=verdict,
               not_covered=["KLayout deck on the assembled layout", "IR drop with die buffers on block rails", "coupling timing"],
               applied_to_record=False)
    (out / "addendum.json").write_text(json.dumps(add, indent=1) + "\n")
    print(json.dumps(dict(type=add["type"], verdict=add["verdict"], drc=add["drc"])))
    return 0 if verdict == "CLEAN" else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("apply")
    for n in ("--odb", "--type", "--map", "--plan", "--tree", "--out"):
        p.add_argument(n, required=True)
    p.add_argument("--lef", help="the block's LEF abstract: written to NEW/abstract with the bays opened")
    p.add_argument("--image", default=B.IMAGE)
    q = sub.add_parser("drc")
    q.add_argument("--dir", required=True)
    q.add_argument("--end-iter", type=int, default=3)
    q.add_argument("--control-iter", type=int, default=2)
    q.add_argument("--threads", type=int, default=16)
    q.add_argument("--mem", type=int, default=None)
    r = sub.add_parser("addendum")
    r.add_argument("--dir", required=True)
    a = ap.parse_args(argv)
    return dict(apply=apply, drc=drc, addendum=addendum)[a.cmd](a)


if os.environ.get("OT_VU") == "1":
    in_openroad()
elif __name__ == "__main__":
    sys.exit(main())

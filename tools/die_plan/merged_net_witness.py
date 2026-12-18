#!/usr/bin/env python3
"""merged_net_witness: net-qualified landing for the merged-layout SHORT check (S81-MDRC 12-01; OWNER rule: macro blocks need a passing merged-layout DRC, never weakened).

merged_gds_drc.py's geometric SHORT check flags parent metal overlapping core metal outside the core's pin-purpose shapes (datatype 251 = the BTerm shapes).
A router that lands on a pin also covers the signed core's own same-pin wire stubs (the exact-abstract PIN rects include them), which carry no pin purpose: S81 col_h9_r2 pv11b6518d
1324 of 1661 markers, all inside the pin's abstract PIN rect, all same-pin.  The check is geometry-only, so it cannot tell that from a foreign contact.
This module adds the missing net test.  A SHORT marker is a SAME-PIN LANDING only when ALL hold:
  * exactly one parent net owns the parent shape at the overlap, exactly one core net owns the core metal there (signed core ODB, local coordinates);
  * some pin of the instance has core BTerm net == that core net AND parent iterm net == that parent net.
Everything else (foreign, mixed, none, unresolved instance) stays a gating SHORT.  Witnessed markers are listed in net_witness.json, bound to the parent DEF sha256, new_markers.jsonl sha256 and the core ODB sha256;
merged_gds_drc.py subtracts exactly those markers from the gating count and reports them as same_pin_landings.  No witness file (or any digest mismatch) = old behaviour.
  python3 -I merged_net_witness.py run --out OUT --parent-def 6_final.def --lef LEF... --core MASTER=signed.odb ... [--image IMG] [--mem-gb N]
"""
import argparse
import collections
import hashlib
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "opentallas.merged_net_witness.v1"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
PLAT = "/OpenROAD-flow-scripts/flow/platforms/asap7"
STD_LEFS = [PLAT + "/lef/asap7_tech_1x_201209.lef"] + [PLAT + "/lef/asap7sc7p5t_28_%s_1x_220121a.lef" % v for v in ("R", "L", "SL")]


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def witness(row):
    """-> pin name when the SHORT row is a same-pin landing, else None.  row: one net_ownership.json entry."""
    pn, cn = row.get("parent_nets") or {}, row.get("child_nets") or {}
    if len(pn) != 1 or len(cn) != 1:
        return None
    p, c = next(iter(pn)), next(iter(cn))
    pins = sorted(pin for pin, b in (row.get("pin_binding") or {}).items() if b.get("core_net") == c and b.get("parent_net") == p)
    return pins[0] if pins else None


def judge_rows(rows):
    """-> (witnessed [dict], unwitnessed count by category)"""
    ok, bad = [], collections.Counter()
    for r in rows:
        pin = witness(r)
        if pin is None:
            bad[r["category"]] += r["count"]
        else:
            ok.append(dict(category=r["category"], bbox_dbu=r["bbox_dbu"], window=r["window"], master=r["master"], inst=r["inst"], pin=pin,
                           parent_net=next(iter(r["parent_nets"])), core_net=next(iter(r["child_nets"])), count=r["count"]))
    return ok, dict(bad)


def write_witness(out, rows, parent_def_sha, core_odb_sha):
    out = Path(out)
    ok, bad = judge_rows(rows)
    rec = dict(schema=SCHEMA, parent_def_sha256=parent_def_sha, markers_sha256=sha256_file(out / "new_markers.jsonl"),
               core_odb_sha256=core_odb_sha, witnessed=ok, unwitnessed_by_category=bad,
               witnessed_by_category=dict(collections.Counter(w["category"] for w in ok)))
    (out / "net_witness.json").write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    return rec


def load_valid(out, parent_def_sha):
    """-> {(category, bbox_dbu tuple, window)} of witnessed markers, or None when absent / stale (bound to this parent DEF and this exact marker file)"""
    out = Path(out)
    p = out / "net_witness.json"
    try:
        rec = json.loads(p.read_text())
        if rec.get("schema") != SCHEMA or rec.get("parent_def_sha256") != parent_def_sha:
            return None
        if rec.get("markers_sha256") != sha256_file(out / "new_markers.jsonl"):
            return None
    except (OSError, ValueError):
        return None
    return {(w["category"], tuple(w["bbox_dbu"]), w["window"]) for w in rec["witnessed"]}


def run(a):
    """a: out, parent_def, lef [paths], core [MASTER=odb], image, mem_gb, local (already inside the ORFS image: no docker)"""
    out = Path(a.out).resolve()
    for stale in ("net_witness.json", "net_ownership.json", "witness_parent.odb"):
        (out / stale).unlink(missing_ok=True)
    cores = {}
    for c in a.core:
        m, _, p = c.partition("=")
        cores[m] = os.path.realpath(p)
    lefdir = out / "witness_lefs"
    lefdir.mkdir(exist_ok=True)
    for l in a.lef:
        (lefdir / os.path.basename(l)).write_bytes(Path(l).read_bytes())
    local = bool(getattr(a, "local", False))
    if local:
        T, LD, PD, O = str(HERE), str(lefdir), os.path.dirname(os.path.realpath(a.parent_def)), str(out)
        cdir = {m: p for m, p in cores.items()}
    else:
        T, LD, PD, O = "/tool", "/lefs", "/pdef", "/out"
        cdir = {}
    mounts = ["-v", "%s:/out" % out, "-v", "%s:/tool:ro" % HERE, "-v", "%s:/pdef:ro" % os.path.dirname(os.path.realpath(a.parent_def)), "-v", "%s:/lefs:ro" % lefdir]
    for i, (m, p) in enumerate(sorted(cores.items())):
        if not local:
            mounts += ["-v", "%s:/core%d:ro" % (os.path.dirname(p), i)]
            cdir[m] = "/core%d/%s" % (i, os.path.basename(p))
    # Use the same staged technology as stream-out. The stock ASAP7 LEF lacks
    # fixed vias such as OT_PG_V4_M5_120 referenced in stack13 parent DEFs.
    tech = O + "/stack.lef" if (out / "stack.lef").is_file() else STD_LEFS[0]
    lefs = [tech, *STD_LEFS[1:]] + ["%s/%s" % (LD, os.path.basename(l)) for l in a.lef]
    tcl = "\n".join(["read_lef %s" % l for l in lefs] + ["read_def %s/%s" % (PD, os.path.basename(a.parent_def)), "write_db %s/witness_parent.odb" % O])
    (out / "witness_parent.tcl").write_text(tcl + "\n")
    sh = ["set -e", "cd %s" % O, "%s -no_init -exit %s/witness_parent.tcl > %s/witness_parent.log 2>&1" % (OPENROAD, O, O),
          "NW_OUT=%s NW_PARENT_ODB=%s/witness_parent.odb NW_CORES=%s %s -python -no_init -exit %s/merged_net_witness_odb.py > %s/witness.log 2>&1"
          % (O, O, shlex.quote(json.dumps(cdir)), OPENROAD, T, O), "echo OT_NW_DONE"]
    (out / "witness_run.sh").write_text("\n".join(sh) + "\n")
    if local:
        cmd = ["bash", str(out / "witness_run.sh")]
    else:
        cmd = ["docker", "run", "--rm", "--memory", "%dg" % a.mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()), *mounts, a.image, "bash", "/out/witness_run.sh"]
    with open(out / "witness_run.log", "w") as fh:
        rc = subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if rc or "OT_NW_DONE" not in (out / "witness_run.log").read_text():
        print("NET-WITNESS-FAIL rc %d (%s)" % (rc, out / "witness_run.log"))
        return 2
    rows = json.loads((out / "net_ownership.json").read_text())
    rec = write_witness(out, rows, sha256_file(a.parent_def), {m: sha256_file(p) for m, p in cores.items()})
    print("NET-WITNESS witnessed %s unwitnessed %s" % (rec["witnessed_by_category"], rec["unwitnessed_by_category"]))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--out", required=True)
    r.add_argument("--parent-def", required=True)
    r.add_argument("--lef", action="append", default=[])
    r.add_argument("--core", action="append", default=[], help="MASTER=signed core 6_final.odb")
    r.add_argument("--image", default="openroad/orfs:asap7lock")
    r.add_argument("--mem-gb", type=int, default=56)
    r.add_argument("--local", action="store_true")
    a = ap.parse_args(argv)
    return run(a)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""eco_route_gate: MANDATORY all-layer metal short scan on the database an ECO route wrote (ECO-GUARD 12-06, fail closed).

Why: the router's own "violations = 0" is not a record of the database after its late iterations (DRT 6cb3f2b704 re-routes FIXED
nets in NEARDRC iterations 23+ and never writes them back; ECO-SHORT 12-05: 12 signed records with real clock/data shorts under
DRC 0).  tools/die_plan/odb_short_scan.py measures the database geometry itself (every layer, every net, hard-macro obstructions
reported separately).  Every ECO route driver runs this on its routed database before any finish / sign-off:

  eco_route_gate.py DB.odb [--out REPORT.json] [--image IMG] [--mem GB] [--cpus N]
  exit 0  CLEAN      scanned, 0 net-to-net overlaps
  exit 3  SHORTS     scanned, >= 1 net-to-net overlap (first sites printed)
  exit 2  NOT_RUN    the scan did not run or wrote no report (never read as zero)

gate(...) returns the same verdict as a dict for Python drivers.  There is no opt-out switch: a driver that cannot run the scan
reports NOT_RUN and does not finish."""
import argparse
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_IMAGE = os.environ.get("OT_ORFS_IMAGE", "openroad/orfs:asap7lock")


def docker_bin():
    try:
        if subprocess.run(["docker", "ps"], capture_output=True).returncode == 0:
            return ["docker"]
    except OSError:
        pass
    return ["sudo", "docker"]


def scan_argv(db, out_json, image=DEFAULT_IMAGE, mem_gb=64, cpus=2, tool_dir=None, dk=None):
    """docker command (argv list) that runs odb_short_scan.py on DB and writes OUT_JSON; DB is mounted read-only."""
    db, out_json = Path(db).resolve(), Path(out_json).resolve()
    tool_dir = Path(tool_dir or HERE).resolve()
    inner = ("source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; "
             "openroad -no_init -python -exit /t/odb_short_scan.py")
    return (list(dk or ["docker"]) + ["run", "--rm", "--network", "none", "--cpus=%s" % cpus, "--memory=%sg" % mem_gb,
            "--memory-swap=%sg" % mem_gb, "-u", "%d:%d" % (os.getuid(), os.getgid()),
            "-v", "%s:/b:ro" % db.parent, "-v", "%s:/o" % out_json.parent, "-v", "%s:/t:ro" % tool_dir,
            "-e", "OT_SHORT_SCAN_ARGS=/b/%s --out /o/%s" % (db.name, out_json.name), image, "bash", "-lc", inner])


def verdict(report, rc=0):
    """-> dict status CLEAN | SHORTS | NOT_RUN from the odb_short_scan JSON (a missing / unreadable report is NOT_RUN)"""
    try:
        r = json.loads(Path(report).read_text())
        shorts = int(r["shorts"])
    except (OSError, ValueError, KeyError, TypeError):
        return dict(status="NOT_RUN", reason="odb_short_scan rc %s, no readable report %s" % (rc, report), report=str(report))
    first = ["%s %s | %s @ %s" % (x.get("layer"), x.get("a"), x.get("b"), x.get("bbox_um")) for x in (r.get("sites") or [])[:6]]
    return dict(status="SHORTS" if shorts else "CLEAN", shorts=shorts, pairs=int(r.get("short_pairs") or 0),
                macro_overlaps=int(r.get("macro_overlaps") or 0), shapes=r.get("shapes"), first=first, report=str(report))


def gate(db, out_json=None, image=DEFAULT_IMAGE, mem_gb=64, cpus=2, tool_dir=None, runner=subprocess.run, dk=None, log=None):
    db = Path(db)
    if not db.is_file():
        return dict(status="NOT_RUN", reason="routed database %s missing" % db)
    out_json = Path(out_json) if out_json else db.with_name(db.stem + ".eco_route_gate.json")
    out_json.parent.mkdir(parents=True, exist_ok=True)
    if out_json.exists():
        out_json.unlink()                       # a stale report must never answer for this scan
    argv = scan_argv(db, out_json, image, mem_gb, cpus, tool_dir, dk if dk is not None else docker_bin())
    lg = Path(log) if log else out_json.with_suffix(".log")
    with open(lg, "w") as fh:
        try:
            rc = runner(argv, stdout=fh, stderr=subprocess.STDOUT).returncode
        except OSError as e:
            return dict(status="NOT_RUN", reason="cannot start the scan: %s" % e)
    v = verdict(out_json, rc)
    v["log"] = str(lg)
    return v


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("db")
    ap.add_argument("--out")
    ap.add_argument("--image", default=DEFAULT_IMAGE)
    ap.add_argument("--mem", type=int, default=64)
    ap.add_argument("--cpus", type=int, default=2)
    a = ap.parse_args(argv)
    v = gate(a.db, a.out, a.image, a.mem, a.cpus)
    print("ECO_ROUTE_GATE %s %s" % (v["status"], json.dumps({k: x for k, x in v.items() if k != "status"})), flush=True)
    return {"CLEAN": 0, "SHORTS": 3}.get(v["status"], 2)


if __name__ == "__main__":
    sys.exit(main())

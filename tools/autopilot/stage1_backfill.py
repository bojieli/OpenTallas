#!/usr/bin/env python3
"""stage1_backfill.py -- make every routed database exportable (STAGE1-PROFILE 12-06, OWNER rule 1 / 7: a routed DB is stage-1 credit;
the export never waits for a second sign-off run).

A routed database (6_final.odb) is exportable as tier ROUTED when a record beside it passes auto_export.routed_tier_pass: router DRC count
from 5_2_route.json, all-layer short scan of THAT database = 0, PG connectivity PASS.  New kits write that record themselves
(run_kit.sh -> signoff.py stage1).  This tool does it for a database that has none (a kit bundled an older sign-off tool, a record with
pg_connectivity NOT RUN, a route that stopped before sign-off): it runs `signoff.py stage1 --base <base> [--record <old record>]`, which
runs the short scan + PG connectivity, writes <kit>/stage1*/signoff.json and spools it for the export.  Nothing is re-routed or re-timed.

  stage1_backfill.py plan  TARGET...             TARGET = signoff.json | kit dir | base dir; one line each: OK | NEEDS | NO-DB | PLAN-ERRORS (kit marked DO_NOT_COUNT_PLAN_ERRORS: never backfilled)
  stage1_backfill.py run   TARGET... [--local] [--mem GB] [--dry]
                                                 NEEDS targets: through ot-run on THIS host (--dir = the kit, so a queued client protects the
                                                 path); --local runs in this process (already inside an admitted job)
  stage1_backfill.py sweep --root DIR [--launch] every 6_final.odb under DIR without a passing record; --launch = run each
"""
import argparse
import glob
import json
import math
import os
import shlex
import socket
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SIGNOFF = HERE.parent / "die_plan" / "signoff.py"
OT_RUN = HERE.parent / "fleet" / "ot-run"


def _load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def records(kit, base):
    """every sign-off / stage-1 record that may describe this base: <kit>/signoff*/signoff.json, <kit>/stage1*/signoff.json, <base>/signoff.json"""
    out = []
    for d in {str(kit), str(base)}:
        out += glob.glob(os.path.join(glob.escape(d), "signoff.json")) + glob.glob(os.path.join(glob.escape(d), "*", "signoff.json"))
    return sorted(set(out), key=lambda p: os.path.getmtime(p))


def locate(target):
    """-> dict(kit, base, odb, record) for a signoff.json, a kit dir or a base dir; odb None when there is no routed database"""
    t = Path(target).resolve()
    rec = t if t.is_file() else None
    start = t.parent.parent if rec else t
    r = _load(rec) if rec else None
    base = None
    inp = (r or {}).get("inputs") or {}
    for c in (inp.get("base"), inp.get("odb") and os.path.dirname(inp["odb"])):
        if c and os.path.isfile(os.path.join(c, "6_final.odb")):
            base = Path(c)
            break
    if base is None and (start / "6_final.odb").is_file():
        base = start
    if base is None:
        hits = [h for pat in ("run/results/*/*/base/6_final.odb", "results/*/*/base/6_final.odb", "base/6_final.odb")
                for h in glob.glob(os.path.join(glob.escape(str(start)), pat))]
        base = Path(hits[0]).parent if len(hits) == 1 else None
    kit = start
    if base is not None and not rec:
        for k in (base, *base.parents[:6]):
            if (k / "config.mk").is_file():
                kit = k
                break
    return dict(kit=str(kit), base=str(base) if base else None, odb=str(base / "6_final.odb") if base else None, record=str(rec) if rec else None)


def state(loc, tier_pass=None):
    """-> (OK | NEEDS | NO-DB, the record that passes or the newest prior record)"""
    if tier_pass is None:
        import auto_export
        tier_pass = lambda r: auto_export.routed_tier_pass(r) or auto_export.r_minimal_pass(r) or auto_export.metadata_only_pass(r)
    if not loc["odb"]:
        return "NO-DB", None
    for d in (loc.get("kit"), loc.get("base")):          # PLAN-SCOPE 12-24: a kit made with OT_PLAN_VALIDATE_SCOPE=type is never backfilled into a count
        for q in ([Path(d), *Path(d).parents[:8]] if d else []):
            if (q / "DO_NOT_COUNT_PLAN_ERRORS").is_file():
                return "PLAN-ERRORS", None
    recs = records(loc["kit"], loc["base"])
    if loc["record"] and loc["record"] not in recs:
        recs.append(loc["record"])
    for p in reversed(recs):
        r = _load(p)
        if isinstance(r, dict) and tier_pass(r):
            return "OK", p
    return "NEEDS", (loc["record"] or (recs[-1] if recs else None))


GB_PER_M_INST = 10.0      # PG connectivity check: serdes__t1 (9.8 M instances, 3.9 GB database) was OOM-killed (rc 137) at 39 GB on 12-07


def instances(odb):
    """COMPONENTS count of the DEF beside the database (read from its head); 0 when unknown"""
    try:
        with open(os.path.splitext(odb)[0] + ".def", "rb") as fh:
            for _ in range(2_000_000):
                line = fh.readline()
                if not line:
                    break
                if line.startswith(b"COMPONENTS "):
                    return int(line.split()[1])
    except (OSError, ValueError, IndexError):
        pass
    return 0


def mem_gb(odb):
    """10 x the database size (COUNT-INTEG-2: openroad ODB-mode scan), or GB_PER_M_INST per million instances + 8 for the PG check; at least 8"""
    return max(8, int(math.ceil(10 * os.path.getsize(odb) / 2 ** 30)), int(math.ceil(GB_PER_M_INST * instances(odb) / 1e6 + 8)))


def command(loc, prior, out=None, image=None):
    out = out or os.path.join(loc["kit"], "stage1_bf_%s" % time.strftime("%Y%m%d_%H%M%S"))
    cmd = ["python3", "-I", str(SIGNOFF), "stage1", "--base", loc["base"], "--kit", loc["kit"], "--out", out]
    if prior:
        cmd += ["--record", prior]
    if image:
        cmd += ["--image", image]
    return cmd


def launch(loc, prior, local=False, mem=None, dry=False, image=None, call=subprocess.call):
    cmd = command(loc, prior, image=image)
    if not local:
        # ot-run constructs a fresh environment on the remote host, even for a same-host backfill.
        if os.environ.get("OT_AUTO_EXPORT") == "0":
            cmd = ["env", "OT_AUTO_EXPORT=0"] + cmd
        cmd = ["python3", "-I", str(OT_RUN), "--mem", str(mem or mem_gb(loc["odb"])), "--threads", "4", "--hosts", socket.gethostname().split(".")[0],
               "--dir", loc["kit"], "--"] + cmd
    print("STAGE1-BACKFILL " + ("DRY " if dry else "") + " ".join(shlex.quote(c) for c in cmd), flush=True)
    return 0 if dry else call(cmd, env=dict(os.environ, SIGNOFF_DOCKER=os.environ.get("SIGNOFF_DOCKER", "docker")))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("plan", "run"):
        s = sub.add_parser(n)
        s.add_argument("targets", nargs="+")
    sw = sub.add_parser("sweep")
    sw.add_argument("--root", required=True)
    sw.add_argument("--launch", action="store_true")
    for s in (sub.choices["run"], sw):
        s.add_argument("--local", action="store_true")
        s.add_argument("--mem", type=int)
        s.add_argument("--dry", action="store_true")
        s.add_argument("--image")
    a = ap.parse_args(argv)
    if a.cmd == "sweep":
        a.targets = sorted({os.path.dirname(p) for p in glob.glob(os.path.join(glob.escape(a.root), "**", "6_final.odb"), recursive=True)})
    worst = 0
    for t in a.targets:
        loc = locate(t)
        st, rec = state(loc)
        print("STAGE1-BACKFILL %s %s%s" % (st, loc["odb"] or t, " record %s" % rec if rec else ""), flush=True)
        if st == "NEEDS" and (a.cmd == "run" or (a.cmd == "sweep" and a.launch)):
            worst = max(worst, launch(loc, rec, local=a.local, mem=a.mem, dry=a.dry, image=a.image))
    return worst


if __name__ == "__main__":
    sys.exit(main())

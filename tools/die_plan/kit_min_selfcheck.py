#!/usr/bin/env python3
"""kit_min_selfcheck.py -- QC-MINKIT (12-11): self-check of a minimal kit (kitless.py --no-sdc output: config.mk +
base/6_final.odb, no golden SDC) before it is handed to eco_reroute --kit or the kitless first sign-off.

A minimal kit is good enough for eco_reroute --kit (route + check_drc + short_scan + verify-pins) only when ALL of:
  route_layers  config.mk MIN_ROUTING_LAYER == M2 and MAX_ROUTING_LAYER == M9 (stack13 route span; without this
                DRT defaults to M7 and a guide on M8 dies -- STACK-TOOLS 12-11, QC-KEEPOUT finding)
  libs_rc       config.mk TC_LIB_FILES / BC_LIB_FILES non-empty and SET_RC_TCL + RCX_RULES name a file that exists
                in the kit (both read through ORFS `make print-VAR`, same as eco_reroute.Kit)
  clock_period  one period in ps is KNOWN for the kit: kit/sdc_lint.json period_ps, else the donor signoff.json
                policy.period_ps (a --no-sdc kit has no constraint.sdc, so timing is NOT MEASURED, but the period
                used to build/route the database must still be on record -- never silently absent)
  netlist       the instance count read from kit/base/6_final.odb (OpenROAD read_db in the kit's own docker image)
                equals the cell count recorded in the donor signoff.json (corners.tt.cells).  kitless.py already
                checked the odb's sha256 against the record's inputs.odb_sha256 (file identity); this checks the
                netlist CONTENT the database carries, independently.

Never derives a period or a cell count that is not already on record; a kit with neither a donor record nor a
sdc_lint.json fails clock_period and netlist closed (NOT RUN counts as a failure for --strict, the default).

Usage: python3 -I kit_min_selfcheck.py --kit KITDIR [--record SIGNOFF.json] [--image IMG] [--threads 4] [--mem 16]
       [--json OUT] [--no-netlist]
exit 0 = every check PASS; 1 = a check FAILED or NOT RUN (--strict, default); with --no-strict, NOT RUN does not
fail the exit code (still reported)."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

OR = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
CFG_VAR = re.compile(r"^\s*(?:override\s+)?export\s+([A-Z_]+)\s*=\s*(.*?)\s*$", re.M)


def parse_config_mk(text):
    """last assignment of each var wins (ORFS semantics); /work/X -> kept literal, resolved by the caller"""
    out = {}
    for m in CFG_VAR.finditer(text):
        out[m.group(1)] = m.group(2)
    return out


def check_route_layers(cfg):
    lo, hi = cfg.get("MIN_ROUTING_LAYER"), cfg.get("MAX_ROUTING_LAYER")
    ok = lo == "M2" and hi == "M9"
    return dict(verdict="PASS" if ok else "FAIL", min=lo, max=hi, want="M2..M9")


def _kit_relpath(kit, val):
    """config.mk file variables are /work/<name> (the kit dir mounted at /work in eco_reroute/kitless docker runs)"""
    if not val:
        return None
    name = val[len("/work/"):] if val.startswith("/work/") else val
    return Path(kit) / name


def check_libs_rc(kit, cfg):
    tc, bc = cfg.get("TC_LIB_FILES", ""), cfg.get("BC_LIB_FILES", "")
    rc_tcl, rcx = cfg.get("SET_RC_TCL"), cfg.get("RCX_RULES")
    libs_ok = bool(tc.strip()) and bool(bc.strip())
    rc_tcl_p, rcx_p = _kit_relpath(kit, rc_tcl), _kit_relpath(kit, rcx)
    rc_ok = bool(rc_tcl_p and rc_tcl_p.is_file()) and bool(rcx_p and rcx_p.is_file())
    return dict(verdict="PASS" if libs_ok and rc_ok else "FAIL",
                tc_lib_files=tc, bc_lib_files=bc, set_rc_tcl=rc_tcl, rcx_rules=rcx,
                set_rc_tcl_exists=bool(rc_tcl_p and rc_tcl_p.is_file()), rcx_rules_exists=bool(rcx_p and rcx_p.is_file()))


def load_record(kit, record_arg):
    """the donor signoff.json: --record wins, else KITLESS.json sources.record (kitless.py's own provenance line)"""
    if record_arg:
        p = Path(record_arg)
        return (json.loads(p.read_text()), str(p)) if p.is_file() else (None, str(p) + " (missing)")
    kl = Path(kit) / "KITLESS.json"
    if not kl.is_file():
        return None, None
    src = (json.loads(kl.read_text()).get("sources") or {}).get("record")
    if not src or src == "given" or not Path(src).is_file():
        return None, src
    return json.loads(Path(src).read_text()), src


def check_clock_period(kit, rec, rec_path):
    sl = Path(kit) / "sdc_lint.json"
    if sl.is_file():
        p = json.loads(sl.read_text()).get("period_ps")
        if p:
            return dict(verdict="PASS", period_ps=p, source="kit/sdc_lint.json")
    p = ((rec or {}).get("policy") or {}).get("period_ps")
    if p:
        return dict(verdict="PASS", period_ps=p, source="donor signoff.json policy.period_ps (%s)" % rec_path)
    return dict(verdict="NOT RUN", reason="no sdc_lint.json period_ps and no donor record policy.period_ps", record=rec_path)


def read_instance_count(odb, image, threads, mem):
    """instance count of a routed database, read fresh in the kit's own docker image (no sign-off claim: a count, not a timing or DRC verdict)"""
    odb = Path(odb).resolve()
    with tempfile.TemporaryDirectory(dir=str(odb.parent)) as d:
        (Path(d) / "c.tcl").write_text(
            "read_db /d/%s\nset n [llength [[ord::get_db_block] getInsts]]\n"
            "set f [open /w/n.txt w]\nputs $f $n\nclose $f\n" % odb.name)
        subprocess.check_call(["docker", "run", "--rm", "--network", "none", "--memory", "%sg" % mem,
                               "--user", "%d:%d" % (os.getuid(), os.getgid()),
                               "-v", "%s:/d:ro" % str(odb.parent), "-v", "%s:/w" % d, image,
                               OR, "-threads", str(threads), "-no_init", "-exit", "/w/c.tcl"],
                              stdout=subprocess.DEVNULL)
        return int((Path(d) / "n.txt").read_text().strip())


def check_netlist(kit, rec, rec_path, image, threads, mem, counter=read_instance_count):
    want = ((rec or {}).get("corners", {}).get("tt") or {}).get("cells")
    odb = Path(kit) / "base" / "6_final.odb"
    if not want:
        return dict(verdict="NOT RUN", reason="donor record has no corners.tt.cells to compare against", record=rec_path)
    if not odb.is_file():
        return dict(verdict="NOT RUN", reason="no %s" % odb)
    got = counter(odb, image, threads, mem)
    return dict(verdict="PASS" if int(got) == int(want) else "FAIL", instances_in_odb=got, recorded_cells=want, odb=str(odb))


def run(kit, record_arg=None, image="openroad/orfs:asap7lock", threads=4, mem=16, do_netlist=True, counter=read_instance_count):
    kit = Path(kit)
    cfg = parse_config_mk((kit / "config.mk").read_text()) if (kit / "config.mk").is_file() else {}
    rec, rec_path = load_record(kit, record_arg)
    res = {"kit": str(kit), "route_layers": check_route_layers(cfg), "libs_rc": check_libs_rc(kit, cfg),
           "clock_period": check_clock_period(kit, rec, rec_path)}
    res["netlist"] = check_netlist(kit, rec, rec_path, image, threads, mem, counter) if do_netlist else {"verdict": "NOT RUN", "reason": "--no-netlist"}
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--record", help="donor signoff.json; default: KITLESS.json sources.record")
    ap.add_argument("--image", default="openroad/orfs:asap7lock")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--mem", type=int, default=16)
    ap.add_argument("--no-netlist", action="store_true", help="skip the docker instance-count check (route_layers/libs_rc/clock_period only)")
    ap.add_argument("--no-strict", action="store_true", help="NOT RUN does not fail the exit code")
    ap.add_argument("--json", help="write the full result here")
    a = ap.parse_args(argv)
    res = run(a.kit, a.record, a.image, a.threads, a.mem, do_netlist=not a.no_netlist)
    if a.json:
        Path(a.json).write_text(json.dumps(res, indent=1) + "\n")
    bad = {k: v["verdict"] for k, v in res.items() if isinstance(v, dict) and "verdict" in v and
           (v["verdict"] == "FAIL" or (v["verdict"] == "NOT RUN" and not a.no_strict))}
    print("KIT_MIN_SELFCHECK %s: %s" % ("PASS" if not bad else "FAIL", bad or "all checks pass"))
    for k, v in res.items():
        if isinstance(v, dict) and "verdict" in v:
            print(" ", k, v["verdict"], {kk: vv for kk, vv in v.items() if kk != "verdict"})
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())

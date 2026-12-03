#!/usr/bin/env python3
"""Physical PG connectivity of a routed block ODB, a blocking sign-off check (PG-AUDIT 2026-12-03).

pg_connectivity.tcl (OpenROAD, ODB only, no liberty / SPEF) does
  (a) a census: every POWER / GROUND MTerm of every instance is on a supply net; macros without any supply pin flagged;
  (b) OpenROAD PSM check_power_grid per supply net: every pin shape and grid piece is connected to the block terminals
      (a supply net without a block terminal is checked with -dont_require_terminals and FAILs for that reason).
The census of the corner sessions (checks.pg) only sees the logical binding; (b) is what finds a macro with no via.

Verdict (fail closed):
  PASS     openroad rc 0, one "PGCHK VERDICT PASS", census counts 0, a PSM rc 0 for every supply net
  FAIL     a measured defect: open supply ITerm, macro without supply pin, PSM-0069 (unconnected), no supply net /
           special wires / block terminal
  NOT RUN  everything else (tool crash, missing or inconsistent output, any other PSM error, unreadable DB)
Only PASS signs.  parse() is pure; run() never raises.
"""
import hashlib
import os
import re
import shlex
import shutil
import subprocess
import time
from pathlib import Path

SCHEMA = "opentallas.pg_connectivity.v1"
TCL_NAME = "pg_connectivity.tcl"
OUT_NAME = "pg_connectivity"          # <sign-off out dir>/pg_connectivity/: log, census.tsv, psm_<NET>.err, cmd.sh
LOG_NAME = "pg_check.log"
FIRST_N = 20
PSM_UNCONNECTED = "PSM-0069"          # check_power_grid: "Check connectivity failed" (the measured result)

_NET = re.compile(r"^PGCHK NET (\S+) (POWER|GROUND) sshapes=(\d+) bterms=(\d+) iterms=(\d+)\s*$")
_INSTS = re.compile(r"^PGCHK INSTS total=(\d+) macros=(\d+) macros_without_supply_pin=(\d+) "
                    r"open_macro_supply_iterms=(\d+) open_stdcell_supply_iterms=(\d+)\s*$")
_OPEN = re.compile(r"^PGCHK OPEN_ITERMS master=(\S+) n=(\d+)\s*$")
_PSM = re.compile(r"^PGCHK PSM net=(\S+) mode=(bterm|noterm) rc=(\d+) msg=(.*)$")
_VERDICT = re.compile(r"^PGCHK VERDICT (PASS|FAIL)(?: (\S+))?\s*$")
_UNC_INST = re.compile(r"PSM-0039\] Unconnected instance (\S+) at location \(([^)]*)\)")
_UNC_NODE = re.compile(r"PSM-0038\] (Unconnected .*)$")


def not_run(reason, **kw):
    return dict(schema=SCHEMA, verdict="NOT RUN", reason=reason, **kw)


def parse(text, rc=0, first_n=FIRST_N):
    """OpenROAD log of pg_connectivity.tcl + exit code -> result dict (verdict PASS | FAIL | NOT RUN)"""
    nets, psm, opened, verdicts, insts = {}, {}, {}, [], None
    unc_inst, unc_node = [], []
    n_inst = n_node = 0
    for line in text.splitlines():
        if m := _NET.match(line):
            nets[m[1]] = dict(type=m[2], sshapes=int(m[3]), bterms=int(m[4]), iterms=int(m[5]))
        elif m := _INSTS.match(line):
            insts = dict(instances=int(m[1]), macros=int(m[2]), macros_without_supply_pin=int(m[3]),
                         open_macro_supply_iterms=int(m[4]), open_stdcell_supply_iterms=int(m[5]))
        elif m := _OPEN.match(line):
            opened[m[1]] = int(m[2])
        elif m := _PSM.match(line):
            psm[m[1]] = dict(mode=m[2], rc=int(m[3]), msg=m[4].strip()[:300])
        elif m := _VERDICT.match(line):
            verdicts.append((m[1], [r for r in (m[2] or "").split(",") if r]))
        elif m := _UNC_INST.search(line):
            n_inst += 1
            if len(unc_inst) < first_n:
                unc_inst.append(f"{m[1]} at ({m[2]})")
        elif m := _UNC_NODE.search(line):
            n_node += 1
            if len(unc_node) < first_n:
                unc_node.append(m[1].strip()[:200])
    measured, errors = [], []
    if rc != 0:
        errors.append(f"openroad rc {rc}")
    if len(verdicts) != 1:
        errors.append("no PGCHK VERDICT line" if not verdicts else f"{len(verdicts)} PGCHK VERDICT lines")
    tcl_verdict, tcl_reasons = verdicts[0] if len(verdicts) == 1 else (None, [])
    if insts is None:
        errors.append("no PGCHK INSTS census line")
    else:
        measured += [f"{k}={insts[k]}" for k in ("open_macro_supply_iterms", "open_stdcell_supply_iterms",
                                                 "macros_without_supply_pin") if insts[k]]
        for kind in ("POWER", "GROUND"):
            if not any(v["type"] == kind for v in nets.values()):
                measured.append(f"no_{kind}_net")
    for name, v in nets.items():
        v["psm"] = psm.get(name)
        if v["iterms"] and not v["sshapes"]:
            measured.append(f"net_{name}_has_no_special_wires")
        if (v["iterms"] or v["sshapes"]) and name not in psm:
            errors.append(f"no PSM result for net {name}")
    for name, p in psm.items():          # also without a NET line: a definite PSM failure is never dropped
        if p["rc"] != 0:
            if PSM_UNCONNECTED in p["msg"]:
                measured.append(f"psm_{name}_unconnected")
            else:
                errors.append(f"check_power_grid {name} error: {p['msg'][:120]}")
        if p["mode"] == "noterm":
            measured.append(f"net_{name}_has_no_block_terminal")
    if insts is not None and not psm:
        errors.append("no PSM result for any net")
    if tcl_verdict == "FAIL" and not measured and not errors:
        measured += tcl_reasons or ["tcl_verdict_FAIL"]
    if measured:
        verdict = "FAIL"
        reason = ", ".join(dict.fromkeys(measured))
        first = unc_inst[0] if unc_inst else (unc_node[0] if unc_node else None)
        if first:
            reason += f"; first {first}"
    elif errors or tcl_verdict != "PASS":
        verdict, reason = "NOT RUN", "ERROR: " + ("; ".join(errors) or "no PASS verdict")
    else:
        verdict, reason = "PASS", None
    return dict(schema=SCHEMA, verdict=verdict, reason=reason, tcl_verdict=tcl_verdict, tcl_reasons=tcl_reasons,
                errors=errors, rc=rc, nets=nets, **(insts or {}), open_by_master=opened,
                unconnected_instances=unc_inst, unconnected_instance_messages=n_inst,
                unconnected_nodes=unc_node, unconnected_node_messages=n_node)


def _err_violations(path):
    """number of violations in a PSM -error_file (OpenROAD caps its log warnings, not this file)"""
    try:
        with open(path, errors="replace") as fh:
            return sum(1 for line in fh if line.startswith("violation type:"))
    except OSError:
        return None


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def run(odb, out, image, openroad, docker="sudo docker", tag="", stage_label="", threads=4):
    """run the check on the routed database `odb` in the sign-off image; evidence in <out>/pg_connectivity/.
    -> result dict; never raises (anything unexpected is NOT RUN, which blocks)."""
    t0 = time.time()
    info = dict(odb=str(odb), image=image)
    try:
        db = Path(odb).resolve()
        if not db.is_file():
            return not_run(f"ERROR: routed database missing: {odb}", **info)
        od = Path(out).resolve() / OUT_NAME
        od.mkdir(parents=True, exist_ok=True)
        for old in [od / LOG_NAME, od / "census.tsv", *od.glob("psm_*.err")]:      # this check's own outputs of a re-run
            old.unlink(missing_ok=True)
        shutil.copyfile(Path(__file__).resolve().with_name(TCL_NAME), od / TCL_NAME)
        info["odb_sha256"] = _sha256(db)
        info["log"] = str(od / LOG_NAME)
        name = f"so_{os.getpid()}_pg_{tag or info['odb_sha256'][:10]}"
        cmd = (f"{docker} run --rm --name {shlex.quote(name)}{stage_label} -v {shlex.quote(str(db))}:/input.odb:ro "
               f"-v {shlex.quote(str(od))}:/out -e PG_ODB=/input.odb -e PG_OUT=/out {shlex.quote(image)} "
               f"{openroad} -threads {int(threads)} -no_init -exit /out/{TCL_NAME}")
        (od / "cmd.sh").write_text(cmd + "\n")
        with open(od / LOG_NAME, "w") as lf:
            rc = subprocess.call(cmd, shell=True, stdout=lf, stderr=subprocess.STDOUT)
        res = parse((od / LOG_NAME).read_text(errors="replace"), rc)
        for net, v in res["nets"].items():
            if v.get("psm") and v["psm"]["rc"]:
                v["psm"]["error_file"] = str(od / f"psm_{net}.err")
                v["psm"]["error_file_violations"] = _err_violations(od / f"psm_{net}.err")
        res.update(info, wall_s=round(time.time() - t0, 1))
        return res
    except Exception as exc:  # noqa: BLE001 - fail closed: a crash of the check is not a PASS
        return not_run(f"ERROR: {type(exc).__name__}: {str(exc)[:200]}", wall_s=round(time.time() - t0, 1), **info)


if __name__ == "__main__":                 # stand-alone: pg_connectivity.py <routed.odb> <out dir> [image]
    import json
    import sys
    r = run(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else os.environ.get("ORFS_IMAGE", "openroad/orfs:latest"),
            "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", docker=os.environ.get("SIGNOFF_DOCKER", "docker"))
    print(json.dumps(r, indent=1))
    sys.exit(0 if r["verdict"] == "PASS" else 1)

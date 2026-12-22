"""DIE-PG-FLOW 12-22 (COORD, S81-OVFSTOP-10's by-hand sequence on t1x / lepe_nh_mus): the stage-1 flow writes the die-level PG evidence itself.

A routed block whose PG check ends with ONLY die obligations (terminal-carrying supply islands of a hard macro, e.g. the 62 M7 stripes of ot_s81sl_capc5r) is NOT-ROUTED until
(a) die-level evidence <kit>/pg_die_obligation.json (opentallas.pg_die_obligation.v1) ties them, and (b) the macro's supply-join receipt joins the stripes that cannot be tied alone.
Both used to be made by hand on every unit.  ensure_die_pg() does, in order, and only for a result that really is "die obligations only":
  1. the kit's binding files (kit_plan.json, kit_env_provenance.json) must exist BEFORE the check: the stored result binds the plan sha at check time; missing -> a note, nothing written
  2. the repo's supply_join receipts are staged into <kit>/supply_join/ (rt ships no physical/ dir, so there the receipt is never found); a different file already there is kept, never overwritten
  3. every macro master of the obligations must have a receipt, else a note and nothing is written (the 62 islands stay unproven: NOT-ROUTED, as before)
  4. no evidence yet: a DEF is written from the routed database (docker, read only) and pic2.py (S81-DSDV-XSTREET, sha fcebb1304a40: file-derived die evidence through die_pg_stack14.contacts)
     writes <kit>/pg_die_obligation.json (never overwritten, atomic rename)
  5. pg_connectivity.apply_obligation() judges it all (receipt join, plan binding, database sha): PASS-WITH-DIE-OBLIGATION or FAIL as before.
Nothing here can turn a failing check into a pass: the judge is the existing one."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_connectivity as PGC  # noqa: E402

BINDING_FILES = ("kit_plan.json", "kit_env_provenance.json")
REPO_RECEIPTS = HERE.parents[1] / "physical" / "die_plan" / PGC.RECEIPT_DIR
PIC2 = HERE / "pic2.py"
DEF_MEM_GB, DEF_CPUS = 40, 4


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def is_die_only(res):
    """a result whose only open item is its die obligations (what apply_obligation judges)"""
    return bool(isinstance(res, dict) and res.get("die_obligations") and res.get("die_obligation_only") and res.get("verdict") != "NOT RUN")


def binding_problem(kit):
    """'' when the kit's binding files exist (the PG check stores the plan binding from them), else what is missing"""
    miss = [n for n in BINDING_FILES if not (Path(kit) / n).is_file()]
    return ("kit binding file(s) missing before the PG check: %s (restore them from the generating kit, sha-equal: without them the stored binding is empty and every evidence fails)"
            % ", ".join(miss)) if miss else ""


def stage_receipts(kit, repo_dir=None):
    """copy the repo's supply_join receipts into <kit>/supply_join/; -> (copied names, kept names whose file differs)"""
    src = Path(repo_dir) if repo_dir is not None else REPO_RECEIPTS
    dst = Path(kit) / PGC.RECEIPT_DIR
    copied, kept = [], []
    if not src.is_dir():
        return copied, kept
    for f in sorted(src.glob("*.json")):
        t = dst / f.name
        if t.exists():
            if _sha(t) != _sha(f):
                kept.append(f.name)
            continue
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, t)
        copied.append(f.name)
    return copied, kept


def masters_without_receipt(res, kit):
    have = PGC.load_receipts(kit)
    need = sorted({m.get("master") for o in res["die_obligations"] for m in (o.get("macro_instances") or []) if m.get("master")})
    return [m for m in need if m not in have] if need else ["(no macro instance named in the obligations)"]


def evidence_path(kit):
    return os.environ.get("OT_PG_DIE_OBLIGATION") or str(Path(kit) / PGC.OBLIGATION_NAME)


def write_def(odb, work, image, docker="docker", runner=subprocess.run):
    """routed database -> <work>/base.def, read only on the database (the manual recipe: hard link into in/, openroad write_def in the image).  -> (ok, why)"""
    work = Path(work)
    (work / "in").mkdir(parents=True, exist_ok=True)
    base = work / "in" / "base.odb"
    if not base.exists():
        try:
            os.link(odb, base)
        except OSError:
            shutil.copy2(odb, base)
    (work / "wdef.tcl").write_text("read_db /in/base.odb\nwrite_def /pg/base.def\nputs WDEF_DONE\n")
    cmd = [docker, "run", "--rm", "--memory=%dg" % DEF_MEM_GB, "--cpus=%d" % DEF_CPUS, "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/in:ro" % (work / "in"),
           "-v", "%s:/pg" % work, image, "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init", "-exit", "/pg/wdef.tcl"]
    r = runner(cmd, capture_output=True, text=True)
    (work / "wdef.log").write_text((getattr(r, "stdout", "") or "") + (getattr(r, "stderr", "") or ""))
    if getattr(r, "returncode", 1) or not (work / "base.def").is_file():
        return False, "write_def failed (rc %s)" % getattr(r, "returncode", "?")
    return True, ""


def run_pic2(res, kit, odb, image, docker="docker", runner=subprocess.run):
    """the real evidence writer: DEF + pic2.py -> <kit>/pg_die_obligation.json.  -> (ok, why)"""
    kit = Path(kit)
    tn = PGC.kit_binding(kit)["block_type"]
    if not tn:
        return False, "the kit names no block type (freeze.json / kit_topology.json)"
    for need in (kit / "stack13.lef", kit / "macros", PIC2):
        if not need.exists():
            return False, "missing %s" % need
    with tempfile.TemporaryDirectory(prefix="dpgflow.", dir=str(kit)) as td:
        work = Path(td)
        ok, why = write_def(odb, work, image, docker, runner)
        if not ok:
            return False, why
        rec = work / "record.json"
        rec.write_text(json.dumps({"checks": {"pg_connectivity": res}}))
        out = work / "pg_die_obligation.json"
        r = runner([sys.executable, "-I", str(PIC2), str(work / "base.def"), str(kit / "stack13.lef"), str(kit / "macros"), str(rec), str(kit / "kit_plan.json"), tn, str(HERE), str(out)],
                   capture_output=True, text=True)
        if getattr(r, "returncode", 1) or not out.is_file():
            return False, "pic2 failed (rc %s): %s" % (getattr(r, "returncode", "?"), ((getattr(r, "stdout", "") or "") + (getattr(r, "stderr", "") or ""))[-200:])
        return install_evidence(kit, out)


def install_evidence(kit, produced):
    """<kit>/pg_die_obligation.json from PRODUCED, atomically and never over an existing file.  -> (ok, why)"""
    target = Path(kit) / PGC.OBLIGATION_NAME
    if target.exists():
        return False, "%s already exists: kept" % target
    tmp = target.with_name(target.name + ".tmp.%d" % os.getpid())
    shutil.copyfile(produced, tmp)
    os.replace(tmp, target)
    return True, ""


def ensure_die_pg(res, kit, odb, image, docker="docker", repo_receipts=None, writer=None, runner=subprocess.run):
    """-> res judged against the evidence the flow produced (with a `die_pg_flow` list of what it did / why it stopped), or res itself when it is not a die-obligations-only result.
    WRITER(res, kit, odb) -> (ok, why) replaces the real DEF + pic2 step (tests)."""
    if not is_die_only(res) or not kit or not Path(kit).is_dir():
        return res
    notes = []
    bad = binding_problem(kit)
    if bad:
        return dict(res, die_pg_flow=[bad])
    if not ((res.get("die_obligation_binding") or {}).get("plan_sha256")):
        return dict(res, die_pg_flow=["the stored PG result carries an EMPTY plan binding (the kit binding files were missing when the check ran): re-run the check now that they exist; evidence cannot be bound to a plan"])
    copied, kept = stage_receipts(kit, repo_receipts)
    if copied:
        notes.append("staged supply_join receipt(s) into the kit: %s" % ", ".join(copied))
    if kept:
        notes.append("kit receipt(s) differ from the repo's and were kept: %s" % ", ".join(kept))
    miss = masters_without_receipt(res, kit)
    if miss:
        return dict(res, die_pg_flow=notes + ["no supply-join receipt for %s: the die obligations stay unproven" % ", ".join(miss)])
    if not Path(evidence_path(kit)).is_file():
        try:
            ok, why = writer(res, kit, odb) if writer else run_pic2(res, kit, odb, image, docker, runner)
        except Exception as e:  # noqa: BLE001 - the flow never raises into the record: no evidence = NOT-ROUTED as before
            ok, why = False, "%s: %s" % (type(e).__name__, str(e)[:160])
        if not ok:
            return dict(res, die_pg_flow=notes + ["die evidence not written: %s" % why])
        notes.append("wrote %s (DEF + pic2.py)" % PGC.OBLIGATION_NAME)
    return dict(PGC.apply_obligation(res, kit), die_pg_flow=notes + ["judged against the evidence and receipts"])

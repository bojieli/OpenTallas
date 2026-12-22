"""DIE-PG-FLOW 12-22 (COORD, S81-OVFSTOP-10's by-hand sequence on t1x / lepe_nh_mus): the stage-1 flow writes the die-level PG evidence itself.

A routed block whose PG check ends with ONLY die obligations (terminal-carrying supply islands of a hard macro, e.g. the 62 M7 stripes of ot_s81sl_capc5r) is NOT-ROUTED until
(a) die-level evidence <kit>/pg_die_obligation.json (opentallas.pg_die_obligation.v1) ties them, and (b) the macro's supply-join receipt joins the stripes that cannot be tied alone.
Both used to be made by hand on every unit.  ensure_die_pg() does, in order, and only for a result that really is "die obligations only" (no blocking defect beside it):
  1. the kit's binding files (kit_plan.json, kit_env_provenance.json) must exist BEFORE the check: the stored result binds the plan sha at check time; missing -> a note, nothing written
  2. the supply_join receipts are staged into <kit>/supply_join/ from where the tool RUNS: tools/die_plan/supply_join/ of this tool dir, of the rt tree $OT_RT_CURRENT names (set by the CALLER; NO built-in default path: a kit script that names an absolute path outside the kit stops kit_wave's SELFCONT check, KIT_NOT_SELF_CONTAINED),
     and last the repo's physical/ (a full checkout only: rt's sparse cone has no physical/); a different file already in the kit is kept, never overwritten
  3. every macro master of the obligations must have a receipt, else a note and nothing is written (the 62 islands stay unproven: NOT-ROUTED, as before)
  4. no (or stale) evidence: the routed database's sha256 must equal the PG result's; a DEF is written from it (docker, database mounted read only) and PROVEN COMPLETE (the same docker step
     prints the block's instance / net counts, the DEF must end with END DESIGN and its COMPONENTS / NETS headers must equal those counts: OpenROAD reports no error for a full disk); pic2.py
     (sha256 pinned at run time) writes evidence that must name this database and carry routing; it is installed atomically, only after all of that
  5. pg_connectivity.apply_obligation() judges it all (receipt join, plan binding, database sha): PASS-WITH-DIE-OBLIGATION or FAIL as before; evidence this run wrote that does not end in
     PASS-WITH-DIE-OBLIGATION is DELETED (no false evidence is ever kept).
Nothing here can turn a failing check into a pass: the judge is the existing one; every error of the flow leaves the measured result as it was, with a note."""
import fcntl
import hashlib
import json
import mmap
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pg_connectivity as PGC  # noqa: E402

BINDING_FILES = ("kit_plan.json", "kit_env_provenance.json")
PIC2 = HERE / "pic2.py"
PIC2_SHA256 = "fcebb1304a40971e0ef520b23e09388581dadb136968d294e9c8abaf7dabeae8"      # S81-DSDV-XSTREET pic2.py, reviewed; checked before every run
DEF_MEM_GB, DEF_CPUS = 40, 4
# What OpenROAD's DEF writer puts under NETS and SPECIALNETS (measured with the real tool, epyc14 image 16470cea1d34, small databases AND the real S81 units lepw_mus t1 / p6B):
#   SPECIALNETS = every special net (isSpecial), with or without special wiring;
#   NETS        = every non-special net PLUS every special net that has at least one INSTANCE terminal that is not marked special (cells added late, e.g. the rtap_clk taps, connect VDD / VSS
#                 that way: lepw_mus t1 has 84 per net, header 615545 = 615543 signal + 2).  A non-special BTERM on a special net does not move it into NETS.
# The marker is printed AFTER write_def: a write that died prints none.
WDEF_TCL = ("read_db /in/base.odb\nset b [ord::get_db_block]\nset n 0\nset sn 0\n"
            "foreach x [$b getNets] {\n"
            "  if {[$x isSpecial]} {\n    incr sn\n    foreach it [$x getITerms] { if {![$it isSpecial]} { incr n; break } }\n  } else { incr n }\n"
            "}\n"
            "write_def /pg/base.def\n"
            "puts \"WDEF_DONE comps [llength [$b getInsts]] nets $n snets $sn\"\n")
WDEF_DONE = re.compile(r"^WDEF_DONE comps (\d+) nets (\d+) snets (\d+)\s*$", re.M)


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def receipt_sources():
    """directories the receipts are staged from, in order: this tool dir's supply_join/, the rt tree $OT_RT_CURRENT names (only when the caller set it), the repo's physical/ (full checkouts only).
    The shipped file carries no absolute path of its own; with the variable unset only its own supply_join/ is searched and a missing receipt fails by name (masters_without_receipt)"""
    out = [HERE / PGC.RECEIPT_DIR]
    rt = (os.environ.get("OT_RT_CURRENT") or "").strip()
    if rt:
        out.append(Path(rt) / "tools" / "die_plan" / PGC.RECEIPT_DIR)
    return out + [HERE.parents[1] / "physical" / "die_plan" / PGC.RECEIPT_DIR]


def is_die_only(res):
    """a result whose only open item is its die obligations (what apply_obligation judges): no blocking defect, not NOT RUN"""
    return bool(isinstance(res, dict) and res.get("die_obligations") and res.get("die_obligation_only") and res.get("verdict") != "NOT RUN"
                and not res.get("blocking") and not res.get("blocking_defects"))


def binding_problem(kit):
    """'' when the kit's binding files exist (the PG check stores the plan binding from them), else what is missing"""
    miss = [n for n in BINDING_FILES if not (Path(kit) / n).is_file()]
    return ("kit binding file(s) missing before the PG check: %s (restore them from the generating kit, sha-equal: without them the stored binding is empty and every evidence fails)"
            % ", ".join(miss)) if miss else ""


def stage_receipts(kit, repo_dir=None):
    """copy the supply_join receipts (the first source dir that has them; REPO_DIR overrides the list) into <kit>/supply_join/; -> (copied names, kept names whose file differs)"""
    srcs = [Path(repo_dir)] if repo_dir is not None else receipt_sources()
    dst = Path(kit) / PGC.RECEIPT_DIR
    copied, kept = [], []
    seen = set()
    for src in srcs:
        if not src.is_dir():
            continue
        for f in sorted(src.glob("*.json")):
            if f.name in seen:
                continue
            seen.add(f.name)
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


def evidence_for_other_db(path, res):
    """'' when the evidence file names the database of RES (or cannot be read: the judge decides), else its sha prefix (a superseded database's evidence)"""
    try:
        got = json.loads(Path(path).read_text()).get("record_odb_sha256")
    except (OSError, ValueError, AttributeError):
        return ""
    return str(got)[:12] if got is not None and got != res.get("odb_sha256") else ""


def _section_statements(path, sec, chunk=1 << 26):
    """-> the number of statements (lines whose first non-blank characters are "- ") between the "<sec> <n> ;" header line and the "END <sec>" line of the DEF, or None when the section is not
    there.  Read in 64 MB chunks cut at line ends (the real DEFs are 1.6 GB).  OpenROAD indents statements by four blanks; their continuation lines start with "+" and are not counted"""
    start_re = re.compile(rb"^" + sec.encode() + rb" \d+ ;[^\n]*\n", re.M)
    end_re = re.compile(rb"^END " + sec.encode() + rb"[ \t]*$", re.M)
    stmt_re = re.compile(rb"^[ \t]*- ", re.M)
    n, inside, left = 0, False, b""
    with open(path, "rb") as fh:
        while True:
            data = fh.read(chunk)
            buf = left + data
            if not data:
                seg, left = buf + (b"\n" if buf and not buf.endswith(b"\n") else b""), b""
            else:
                cut = buf.rfind(b"\n")
                if cut < 0:
                    left = buf
                    continue
                seg, left = buf[:cut + 1], buf[cut + 1:]
            if not inside:
                m = start_re.search(seg)
                if m:
                    inside, seg = True, seg[m.end():]
            if inside:
                e = end_re.search(seg)
                if e:
                    return n + len(stmt_re.findall(seg[:e.start()]))
                n += len(stmt_re.findall(seg))
            if not data:
                return None


def def_complete(path, comps, nets, snets=0):
    """-> (ok, why): the DEF ends with END DESIGN and its COMPONENTS / NETS / SPECIALNETS headers equal the counts the writing step printed (signal nets and special nets apart; a missing
    SPECIALNETS section counts 0); a cut-short file has no trailer"""
    p = Path(path)
    try:
        size = p.stat().st_size
        if size < 64:
            return False, "DEF is %d bytes" % size
        with open(p, "rb") as fh:
            fh.seek(max(0, size - 4096))
            tail = fh.read().decode(errors="replace")
        if not re.search(r"END DESIGN\s*$", tail):
            return False, "DEF has no END DESIGN trailer (cut short?)"
        with open(p, "rb") as fh, mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ) as mm:
            c, n, sp = re.search(rb"\nCOMPONENTS (\d+) ;", mm), re.search(rb"\nNETS (\d+) ;", mm), re.search(rb"\nSPECIALNETS (\d+) ;", mm)
            hc, hn, hs = (int(c.group(1)) if c else None), (int(n.group(1)) if n else None), (int(sp.group(1)) if sp else 0)          # read while the map is open
        if hc is None or hn is None:
            return False, "DEF has no COMPONENTS / NETS header"
        if hc != comps or hn != nets or hs != snets:
            return False, "DEF header says %d components / %d nets / %d special nets, the database has %d / %d / %d" % (hc, hn, hs, comps, nets, snets)
        for sec, hdr in (("COMPONENTS", hc), ("SPECIALNETS", hs if sp else None), ("NETS", hn)):                  # the body must hold as many statements as its header says
            if hdr is None:
                continue
            got = _section_statements(p, sec)
            if got != hdr:
                return False, "DEF %s body holds %s statements, its header says %d" % (sec, "an unreadable number of" if got is None else got, hdr)
    except (OSError, ValueError) as e:
        return False, "DEF unreadable: %s" % e
    return True, ""


def write_def(odb, work, image, docker="docker", runner=subprocess.run):
    """routed database -> <work>/base.def and PROVEN COMPLETE (def_complete against the counts the docker step prints); the database is mounted read only.  -> (ok, why)"""
    work = Path(work).resolve()                                    # docker -v wants absolute host paths
    (work / "in").mkdir(parents=True, exist_ok=True)
    base = work / "in" / "base.odb"
    src = os.path.realpath(odb)                                       # a symlinked database: the real file
    if os.path.lexists(base):
        os.unlink(base)                                               # never read a database left in the work dir by something else: it is always the judged file
    try:
        os.link(src, base)
    except OSError:
        shutil.copy2(src, base)
    (work / "wdef.tcl").write_text(WDEF_TCL)
    try:
        dk = shlex.split(docker) if isinstance(docker, str) else list(docker)       # SIGNOFF_DOCKER may be several words ("sudo docker")
    except ValueError:
        dk = [docker]
    cmd = dk + ["run", "--rm", "--memory=%dg" % DEF_MEM_GB, "--cpus=%d" % DEF_CPUS, "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/in:ro" % (work / "in"),
                "-v", "%s:/pg" % work, image, "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init", "-exit", "/pg/wdef.tcl"]
    r = runner(cmd, capture_output=True, text=True)
    out = (getattr(r, "stdout", "") or "") + (getattr(r, "stderr", "") or "")
    (work / "wdef.log").write_text(out)
    if getattr(r, "returncode", 1):
        return False, "write_def failed (rc %s)" % getattr(r, "returncode", "?")
    if not (work / "base.def").is_file():
        return False, "write_def wrote no DEF"
    m = WDEF_DONE.search(out)
    if not m:
        return False, "write_def did not print its done marker with the block counts (log %s)" % (work / "wdef.log")
    ok, why = def_complete(work / "base.def", int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return (True, "") if ok else (False, "write_def: " + why)


def run_pic2(res, kit, odb, image, docker="docker", runner=subprocess.run):
    """the real evidence writer: DEF + pic2.py -> <kit>/pg_die_obligation.json (installed only after every check).  -> (ok, why)"""
    kit = Path(kit)
    want = res.get("odb_sha256")
    if not (isinstance(want, str) and re.fullmatch(r"[0-9a-f]{64}", want)):
        return False, "the PG result carries no database sha256: evidence cannot be bound to a database"
    if not Path(odb).is_file() or _sha(os.path.realpath(odb)) != want:
        return False, "the routed database is not the one the PG result judged (sha256 differs)"
    tn = PGC.kit_binding(kit)["block_type"]
    if not tn:
        return False, "the kit names no block type (freeze.json / kit_topology.json)"
    for need in (kit / "stack13.lef", kit / "macros", PIC2, HERE / "die_pg_stack14.py"):
        if not need.exists():
            return False, "missing %s" % need
    if _sha(PIC2) != PIC2_SHA256:
        return False, "pic2.py is not the reviewed file (sha256 %s)" % _sha(PIC2)[:12]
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
        if getattr(r, "returncode", 1) != 0:
            return False, "pic2 failed (rc %s): %s" % (getattr(r, "returncode", "?"), ((getattr(r, "stdout", "") or "") + (getattr(r, "stderr", "") or ""))[-200:])
        if not out.is_file():
            return False, "pic2 wrote no evidence"
        try:
            ev = json.loads(out.read_text())
            stats = ev.get("def_stats") or {}
        except (OSError, ValueError, AttributeError):
            return False, "pic2 evidence is not readable JSON"
        if ev.get("record_odb_sha256") != want:
            return False, "pic2 evidence does not name the judged database"
        if not (isinstance(stats, dict) and sum(int(stats.get(k) or 0) for k in ("seg", "via", "srect")) > 0):
            return False, "pic2 read no routing from the DEF of a routed block (def_stats %s)" % stats
        return install_evidence(kit, out)


def install_evidence(kit, produced):
    """<kit>/pg_die_obligation.json from PRODUCED, atomically (tmp + rename in the kit) and never over an existing file.  -> (ok, why)"""
    target = Path(kit) / PGC.OBLIGATION_NAME
    if target.exists():
        return False, "%s already exists: kept" % target
    tmp = target.with_name(target.name + ".tmp.%d" % os.getpid())
    try:
        shutil.copyfile(produced, tmp)
        os.replace(tmp, target)
    finally:
        if tmp.exists():
            tmp.unlink()
    return True, ""


def ensure_die_pg(res, kit, odb, image, docker="docker", repo_receipts=None, writer=None, runner=subprocess.run):
    """-> res judged against the evidence the flow produced (with a `die_pg_flow` list of what it did / why it stopped), or res itself when it is not a die-obligations-only result.
    WRITER(res, kit, odb) -> (ok, why) replaces the real DEF + pic2 step (tests).  Never raises: any error leaves the measured result as it was, with a note."""
    if not is_die_only(res) or not kit or not Path(kit).is_dir():
        return res
    try:
        with open(Path(kit) / ".die_pg_flow.lock", "a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)                           # two stage-1 runs of one kit never write the evidence at once
            return _ensure(res, kit, odb, image, docker, repo_receipts, writer, runner)
    except Exception as e:  # noqa: BLE001 - a read-only kit, a full disk ...: the measured result stays, NOT-ROUTED as before
        return dict(res, die_pg_flow=["die PG flow failed before judging: %s: %s" % (type(e).__name__, str(e)[:160])])


def _ensure(res, kit, odb, image, docker, repo_receipts, writer, runner):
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
        notes.append("kit receipt(s) differ from the shipped ones and were kept: %s" % ", ".join(kept))
    miss = masters_without_receipt(res, kit)
    if miss:
        return dict(res, die_pg_flow=notes + ["no supply-join receipt for %s (looked in %s%s): the die obligations stay unproven" % (", ".join(miss), ", ".join(str(s) for s in receipt_sources()),
                                                   "" if (os.environ.get("OT_RT_CURRENT") or "").strip() else "; OT_RT_CURRENT is not set and this tool does not run from an rt tree: this kit was copied before supply_join/ shipped with the bundle, refresh its tool bundle (signoff.py copy_signoff_bundle)")])
    path = Path(evidence_path(kit))
    wrote = False
    if path.is_file():
        other = evidence_for_other_db(path, res)
        if other:                                                       # evidence of a superseded database: moved aside, never judged for this one
            aside = path.with_name(path.name + ".stale-" + other[:8])
            if not aside.exists():
                os.replace(path, aside)
            notes.append("existing evidence is for database %s, not this one: moved to %s" % (other, aside.name))
    if not path.is_file():
        try:
            ok, why = writer(res, kit, odb) if writer else run_pic2(res, kit, odb, image, docker, runner)
        except Exception as e:  # noqa: BLE001 - the flow never raises into the record: no evidence = NOT-ROUTED as before
            ok, why = False, "%s: %s" % (type(e).__name__, str(e)[:160])
        if not ok:
            return dict(res, die_pg_flow=notes + ["die evidence not written: %s" % why])
        wrote = True
        notes.append("wrote %s (DEF + pic2.py)" % PGC.OBLIGATION_NAME)
    judged = PGC.apply_obligation(res, kit)
    if wrote and judged.get("verdict") != PGC.PASS_DIE:
        try:
            Path(evidence_path(kit)).unlink()                           # no false evidence is kept: a later run starts clean
        except OSError:
            pass
        notes.append("the evidence this run wrote did not pass the judge and was deleted")
    return dict(judged, die_pg_flow=notes + ["judged against the evidence and receipts"])

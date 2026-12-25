#!/usr/bin/env python3
"""stage_db_resume (TOOL-LIFECYCLE 12-04): resume a dead job from the stage database it left behind.

A wave job that is killed (watchdog, SIGTERM, host reboot) leaves its kit dir with every finished stage database
(4_cts.odb, 5_1_grt.odb ...) in a sealed job dir that nobody resumes: the wave's resume (kit_resume.py) starts from a NEW
attempt of the same item and compares the new kit with the previous attempt's checkpoint, and an in-place restart only
works inside the job dir that is gone.  This tool is the missing entry for a surviving database:

  inspect SRC                    SRC = the dead job's work dir (or job dir).  Liveness (the job lock, a running container),
                                 the checkpoint (which steps completed and passed), the database of each step with size and
                                 sha256.  Never writes.
  prepare SRC DEST [--db cts|grt] [--runner FILE] [--image TAG] [--set VAR=VAL ...] [--goal grt]
                                 stage a fresh kit DEST/gen/<name> (kit inputs only) plus DEST/gen/run_kit.sh, decide with
                                 kit_resume.decide() whether the saved databases are reusable for that kit, link / copy the
                                 reused step outputs into DEST/gen/<name>/run and write resume.json.  --image / --set model
                                 a tool or knob change (the new kit under another image tag, an added config variable); a
                                 regenerated kit is DEST/gen/<name> put in place before prepare is called with --kit NEW.
                                 Refuses, naming the first changed input, when the requested database is not reusable.
  verify DEST                    after the run: the reused files are unchanged, the source database is unchanged, the goal
                                 step's output exists and its log has no error line.

The decision is kit_resume's per-step fingerprint: only the inputs that a step READS decide whether that step's database is
reusable (an image tag is read through the patch series, a comment-only edit is inert).  Gates and proofs re-run on every
launch.  Any doubt = refuse (the caller rebuilds); nothing here deletes or writes the source.  Stdlib only, no heavy compute: the
run itself is `ot-run ... run_kit.sh DEST/gen/<name> <goal>` (printed by prepare).
"""
import argparse
import fcntl
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_resume as KR  # noqa: E402

SCHEMA = "opentallas.stage_db_resume.v1"
RECORD = "salvage.json"
QUIET_S = 120                 # a database newer than this may still be written
COPY_SKIP_TOP = set(KR.SKIP_TOP) | {"orfs_image.json", "resume_decision.json", "resume_auto_none.json", ".kit_resume_inputs.json"}


class Refused(Exception):
    pass


def kit_dir(src):
    """SRC is a kit dir (config.mk) or a sealed job dir (J/work)"""
    src = os.path.abspath(src)
    for k in (src, os.path.join(src, "work")):
        if os.path.isfile(os.path.join(k, "config.mk")):
            return k
    raise Refused(f"{src}: no config.mk (not a kit or a job dir)")


def job_dir(K):
    """the sealed job dir of a kit (.../<job>/work), else None"""
    j = os.path.dirname(K)
    return j if os.path.basename(K) == "work" and os.path.isdir(os.path.join(j, ".ot-job")) else None


def live_reasons(K):
    """-> [why the source may still be running]; empty = dead.  The job lock is an flock held for the job's whole life; a
    container started by the job carries the label ot-job.dir=<job dir>; any process with the kit as its cwd or argument."""
    why = []
    J = job_dir(K)
    if J:
        lk = os.path.join(J, ".ot-job", "lock")
        try:
            fd = os.open(lk, os.O_RDWR)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.flock(fd, fcntl.LOCK_UN)
            except OSError:
                why.append(f"job lock {lk} is held")
            finally:
                os.close(fd)
        except OSError:
            pass
        try:
            p = subprocess.run(["docker", "ps", "-q", "--filter", f"label=ot-job.dir={J}"], capture_output=True, text=True, timeout=30)
            if p.stdout.strip():
                why.append("a container of the job is running")
        except (OSError, subprocess.SubprocessError):
            pass
    me = {os.getpid(), os.getppid()}
    kk = os.path.abspath(K)
    try:
        for pid in filter(str.isdigit, os.listdir("/proc")):
            if int(pid) in me:
                continue
            try:
                cwd = os.readlink(f"/proc/{pid}/cwd")
                cmd = open(f"/proc/{pid}/cmdline", "rb").read().replace(b"\0", b" ").decode(errors="replace")
            except OSError:
                continue
            if cwd == kk or cwd.startswith(kk + "/") or (kk in cmd and ("run_kit.sh" in cmd or "openroad" in cmd or "yosys" in cmd)):
                why.append(f"process {pid} works in the kit")
                break
    except OSError:
        pass
    return why


def sha256(p):
    return KR.sha256_file(p)


def find_runner(K):
    """the run_kit.sh the checkpoint was built with: beside the kit (wave layout), else the sealed job's input"""
    c = os.path.join(os.path.dirname(os.path.abspath(K)), "run_kit.sh")
    if os.path.isfile(c):
        return c
    J = job_dir(os.path.abspath(K))
    for p in sorted(glob.glob(os.path.join(J or "/nonexistent", "in", "*"))):
        if os.path.isfile(p) and KR.MARKER.encode() in open(p, "rb").read():
            return p
    for p in sorted(glob.glob(os.path.join(J or "/nonexistent", "in", "*"))):
        if os.path.isfile(p) and open(p, "rb").read(64).startswith(b"#!/bin/bash") and b"GENERATED by gen.py phys" in open(p, "rb").read(400):
            return p
    return None


def inspect(src, with_sha=True):
    K = kit_dir(src)
    ck = KR.checkpoint(K)
    out = {"schema": SCHEMA, "kit": K, "job": job_dir(K), "live": live_reasons(K), "upto": ck.get("upto"), "base": ck.get("base"),
           "steps": {}, "runner": find_runner(K), "image": KR.image_tag(K), "time": time.time()}
    for s, st in (ck.get("steps") or {}).items():
        row = {"complete": st.get("complete"), "passed": st.get("passed"), "why": st.get("why"), "dbs": {}}
        for n in KR.STEP_OUT[s]:
            if not n.endswith(".odb") or n not in st.get("outputs", {}):
                continue
            p = os.path.join(K, ck["base"], n)
            size, mt = st["outputs"][n]
            row["dbs"][n] = {"path": p, "size": size, "mtime": mt, "sha256": sha256(p) if with_sha and row["complete"] and row["passed"] else None,
                             "quiet": time.time() - mt > QUIET_S}
        out["steps"][s] = row
    return out


def stage_kit(src, dest):
    """copy the kit INPUT files of src into dest: the list gen recorded (K/.kw_inputs.json, the wave's own definition of a kit input), else
    every file outside run/ (kit_resume.input_files).  Large intermediates a run left in the kit dir (pre-repair databases) are not inputs.
    The record travels with them so the new kit's manifest sees the same file set.  Copies, never links: the flow cannot write through to
    the source.  -> n files"""
    files, basis = KR.input_files(src)
    n = 0
    for rel in files:
        if rel in COPY_SKIP_TOP or os.path.basename(rel).startswith(KR.KWRS_MARKER):
            continue
        a, b = os.path.join(src, rel), os.path.join(dest, rel)
        if os.path.islink(a) or not os.path.isfile(a):
            continue
        os.makedirs(os.path.dirname(b), exist_ok=True)
        shutil.copy2(a, b)
        n += 1
    if basis == "recorded":
        shutil.copy2(os.path.join(src, KR.INPUTS_FILE), os.path.join(dest, KR.INPUTS_FILE))
    return n


def apply_overrides(K, image=None, sets=()):
    if image:
        with open(os.path.join(K, "orfs_image"), "w") as f:
            f.write(image + "\n")
    if sets:
        with open(os.path.join(K, "config.mk"), "a") as f:
            for kv in sets:
                k, _, v = kv.partition("=")
                f.write(f"export {k} = {v}\n")


def prepare(src, dest, db="cts", goal="grt", runner=None, image=None, sets=(), kit=None, now=None):
    """-> record.  Raises Refused with the reason when the database is not reusable."""
    K = kit_dir(src)
    ins = inspect(K, with_sha=True)
    if ins["live"]:
        raise Refused("source may still be running: " + "; ".join(ins["live"]))
    if db not in KR.STEP_OUT or db not in ("place", "cts", "grt"):
        raise Refused(f"--db {db}: one of place, cts, grt")
    st = ins["steps"].get(db) or {}
    if not (st.get("complete") and st.get("passed")):
        raise Refused(f"the {db} database is not complete and clean in the source: {st.get('why') or 'missing'}")
    for n, d in st["dbs"].items():
        if not d["size"]:
            raise Refused(f"{n} is empty")
        if not d["quiet"]:
            raise Refused(f"{n} was written less than {QUIET_S} s ago")
    old_runner = runner or ins["runner"]
    if not old_runner or not os.path.isfile(old_runner):
        raise Refused("the runner the checkpoint was built with is not found (pass --runner)")
    name = os.path.basename(K) if os.path.basename(K) != "work" else (os.path.basename(job_dir(K)).rsplit("-route-", 1)[0].rsplit("-place-", 1)[0])
    dest = os.path.abspath(dest)
    newK = os.path.join(dest, "gen", name)
    if os.path.exists(newK):
        raise Refused(f"{newK} exists: a salvage starts from a fresh kit")
    os.makedirs(os.path.join(dest, "gen"))
    try:
        if kit:                                     # a regenerated kit (another rt): its own inputs, the old run is only a checkpoint source
            shutil.copytree(kit, newK, ignore=shutil.ignore_patterns("run", "__pycache__", "resume.json", ".kwrs_done.*"))
            n_files = sum(len(f) for _, _, f in os.walk(newK))
        else:
            n_files = stage_kit(K, newK)
        apply_overrides(newK, image, sets)
        new_runner = os.path.join(dest, "gen", "run_kit.sh")
        shutil.copy2(old_runner, new_runner)
        old = KR.manifest(K, runner=old_runner, image=KR.image_tag(K))
        new = KR.manifest(newK, runner=new_runner, image=KR.image_tag(newK), with_checkpoint=False)
        if old.get("error") or new.get("error"):
            raise Refused(f"manifest: {old.get('error') or new.get('error')}")
        # the named database is the LAST reused one: the run restarts at the step after it even when the source got further
        # (a dead route job: its grt database is not the proof of this restart, the cts one is)
        dec = KR.decide(new, old, allow_nochange=True, latest_start=KR.STEPS[KR.IDX[db] + 1])
        if dec["decision"] != "resume":
            raise Refused(f"kit_resume decision {dec['decision']}: {dec['why']}")
        if db not in dec["reuse"]:
            ch = [f"{k} {n} (reads at {c})" for c, k, n in dec["changed"] if c != KR.GATE][:6]
            raise Refused(f"the {db} database is not reusable: the new kit restarts at {dec['start']}; changed: {', '.join(ch) or dec['why']}")
        if KR.IDX[goal] < KR.IDX[dec["start"]]:
            raise Refused(f"goal {goal} is before the restart step {dec['start']}")
        meta = {"host": os.uname().nodename, "kit": K, "attempt": None, "attempt_dir": K, "checkpoint": old.get("checkpoint"),
                "same_host": True, "relay": None}
        rec = KR.apply(newK, K, dec, meta)
    except Exception:
        shutil.rmtree(dest, ignore_errors=True)
        raise
    out = {"schema": SCHEMA, "source": K, "job": ins["job"], "kit": newK, "runner": new_runner, "goal": goal, "db": db,
           "start": dec["start"], "reuse": dec["reuse"], "why": dec["why"], "changed": dec["changed"][:40], "n_inputs": n_files,
           "image_old": old["image"].get("image"), "image_new": new["image"].get("image"),
           "source_db": {n: {k: d[k] for k in ("size", "mtime", "sha256")} for n, d in st["dbs"].items()},
           "applied": {k: rec.get(k) for k in ("n_link", "n_copy", "bytes_link", "bytes_copy")}, "time": now or time.time(),
           "run": f"ot-run --mem 48 --threads 8 --dir {dest} -- bash {new_runner} {newK} {goal} 48 8"}
    with open(os.path.join(dest, RECORD), "w") as f:
        json.dump(out, f, indent=1)
    return out


def verify(dest):
    """-> (ok, [problems], facts) after the run"""
    rec = json.load(open(os.path.join(dest, RECORD)))
    K, probs, facts = rec["kit"], [], {}
    probs += [f"reused file changed: {x}" for x in KR.verify(K, rec["source"])]
    for n, d in rec["source_db"].items():
        p = os.path.join(rec["source"], "run", "results", "asap7")
        hits = glob.glob(os.path.join(p, "*", "base", n))
        if hits and d.get("sha256") and sha256(hits[0]) != d["sha256"]:
            probs.append(f"source database {n} changed")
    ck = KR.checkpoint(K)
    goal = rec["goal"]
    st = (ck.get("steps") or {}).get(goal) or {}
    facts["upto"] = ck.get("upto")
    if not (st.get("complete") and st.get("passed")):
        probs.append(f"goal step {goal} is not complete and clean in the resumed kit: {st.get('why') or 'missing'}")
    else:
        facts["goal_outputs"] = st["outputs"]
        facts["after_source"] = all(v[1] > rec["time"] for v in st["outputs"].values())
        if not facts["after_source"]:
            probs.append(f"the {goal} outputs predate the salvage (reused, not produced by this run)")
    return not probs, probs, facts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("inspect")
    a.add_argument("src")
    a.add_argument("--no-sha", action="store_true")
    a = sub.add_parser("prepare")
    a.add_argument("src")
    a.add_argument("dest")
    a.add_argument("--db", default="cts")
    a.add_argument("--goal", default="grt")
    a.add_argument("--runner")
    a.add_argument("--image")
    a.add_argument("--set", dest="sets", action="append", default=[])
    a.add_argument("--kit", help="a regenerated kit dir to resume into (its own inputs); default = the source's inputs")
    a = sub.add_parser("verify")
    a.add_argument("dest")
    a = ap.parse_args(argv)
    if a.cmd == "inspect":
        print(json.dumps(inspect(a.src, with_sha=not a.no_sha), indent=1))
        return 0
    if a.cmd == "prepare":
        try:
            print(json.dumps(prepare(a.src, a.dest, a.db, a.goal, a.runner, a.image, a.sets, a.kit), indent=1))
        except Refused as e:
            print(f"STAGE_DB_RESUME_REFUSED {e}", file=sys.stderr)
            return 3
        return 0
    ok, probs, facts = verify(a.dest)
    print(json.dumps({"ok": ok, "problems": probs, "facts": facts}, indent=1))
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(main())

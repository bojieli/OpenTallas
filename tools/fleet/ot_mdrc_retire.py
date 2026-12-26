#!/usr/bin/env python3
"""ot_mdrc_retire (OPS-LANE 12-15, COORD disk-floor investigation on intel3): per-job retirement of MERGED-DRC/out/drc/<job> (klayout
scratch + merged.gds) and MERGED-DRC/rec/<job> (routed .odb/.def) scratch copies once that SPECIFIC job's result is durably recorded
elsewhere, instead of waiting on the lane-wide .ot-keep-until marker that protects the whole out/ or rec/ entry.

Why this is a separate tool and not a shorter keep-until window: ot-sweep (tools/fleet/ot_sweep.py) only ever evaluates one entry per lane
(<lane>/<entry>, e.g. MERGED-DRC/out as ONE unit of ~900 GB) -- it never looks inside out/drc/<job> or rec/<job>.  A single .ot-keep-until
marker on that whole entry is therefore the only thing standing between it and a one-shot deletion of everything inside, done and
in-progress alike; shortening ITS window does not free individual finished jobs sooner, it only makes that all-or-nothing event happen
sooner (or, if renewed -- as observed happening continuously -- never).  This tool instead walks the per-job dirs directly, one level
below where ot-sweep looks, so the lane-level marker never applies to it and a per-job decision can be made safely.

A job dir is a retirement CANDIDATE only when a POSITIVE, FRESH record says its result is durable elsewhere:
  out/drc/<job>: <job>/record.json's own "odb_sha256" field must appear in the hub-built merged_drc_recorded.txt (a DECIDED
    row (PASS or FAIL) of lanes/MERGED-DRC.tsv counts.  UNVERIFIABLE / ERROR rows do NOT: no verdict was reached, so the klayout
    scratch + merged.gds is what a post-mortem or re-run needs, and merged_drc_recorded.py never lists their sha).
  rec/<job>: the job's own *.odb file is hashed directly (sha256, cached by path+size+mtime+inode so a finished file is never re-hashed) and
    must appear in exported_records.txt (the auto_export INDEX ledger: every AGIdock INDEX ODB sha, NOT proof that archive bytes exist -- an
    RTX-FULL-AGI-META row is listed with no DB copy anywhere; ARCHIVED-BYTES 12-16).  A COUNTED database is still refused at delete time by
    ot_delete_guard.counted_db_refusal, which releases only shas whose archive bytes were verified (archived_dbs.txt).
record.json missing / unreadable / without a 64-hex odb_sha256, or no matching *.odb file, means KEEP: this tool never guesses an identity.
A missing or stale durable-record list (merged_drc_recorded.txt / exported_records.txt, "# built <epoch>" header older than its max-age)
means KEEP for every candidate it would have gated: fail closed, same convention as ot_delete_guard.load_exported/load_counted.

Every candidate still goes through ot-delete (the guard: running process / container, the recent-write blind spot, symlink, sealed
source, too-shallow); a SKIP there is final, exactly as in ot_sweep.py / ot_wave_retire.py.  Dry unless --apply.

usage: ot_mdrc_retire.py --lane-root /srv/opentallas-scratch2/claude/MERGED-DRC --ot-delete PATH
       [--merged-drc-recorded F] [--exported F] [--odb-sha-cache F] [--log F] [--max-seconds 3000] [--apply]
"""
import argparse, json, os, re, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python3 -I drops the script dir; every import below must still resolve
import ot_delete_guard as G

ODB_RX = re.compile(r"[0-9a-f]{64}")
MERGED_DRC_MAX_AGE_H = float(os.environ.get("OT_MDRC_RETIRE_MAX_AGE_H", "48"))


def _jobdirs(d):
    try:
        return sorted(os.path.join(d, n) for n in os.listdir(d)
                       if os.path.isdir(os.path.join(d, n)) and not os.path.islink(os.path.join(d, n)))
    except OSError:
        return []


def out_drc_candidates(lane_root):
    return _jobdirs(os.path.join(lane_root, "out", "drc"))


def rec_candidates(lane_root):
    return _jobdirs(os.path.join(lane_root, "rec"))


def record_odb_sha(job_dir):
    """-> the job's own odb_sha256 from <job_dir>/record.json, or None (missing / unreadable / malformed: never guessed)"""
    try:
        with open(os.path.join(job_dir, "record.json")) as f:
            v = json.load(f).get("odb_sha256")
    except (OSError, ValueError, AttributeError):
        return None
    return v if isinstance(v, str) and ODB_RX.fullmatch(v) else None


def load_recorded(path, now=None, max_age_h=None):
    """-> set of recorded odb sha256 (lanes/MERGED-DRC.tsv rows with a PASS/FAIL verdict), or None when the list is missing, unreadable or older
    than max_age_h (callers fail closed): same convention as ot_delete_guard.load_exported / load_counted."""
    now = time.time() if now is None else now
    max_age_h = MERGED_DRC_MAX_AGE_H if max_age_h is None else max_age_h
    try:
        with open(path) as f:
            head = f.readline()
            m = re.match(r"# built (\d+)", head)
            if not m or now - int(m.group(1)) > max_age_h * 3600:
                return None
            return {ln.strip() for ln in f if ODB_RX.fullmatch(ln.strip())}
    except OSError:
        return None


def odb_file(job_dir, min_mb=1):
    """-> the job's routed database directly under job_dir (the first *.odb >= min_mb MB, by name), or None.  Not recursive: rec/<job>
    is a flat dir (*.odb, *.def, signoff.json); a nested layout fails safe (None -> keep) rather than guessing."""
    try:
        names = sorted(os.listdir(job_dir))
    except OSError:
        return None
    for n in names:
        if not n.endswith(".odb"):
            continue
        p = os.path.join(job_dir, n)
        try:
            if os.path.isfile(p) and not os.path.islink(p) and os.path.getsize(p) >= min_mb * (1 << 20):
                return p
        except OSError:
            continue
    return None


def _sha256_cached(p, cache):
    import hashlib
    st = os.lstat(p)
    key = "%s|%d|%d|%d" % (p, st.st_size, st.st_mtime_ns, st.st_ino)   # ino: a file replaced by rename never reuses a stale hash
    if key in cache:
        return cache[key]
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(8 << 20), b""):
            h.update(b)
    cache[key] = h.hexdigest()
    return cache[key]


def load_cache(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_cache(path, cache):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + ".tmp%d" % os.getpid()
        with open(tmp, "w") as f:
            json.dump(cache, f)
        os.replace(tmp, path)
    except OSError:
        pass


def classify_out_drc(job_dir, recorded):
    """-> (decision, reason).  decision is "delete-candidate" or "keep".

    A "keep" reason must be CONSTANT per cause, never per job: run() buckets the pass's kept dirs by reason, so a sha in the string
    would give the hourly summary one single-count key per job (a few hundred of them) instead of one count per cause, which is the
    only number an operator reads off it.  ot_wave_retire.classify() returns a constant reason for the same reason.  A
    "delete-candidate" reason may name the sha: it goes to the per-path log line, not into that histogram."""
    if recorded is None:
        return "keep", "merged_drc_recorded.txt missing, unreadable or stale (fail closed)"
    sha = record_odb_sha(job_dir)
    if sha is None:
        return "keep", "record.json missing, unreadable or has no odb_sha256"
    if sha not in recorded:
        return "keep", "odb not (yet) decided in lanes/MERGED-DRC.tsv"
    return "delete-candidate", "odb %s has a PASS/FAIL row in lanes/MERGED-DRC.tsv" % sha[:12]


def classify_rec(job_dir, exported, cache):
    """-> (decision, reason).  Hashes the job's own *.odb (cached): exported_records.txt holds ODB shas, never a path."""
    if exported is None:
        return "keep", "exported_records.txt missing, unreadable or stale (fail closed)"
    p = odb_file(job_dir)
    if p is None:
        return "keep", "no routed *.odb directly under this dir"
    try:
        sha = _sha256_cached(p, cache)
    except OSError as e:
        return "keep", "odb unreadable: %s" % (e.strerror or e)
    if sha not in exported:
        return "keep", "odb not in exported_records.txt"
    return "delete-candidate", "odb %s already exported/archived" % sha[:12]


def ot_delete(cmd, d, dry):
    a = [sys.executable, "-I", cmd] + (["--dry"] if dry else []) + [d]
    r = subprocess.run(a, capture_output=True, text=True, timeout=3600, env=dict(os.environ, OT_DELETE_CALLER="ot-mdrc-retire"))
    return ("SKIP" not in (r.stdout + r.stderr)) and r.returncode == 0


def du_mb(d):
    try:
        return int(subprocess.run(["du", "-sxm", d], capture_output=True, text=True, timeout=600).stdout.split()[0])
    except Exception:  # noqa: BLE001
        return 0


def run(a):
    t0 = time.time()
    recorded = load_recorded(a.merged_drc_recorded)
    exported = G.load_exported(a.exported) if a.exported else G.load_exported()
    cache = load_cache(a.odb_sha_cache)
    before = len(cache)
    tot = {"delete": 0, "mb": 0}
    kept = {}
    log = open(a.log, "a") if a.log else None

    def handle(d, classify):
        """Classify and act on one job dir.  The --max-seconds budget is checked BEFORE `classify` runs, not after: classify_rec()
        sha256-reads the job's whole routed .odb (hundreds of MB to several GB, and only cached once it has been read once), so
        evaluating it for every remaining candidate after the budget is gone would defeat the time bound outright and pile unbounded
        read I/O onto a host that is already under disk pressure -- which is exactly when this tool runs."""
        if time.time() - t0 > a.max_seconds:
            kept["time-budget"] = kept.get("time-budget", 0) + 1
            return
        dec, why = classify(d)
        if dec == "keep":
            kept[why] = kept.get(why, 0) + 1
            return
        if not ot_delete(a.ot_delete, d, True):
            kept["guard"] = kept.get("guard", 0) + 1
            return
        mb = du_mb(d)
        ok = ot_delete(a.ot_delete, d, False) if a.apply else True
        if ok:
            tot["delete"] += 1
            tot["mb"] += mb
            if log:
                log.write(json.dumps({"t": int(time.time()), "path": d, "mb": mb, "why": why, "applied": bool(a.apply)}) + "\n")

    for d in out_drc_candidates(a.lane_root):
        handle(d, lambda p: classify_out_drc(p, recorded))
    for d in rec_candidates(a.lane_root):
        handle(d, lambda p: classify_rec(p, exported, cache))

    if len(cache) != before:
        save_cache(a.odb_sha_cache, cache)

    summ = {"t": int(time.time()), "summary": True, "deleted": tot["delete"], "gb": round(tot["mb"] / 1024, 2), "kept": kept,
            "applied": bool(a.apply)}
    if log:
        log.write(json.dumps(summ) + "\n")
    print(json.dumps(summ))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane-root", required=True, help="e.g. /srv/opentallas-scratch2/claude/MERGED-DRC")
    ap.add_argument("--ot-delete", required=True)
    ap.add_argument("--merged-drc-recorded", default=os.path.expanduser("~/.local/state/ot-delete-guard/merged_drc_recorded.txt"))
    ap.add_argument("--exported", default="")
    ap.add_argument("--odb-sha-cache", default=os.path.expanduser("~/.local/state/ot-delete-guard/mdrc_odb_sha_cache.json"))
    ap.add_argument("--log", default="")
    ap.add_argument("--max-seconds", type=int, default=3000)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    return run(a)


if __name__ == "__main__":
    sys.exit(main())

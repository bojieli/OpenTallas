#!/usr/bin/env python3
"""harvest.py: SIGNED-DRC-SWEEP2 result harvest (repo copy of ~/sweep2/harvest.py, SIGN-QC-HEAD-R2 12-19).

For every OK results row (real 0 included) whose (unit, sha) has not been harvested yet: fetch the sweep host's
result.json + run.log, check that the result names the row's database (odb_sha256), push it to the hub evidence dir, and
only then record it in results_markers.tsv.  Hub layout (read by credit_repair.evidence_for, #361):
    markers/<unit>/<sha12>/result.json   one per database, sha12 = the first 12 hex of the database sha256
    markers/<unit>/result.json           the unit's LATEST database = the pair whose last OK row is latest in results.tsv

KEYED BY UNIT AND SHA (COORD 12-19): the ~/sweep2 copy kept its done-set by UNIT and skipped real-0 rows, so a unit swept
again on a repaired database kept its PRE-REPAIR markers/<unit>/result.json, and a repaired database that swept clean -
the one credit needs - was never harvested at all (hub 12-19: 32 of 250 unit files named another database than the
unit's last OK row, 16 of them with a real-0 last row).
  * real-0 rows are harvested (credit needs exactly those), filed per sha and as the unit file when latest;
  * "latest" is the row order of results.tsv, not the processing order (rows A, B, A leave the unit file on A);
  * a repeated (unit, sha) keeps its LAST row;
  * push first, record after: a failed push (any ssh / scp rc != 0) is not recorded, is retried next pass, and makes a
    --once run exit 1;
  * a pair whose result cannot be fetched or names another database (host dir gone or re-staged; S81 results-file sweeps
    with no host dir) is retried at most HARVEST_MAX_TRIES (5) passes, then recorded UNFETCHABLE in results_markers.tsv.
    An UNFETCHABLE pair is NEVER retried automatically.  To retry one by hand: delete its UNFETCHABLE row from
    results_markers.tsv AND its res/<unit>/<sha12>/tries file (which still reads the try count, so one more failure would
    record it UNFETCHABLE again at once);
  * latest.json keeps the row index AND the row text hash: a compacted results.tsv re-resolves the index by the hash.

    python3 -I harvest.py [--home ~/sweep2] [--once]
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

BASE = "/srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2"
HUB = "coord/lanes/evidence/SIGNED-DRC-SWEEP2"


def push_append_only(src, dest_dir, name, host="intel2", lock_wait_s=60):
    """COORD 12-24 (TRUTH-RECHECK: a hub-only row was lost within two minutes, three times): the whole-file `scp results.tsv intel2:HUB/` overwrote rows
    appended on the hub.  Now the file is copied to a temporary name beside the target and ONE remote step, under flock on <target>.lock (the lock-file
    naming driver.sh and sweep_clear.sh use for RESULTS; sweep_sync_sqh2.sh takes NO lock: it does scp + cp after its own prefix check), checks that the
    target's current bytes are a PREFIX of the copy (cmp over the target's size) and APPENDS only the bytes beyond them (tail -c >>): the target keeps
    its inode and a row appended on the hub in the gap is never replaced.  Not a prefix: nothing is written, the temporary file is removed.
    host=None runs it on this machine (tests).  -> 0 pushed (or equal), 3 hub NOT a prefix (loud line), 75 lock busy, other = the copy or the step failed"""
    tmp = ".%s.push-%d" % (name, os.getpid())
    tgt, t = "%s/%s" % (dest_dir, name), "%s/%s" % (dest_dir, tmp)
    step = ('h=%s; t=%s; exec 9>>"$h.lock"; flock -w %d 9 || { rm -f "$t"; exit 75; }; s=0; '
            'if [ -e "$h" ]; then s=$(stat -c%%s "$h"); '
            '{ [ "$(stat -c%%s "$t")" -ge "$s" ] && cmp -s -n "$s" "$h" "$t"; } || { rm -f "$t"; exit 3; }; fi; '
            'tail -c +$((s+1)) "$t" >> "$h" && rm -f "$t"') % (tgt, t, lock_wait_s)
    if host:
        if subprocess.call(["scp", "-q", src, "%s:%s" % (host, t)]) != 0:
            subprocess.call(["ssh", "-n", host, "rm -f %s" % t])                  # a partial copy must not stay beside the target
            return 1
        rc = subprocess.call(["ssh", "-n", host, step])
    else:
        shutil.copyfile(src, t)
        rc = subprocess.call(["bash", "-c", step])
    if rc == 3:
        print("harvest: NOT PUSHED %s: the hub copy is not a prefix of the local file (a row exists only on the hub); append it to the local master %s" % (name, src), flush=True)
    elif rc == 75:
        print("harvest: NOT PUSHED %s: the hub lock %s.lock is busy; retried next pass" % (name, tgt), flush=True)
    return rc


MAX_TRIES = int(os.environ.get("HARVEST_MAX_TRIES", "5"))   # fetch / sha-check failures of one pair before UNFETCHABLE


def results_rows(path):
    """complete rows only: a last line without its newline is a row cut mid-write (#343)"""
    try:
        text = open(path).read()
    except OSError:
        return []
    lines = text.splitlines()
    if text and not text.endswith("\n"):
        lines = lines[:-1]
    return [ln.split("\t") for ln in lines if ln]


def harvested(path):
    """(unit, sha) pairs already recorded in results_markers.tsv"""
    return {(r[0], r[1]) for r in results_rows(path) if len(r) > 1}


def one(m):
    if isinstance(m, dict):
        return "%s/%s/%s" % (m.get("rule", ""), m.get("layer", ""), m.get("bbox", m.get("box", "")))
    return str(m)


def fetch_scp(host, unit, dest):
    """copy result.json + run.log of a unit from its sweep host; True when both arrived"""
    return all(subprocess.call(["scp", "-q", f"{host}:{BASE}/{unit}/{f}", f"{dest}/{f}"]) == 0 for f in ("result.json", "run.log"))


def push_scp(unit, sha, src, unit_level):
    """push src/{result.json,run.log} to markers/<unit>/<sha12>/ and, when unit_level, to markers/<unit>/; True iff every
    ssh / scp call returned 0"""
    subs = [f"{unit}/{sha[:12]}"] + ([unit] if unit_level else [])
    for sub in subs:
        if subprocess.call(["ssh", "-n", "intel2", f"mkdir -p {HUB}/markers/{sub}"]) != 0:
            return False
        if subprocess.call(["scp", "-q", f"{src}/result.json", f"{src}/run.log", f"intel2:{HUB}/markers/{sub}/"]) != 0:
            return False
    return True


def row_hash(r):
    return hashlib.sha256("\t".join(r).encode()).hexdigest()


def _latest(home, unit, rows):
    """the unit's latest harvested pair, its index RE-RESOLVED against the current results.tsv: latest.json keeps the row
    index AND the row text hash; when the row at that index is no longer that row (results.tsv compacted or rewritten),
    the index is looked up again by the hash, and a row that is gone counts as index -1 (any present row is newer)"""
    try:
        cur = json.load(open(f"{home}/res/{unit}/latest.json"))
    except (OSError, ValueError):
        return {"index": -1, "sha": None}
    i, h = cur.get("index", -1), cur.get("row_sha256")
    if h is None:                                   # written by the first #359 copy: index only
        return cur
    if 0 <= i < len(rows) and row_hash(rows[i]) == h:
        return cur
    for j, r in enumerate(rows):
        if row_hash(r) == h:
            return dict(cur, index=j)
    return dict(cur, index=-1)


def _tries(d):
    try:
        return int(open(f"{d}/tries").read())
    except (OSError, ValueError):
        return 0


def _fail(home, d, u, sha, why, failed, unfetchable, log):
    """count one fetch / sha-check failure; after MAX_TRIES record the pair UNFETCHABLE (an explicit, audit-visible row:
    the loop stops retrying it and a --once run no longer fails on it)"""
    n = _tries(d) + 1
    with open(f"{d}/tries", "w") as f:
        f.write(str(n))
    if n < MAX_TRIES:
        failed.append((u, sha))
        return
    with open(f"{home}/results_markers.tsv", "a") as f:
        f.write("\t".join([u, sha, "UNFETCHABLE", "", "", "{}", f"{why} ({n} tries)"]) + "\n")
    log(f"UNFETCHABLE {u} {sha[:12]}: {why} after {n} tries")
    unfetchable.append((u, sha))


def harvest_once(home, fetch=fetch_scp, push=push_scp, log=print):
    """one pass -> (harvested pairs, failed pairs); pairs that reached MAX_TRIES are recorded UNFETCHABLE (harvest_once.unfetchable)"""
    res_path, mk_path = f"{home}/results.tsv", f"{home}/results_markers.tsv"
    done = harvested(mk_path)
    last = {}                                       # (unit, sha) -> (index of its LAST OK row, row)
    rows = results_rows(res_path)
    unfetchable = []
    harvest_once.unfetchable = unfetchable
    for i, r in enumerate(rows):
        if len(r) >= 9 and r[2] == "OK" and r[3].isdigit():
            last[(r[0], r[1])] = (i, r)
    got, failed = [], []
    for (u, sha), (idx, r) in sorted(last.items(), key=lambda kv: kv[1][0]):     # in row order
        if (u, sha) in done:
            continue
        host = r[10] if len(r) > 10 and r[10] else "epyc9"
        d = f"{home}/res/{u}/{sha[:12]}"
        os.makedirs(d, exist_ok=True)
        if not fetch(host, u, d):
            _fail(home, d, u, sha, f"no result on {host}", failed, unfetchable, log); continue
        try:
            j = json.load(open(f"{d}/result.json"))
        except (OSError, ValueError):
            _fail(home, d, u, sha, "unreadable result.json", failed, unfetchable, log); continue
        if j.get("odb_sha256") != sha:
            # the host dir now holds another database's result (re-staged since): never file it under this sha
            log(f"SHA MISMATCH {u}: row {sha[:12]} result {str(j.get('odb_sha256'))[:12]}")
            _fail(home, d, u, sha, f"host holds {str(j.get('odb_sha256'))[:12]}", failed, unfetchable, log); continue
        cur = _latest(home, u, rows)
        unit_level = idx > cur["index"]
        if not push(u, sha, d, unit_level):          # push first ...
            log(f"PUSH FAILED {u} {sha[:12]}: not recorded, retried next pass")
            failed.append((u, sha)); continue
        rf = j.get("real_first", [])                 # ... record after
        with open(mk_path, "a") as f:
            f.write("\t".join([u, sha, r[3], r[4], r[5], json.dumps(j.get("by_rule", {}), separators=(",", ":")),
                               "; ".join(one(m) for m in rf[:6])]) + "\n")
        if unit_level:                               # res/<unit>/ mirrors the hub unit file: the latest database
            for name in ("result.json", "run.log"):
                if os.path.exists(f"{d}/{name}"):
                    shutil.copyfile(f"{d}/{name}", f"{home}/res/{u}/{name}")
            with open(f"{home}/res/{u}/latest.json", "w") as f:
                json.dump({"index": idx, "sha": sha, "row_sha256": row_hash(r)}, f)
        got.append((u, sha))
    return got, failed


def push_main(argv):
    """python3 -I harvest.py push SRC NAME [DEST_DIR] [--local]: the one append-only push (this loop and sweep_sync.sh use it) -> its exit code"""
    local = "--local" in argv                      # tests: DEST_DIR is on this machine
    argv = [a for a in argv if a != "--local"]
    src, name = argv[0], argv[1]
    return push_append_only(src, argv[2] if len(argv) > 2 else HUB, name, host=None if local else "intel2")


def main(argv=None):
    if argv is None and len(sys.argv) > 1 and sys.argv[1] == "push":
        return push_main(sys.argv[2:])
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", default=os.path.expanduser("~/sweep2"))
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args(argv)
    while True:
        bad = False
        try:
            _, failed = harvest_once(a.home)
            bad = bool(failed)
            for name in ("results_markers.tsv", "results.tsv"):
                if push_append_only(f"{a.home}/{name}", HUB, name) != 0:
                    bad = True
        except Exception as e:  # noqa: BLE001  (a pass that fails is retried next pass)
            print("ERR", e, flush=True)
            bad = True
        if a.once:
            return 1 if bad else 0
        time.sleep(120)


if __name__ == "__main__":
    sys.exit(main())

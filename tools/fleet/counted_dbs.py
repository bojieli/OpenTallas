#!/usr/bin/env python3
"""counted_dbs: hub builder of the counted-database list the delete guard reads (FLEET 12-11, COORD).
usage: counted_dbs.py [--tally lanes/STAGE1-TALLY.tsv] [--out counted_dbs.txt] [--enable | --disable]
Writes '# built <epoch> enabled <0|1>' then one line per counted unit: <odb_sha256>\t<unit>\t<die>.  A counted unit is a STAGE1-TALLY row with stage1 == yes and
a 64-hex odb_sha256.  The guard (ot_delete_guard.counted_db_refusal) refuses a tree that holds such a database until the sha is in a trusted archived_dbs.txt
(archive bytes verified, ARCHIVED-BYTES 12-16).
  counted_dbs.py --warm DIR... [--warm-budget-s N]   (each build host) pre-hash every *.odb under DIR into the guard's sha cache
  daily cron per host (one process, flock): 17 3 * * * python3 ~/rt/current/tools/fleet/counted_dbs.py --warm <build dirs> --warm-budget-s 3000"""
import argparse, csv, os, re, sys, time


def counted_rows(tally):
    rows = [r for r in csv.reader(open(tally, newline=""), delimiter="\t") if r and not r[0].startswith("#")]
    h = rows[0]
    i, s, u, d = h.index("odb_sha256"), h.index("stage1"), h.index("unit"), h.index("die")
    out = {}
    for r in rows[1:]:
        if len(r) > max(i, s, u, d) and r[s] == "yes" and re.fullmatch(r"[0-9a-f]{64}", r[i]):
            out.setdefault(r[i], (r[u], r[d]))
    return out


def build(tally, out, enabled, now=None):
    """enabled is informational: the guard refuses whatever the header says"""
    rows = counted_rows(tally)
    if not rows:
        raise SystemExit("counted_dbs: no counted rows in %s: refusing to write an empty list" % tally)
    now = int(time.time() if now is None else now)
    tmp = out + ".tmp%d" % os.getpid()
    with open(tmp, "w") as f:
        f.write("# built %d enabled %d\n" % (now, int(enabled)))
        for sha, (u, d) in sorted(rows.items()):
            f.write("%s\t%s\t%s\n" % (sha, u, d))
    os.replace(tmp, out)
    return len(rows)


def warm_one_process(dirs, budget_s=None, lock_path=None):
    """--warm under an exclusive non-blocking flock: a second --warm (cron overlap, a manual run) exits at once, so only one process hashes and the sha cache file
    has one writer.  -> number of newly hashed databases, or None when another warm run holds the lock"""
    import fcntl
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ot_delete_guard
    lock_path = lock_path or os.path.expanduser("~/.local/state/ot-delete-guard/warm.lock")
    os.makedirs(os.path.dirname(lock_path), exist_ok=True)
    with open(lock_path, "a") as lk:
        try:
            fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return None
        return ot_delete_guard.warm_odb_cache(dirs, budget_s=budget_s)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tally", default=os.path.expanduser("~/coord/lanes/STAGE1-TALLY.tsv"))
    ap.add_argument("--out", default=os.path.expanduser("~/.local/state/ot-delete-guard/counted_dbs.txt"))
    ap.add_argument("--enable", action="store_true", help="REFUSE mode (enabled 1)")
    ap.add_argument("--warn", action="store_true", help="DEPRECATED no-op (WARN mode was removed; kept so an old cron line that passes it still builds the list)")
    ap.add_argument("--warm", nargs="+", metavar="DIR", help="hash every *.odb under DIR into the guard sha cache (run on each host, cron) and exit")
    ap.add_argument("--warm-budget-s", type=float, help="with --warm: start no new hash after this many seconds (the next run resumes; cron-safe)")
    a = ap.parse_args()
    if a.warm:
        n = warm_one_process(a.warm, budget_s=a.warm_budget_s)
        print("counted_dbs: another --warm run holds the lock, nothing done" if n is None else "counted_dbs: hashed %d new databases" % n)
        raise SystemExit(0)
    mode = 1                      # the guard always refuses; the header value is informational only (WARN / off were removed: they let counted databases be deleted)
    print("counted_dbs: %d counted databases, enabled=%d -> %s" % (build(a.tally, a.out, mode), mode, a.out))

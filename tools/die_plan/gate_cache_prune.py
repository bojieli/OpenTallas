"""gate_cache_prune (FLEET 12-09, COORD R32 (9b)): the bind-gate / density caches under $OT_BIND_GATE_CACHE (/var/tmp/ot-bind-gate-<uid>) were never pruned
(1.5 M one-file results, 23 GB on epyc10's root disk).  Entries are content-hashed results that are recomputed on a miss, so files older than MAX_AGE_S (2 days)
are dropped, at most once per hour per directory (marker file), never following symlinks, never leaving the directory, never raising."""
import os, time

MAX_AGE_S = 2 * 86400
EVERY_S = 3600


def prune(d, now=None, max_age_s=MAX_AGE_S):
    """-> number of files removed (0 when the hourly marker is fresh or d is not a plain directory)"""
    try:
        d = str(d)
        if os.path.islink(d) or not os.path.isdir(d):
            return 0
        now = time.time() if now is None else now
        mk = os.path.join(d, ".pruned")
        try:
            if now - os.stat(mk).st_mtime < EVERY_S:
                return 0
        except OSError:
            pass
        open(mk, "a").close()
        os.utime(mk, (now, now))
        n = 0
        with os.scandir(d) as it:
            for e in it:
                try:
                    if e.is_file(follow_symlinks=False) and e.name.endswith(".json") and now - e.stat(follow_symlinks=False).st_mtime > max_age_s:
                        os.unlink(e.path)
                        n += 1
                except OSError:
                    continue
        return n
    except Exception:  # noqa: BLE001
        return 0

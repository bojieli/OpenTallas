#!/usr/bin/env python3
"""ot_sweep: OWNER 12-06 (hosts being terminated): every job folder is archived (best effort, elsewhere), deleted, or used by a RUNNING process / container.
No selector, age, keep, lease, listing or signed rule.  This sweep deletes every entry one level below each lane dir of the scratch claude roots
(and the lane dir itself once empty) unless ot_delete_guard.refuse (running-only) says a live process / container uses it.
Infrastructure dirs (the runtime snapshots the units run from, hub coordination, job spool, archive spool) are not job folders and are skipped.
OPS-LANE 12-14 (COORD B1), until now only in the ~/tools-patched/fleet-sweepguard-1214 fork every host's ot-sweep.service drop-in points at: a live
.ot-keep-until at or up to 4 levels below an entry (no free-disk floor, marker_below) and a lane post under 24 h old (hub only) also refuse.
Dry unless --apply.  usage: ot_sweep.py [--roots R1,R2] [--max-seconds N] [--log F] [--apply]"""
import argparse, glob, json, os, shutil, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G
import pre_delete_export as PX

LANE_KEEP_MAX_S = 7 * 86400
INFRA = {"rt", "rt-data", "hub-coord", "autopilot", "ot-jobs", "ot-job-failed-logs", "_ot_autoclean_ctl", "signed-keep", "fleet-ops-r", ".push-tmp", "lost+found"}


def free_gb(p):
    st = os.statvfs(p)
    return st.f_bavail * st.f_frsize / 2**30


def rm(t):
    subprocess.run(["find", t, "-type", "d", "-exec", "chmod", "u+w", "{}", "+"], check=False, stderr=subprocess.DEVNULL)
    if os.path.isdir(t) and not os.path.islink(t):
        shutil.rmtree(t)
    else:
        os.unlink(t)


def small_tree(t, limit_mb=None):
    """True when the tree holds less than OT_SWEEP_MIN_MB (default 2048) of file bytes.  FLEET 12-09: the sweep removed idle lane TOOL dirs
    (PLACE-KV/pv, hub, shared on epyc8) that cost nothing in disk and broke the lane's next launch.  A size class, not an age, lease or marker:
    a running process still protects a path and every big tree is swept as before.  OT_SWEEP_MIN_MB=0 turns it off."""
    lim = (float(os.environ.get("OT_SWEEP_MIN_MB", "2048")) if limit_mb is None else limit_mb) * 2**20
    if lim <= 0:
        return False
    tot = 0
    for dp, dn, fn in os.walk(t):
        for f in fn:
            try:
                tot += os.lstat(os.path.join(dp, f)).st_size
            except OSError:
                pass
            if tot >= lim:
                return False
    return True


def _cls(why):
    """refusal reason -> short class for the per-pass histogram"""
    w = why or ""
    for k, pat in (("local-live", "running process or container uses"), ("fleet-live", "another host"), ("fleet-list-stale", "fleet live list"),
                   ("docker-no-answer", "docker did not answer"), ("recent-write", "written in the last"), ("scan-unfinished", "recent-write scan"), ("scan-unfinished", "keep-marker scan"),
                   ("sealed", "sealed"), ("keep", "keep marker"), ("spool", "spool"), ("symlink", "symlink"), ("shallow", "too shallow")):
        if pat in w:
            return k
    return "other"


def _marker_live(mp, now):
    """OPS-LANE 12-14 (COORD B1): an unexpired .ot-keep-until is read as written (first line epoch, at most 48 h past the file mtime), with NO
    free-disk floor: the guard's 150 GB floor "voids markers on a nearly full disk, which is when the sweep runs hardest"."""
    try:
        exp = int(open(mp).readline().split()[0])
        return min(exp, int(os.path.getmtime(mp)) + 48 * 3600) > now
    except (OSError, ValueError, IndexError):
        return False


def marker_below(cp, now, depth=4):
    """True when cp itself or a dir at most `depth` levels below it carries a live .ot-keep-until (a lane that marked its inputs
    one level down, e.g. S81-T9-BIND/{q6d,tools,work,rows}, must not lose the parent entry)."""
    base = cp.rstrip("/").count("/")
    for d, dirs, files in os.walk(cp, followlinks=False):
        if ".ot-keep-until" in files and _marker_live(os.path.join(d, ".ot-keep-until"), now):
            return True
        if d.count("/") - base >= depth:
            dirs[:] = []
    return False


def lane_post_recent(lane, hours=24):
    """hub only (the posts dir exists): a lane with a post written in the last `hours` is not swept"""
    pp = os.path.expanduser("~/coord/lanes/posts/%s.md" % lane)
    try:
        return time.time() - os.path.getmtime(pp) < hours * 3600
    except OSError:
        return False


def roots_default():
    seen, out = set(), []
    for r in sorted(glob.glob("/srv/opentallas-scratch*/claude")):
        rp = os.path.realpath(r)
        if rp not in seen:
            seen.add(rp); out.append(r)
    return out


def run(a):
    t0 = time.time()
    roots = [r for r in a.roots.split(",") if r] or roots_default()
    log = open(a.log, "a") if a.log else None
    tot = {"deleted": 0, "refused": 0, "failed": 0}
    why_n = {}                           # refusal reasons of this pass by class (over-protection and "cannot tell" passes must be visible)
    free0 = {r: free_gb(r) for r in roots}
    for r in roots:
        for lane in sorted(os.listdir(r)):
            lp = os.path.join(r, lane)
            if lane in INFRA or not os.path.isdir(lp) or os.path.islink(lp):
                continue
            # R39-1210 (COORD item 53): a lane dir can be leased as a whole with <lane dir>/.ot-keep-until (first line: epoch; at most 7 days from the file's
            # mtime, 150 GB free-disk floor as for entries), so a lane need not run a loop that touches every entry
            if G.keep_marker_refusal(lp, max_s=LANE_KEEP_MAX_S):
                why_n["lane keep marker"] = why_n.get("lane keep marker", 0) + 1
                continue
            # OPS-LANE 12-14 (COORD B1): on the hub a lane that posted in the last 24 h is working; its entries are not swept at all
            if a.apply and lane_post_recent(lane):
                why_n["lane post < 24 h"] = why_n.get("lane post < 24 h", 0) + 1
                continue
            for c in sorted(os.listdir(lp)):
                if time.time() - t0 > a.max_seconds:
                    break
                # The shared Git mirror owns linked worktree metadata across lanes.
                if lane == "warm" and c == "OpenTallas.git":
                    continue
                cp = os.path.join(lp, c)
                # OPS-LANE 12-14 (COORD B1): runs BEFORE G.refuse and with no free-disk floor -- the guard's descendant-marker rule (DISK-EPYC10 12-16)
                # reads explicit markers only and skips the whole walk under the floor, so on a full host it protects nothing.  In the 12-16
                # 12:03:03-12:12:35 applied pass on epyc10 this counter alone stood at 503 entries (the guard's own rule: 1).
                if marker_below(cp, time.time()):
                    tot["refused"] += 1
                    why_n["keep marker (no floor)"] = why_n.get("keep marker (no floor)", 0) + 1
                    continue
                why = G.refuse(cp)
                if why:
                    tot["refused"] += 1
                    why_n[_cls(why)] = why_n.get(_cls(why), 0) + 1
                    continue
                if small_tree(cp):
                    tot["refused"] += 1
                    why_n["small"] = why_n.get("small", 0) + 1
                    continue
                if not a.apply:
                    tot["deleted"] += 1
                    if log:
                        log.write(json.dumps({"t": int(time.time()), "path": cp, "dry": True}) + "\n")
                    continue
                PX.record(cp)            # <= 60 s, never blocks the delete
                now = G.live_usage_refusal(cp, fresh=True)      # DELETE-SAFETY: the first look can be 20 s (cache) + 60 s (record) old by now
                if now:
                    tot["refused"] += 1
                    why_n[_cls(now)] = why_n.get(_cls(now), 0) + 1
                    continue
                G.log_liveness(G.liveness_row(cp, "ot-sweep", "delete"))       # fsynced BEFORE the delete: a killed pass still says what it removed
                try:
                    rm(cp)
                    tot["deleted"] += 1
                    if log:
                        log.write(json.dumps({"t": int(time.time()), "path": cp}) + "\n"); log.flush()
                except OSError as e:
                    tot["failed"] += 1
                    G.log_liveness(G.liveness_row(cp, "ot-sweep", "delete-failed", str(e)))
                    print("FAILED %s: %s" % (cp, e), file=sys.stderr)
            try:
                # only when empty AND nobody stands in it: at 18:40 PST 12-06 the hub pass removed a lane dir two live processes had as cwd
                if a.apply and not os.listdir(lp) and not G.live_usage_refusal(lp, fresh=True) and not G.recent_write_refusal(lp):
                    os.rmdir(lp)
            except OSError:
                pass
    freed = round(sum(free_gb(r) - free0[r] for r in {os.path.realpath(x): x for x in roots}.values()), 1)
    s = {"t": int(time.time()), "summary": True, "applied": bool(a.apply), "freed_gb": freed, **tot, "seconds": int(time.time() - t0), "refused_why": why_n}
    if a.apply:
        G.log_liveness({"t": s["t"], "host": G.self_alias(), "tool": "ot-sweep", "summary": True, **tot, "refused_why": why_n, "seconds": s["seconds"]},
                       path=os.environ.get("OT_LIVENESS_LOG") or (G.LIVENESS_LOG if any(r.startswith("/srv/") for r in roots) else None) or os.devnull)
    if log:
        log.write(json.dumps(s) + "\n")
    print(json.dumps(s))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--roots", default="")
    ap.add_argument("--max-seconds", type=int, default=3000)
    ap.add_argument("--log", default="")
    ap.add_argument("--apply", action="store_true")
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())

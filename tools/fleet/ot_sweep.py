#!/usr/bin/env python3
"""ot_sweep: OWNER 12-06 (hosts being terminated): every job folder is archived (best effort, elsewhere), deleted, or used by a RUNNING process / container.
No selector, age, keep, lease, listing or signed rule.  This sweep deletes every entry one level below each lane dir of the scratch claude roots
(and the lane dir itself once empty) unless ot_delete_guard.refuse (running-only) says a live process / container uses it.
Infrastructure dirs (the runtime snapshots the units run from, hub coordination, job spool, archive spool) are not job folders and are skipped.
OPS-LANE 12-14 (COORD B1), until now only in the ~/tools-patched/fleet-sweepguard-1214 fork every host's ot-sweep.service drop-in points at: a live
EXPLICIT .ot-keep-until at or up to 4 levels below an entry (no free-disk floor, marker_below) and a lane post under 24 h old (hub only) also refuse.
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


MARKER_SCAN_S = float(os.environ.get("OT_SWEEP_MARKER_SCAN_S", "900"))   # as the guard's OT_GUARD_RECENT_SCAN_S: a scan that does not finish refuses


def _marker_live(mp, now):
    """OPS-LANE 12-14 (COORD B1): an unexpired .ot-keep-until is read as written (first line epoch, at most 48 h past the file mtime), with NO
    free-disk floor: the guard's 150 GB floor "voids markers on a nearly full disk, which is when the sweep runs hardest".
    COORD 12-16: EXPLICIT markers only (G.marker_is_explicit, the raw[2] test ot_delete_guard.recent_write_refusal already applies).  The fork held
    a tree for ANY marker with a first-line epoch, which on this fleet means the keep_renew AUTO markers (204 of 400 sampled on epyc10, 11 bare
    epochs) -- holding trees for those is what PR #37 decided against the same morning.
    -> True (live explicit marker), False (absent / expired / not explicit / garbage), None (PRESENT but unreadable: cannot tell, R-90 12-16)."""
    try:
        # G.open_regular, never a bare open(): PR #63 hardened every marker read against this.  A FIFO at .ot-keep-until blocks open() FOR EVER
        # (the guard's own epyc10 39-minute hang), and MARKER_SCAN_S cannot save the pass because the cap is only checked between os.walk steps,
        # outside the window the hang happens in.  text=True also means errors="replace", so a non-UTF-8 marker cannot raise UnicodeDecodeError
        # out of run() -- and G._read_marker reads that same file fine, so a bare open() made the two disagree about what a marker is.
        line = G.open_regular(mp, text=True).readline()
    except FileNotFoundError:
        return False
    except OSError:
        return None                      # NotRegular is an OSError: an unreadable / non-regular marker is never read as "no marker"
    try:
        if not G.marker_is_explicit(line):
            return False
        return min(int(line.split()[0]), int(os.path.getmtime(mp)) + 48 * 3600) > now
    except (OSError, ValueError, IndexError):
        return False


def marker_below(cp, now, depth=4, cap_s=None, stats=None):
    """-> a refusal reason when cp itself or a dir at most `depth` levels below carries a live explicit .ot-keep-until (a lane that marked its
    inputs one level down, e.g. S81-T9-BIND/{q6d,tools,work,rows}, must not lose the parent entry), else None.
    R-90 12-16 (blocker): os.walk's default onerror=None swallows every OSError, so an entry at mode 000 that DOES hold a live marker, an
    unreadable sub-dir holding one, and an unreadable marker file all read as "walked it all, nothing there" -- silently, with no counter.  An
    unreadable path and a walk past cap_s now REFUSE with "cannot tell", the same rule (and wording class) as the guard's own 900 s marker walk,
    and `stats` reports how big the walk was: dirs walked and markers seen, per entry.
    COORD 12-16: os.path.exists beats listing every file of a big dir -- the 4-level walk of every entry runs before the cheap G.refuse, and a
    pass that burns the --max-seconds budget frees nothing on the host whose disk is the reason the sweep runs."""
    base = cp.rstrip("/").count("/")
    cap = MARKER_SCAN_S if cap_s is None else cap_s
    st = stats if stats is not None else {}
    st["dirs"], st["markers"], t0, err = 0, 0, time.time(), []
    # a plain file / symlink entry holds no marker tree, and os.walk would report it through onerror as NotADirectoryError: not "cannot tell".
    # A mode-000 DIRECTORY still passes this (isdir stats it through the readable parent) and is caught by the walk below.
    if not os.path.isdir(cp) or os.path.islink(cp):
        return None
    # one format application per message: a path may itself contain '%' (an entry named 100%done made a pre-built template raise TypeError)
    def unreadable(what):
        return "keep-marker scan failed (%s): cannot tell whether a %s at or below %s holds it (retried next pass)" % (what, G.KEEP_MARK, cp)
    for d, dirs, _f in os.walk(cp, followlinks=False, onerror=err.append):
        if err:
            return unreadable(type(err[0]).__name__)
        st["dirs"] += 1
        if time.time() - t0 > cap:
            return "keep-marker scan did not finish in %g s: cannot tell whether a %s at or below %s holds it (retried next pass)" % (cap, G.KEEP_MARK, cp)
        mp = os.path.join(d, G.KEEP_MARK)
        if os.path.exists(mp):
            st["markers"] += 1
            live = _marker_live(mp, now)
            if live is None:
                return "keep-marker scan failed (unreadable marker): cannot tell whether %s holds this entry (retried next pass)" % mp
            if live:
                return "keep marker %s at or below %s (owner's explicit hold, no free-disk floor, max 48 h)" % (G.KEEP_MARK, d)
        if d.count("/") - base >= depth:
            dirs[:] = []
    if err:                              # a mode-000 cp yields nothing at all: os.walk reports it only through onerror
        return unreadable(type(err[0]).__name__)
    return None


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
    scan = {"dirs": 0, "markers": 0, "max_dirs": 0}      # R-90 12-16: how much work the marker walk cost this pass, and the worst single entry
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
            # OPS-LANE 12-14 (COORD B1): on the hub a lane that posted in the last 24 h is working; its entries are not swept at all.
            # R-90 12-16: ungated, like keep_marker_refusal immediately above -- the fork gated this on --apply, so a DRY pass counted those
            # entries as deleted and never emitted the counter.  A dry run that reports a different outcome from the real one is untrustworthy.
            if lane_post_recent(lane):
                why_n["lane post < 24 h"] = why_n.get("lane post < 24 h", 0) + 1
                continue
            for c in sorted(os.listdir(lp)):
                if time.time() - t0 > a.max_seconds:
                    break
                # The shared Git mirror owns linked worktree metadata across lanes.
                if lane == "warm" and c == "OpenTallas.git":
                    continue
                cp = os.path.join(lp, c)
                # OPS-LANE 12-14 (COORD B1): runs BEFORE G.refuse and with no free-disk floor -- the guard's descendant-marker rule (DISK-EPYC10
                # 12-16) skips the whole marker walk under KEEP_DISK_FLOOR_GB, i.e. on a nearly full host, which is when the sweep runs hardest;
                # the epyc8 MERGED-DRC-2/mdrc8 and epyc10 S81-T9-BIND/rows losses were explicit markers voided exactly that way.
                # R-90 12-16: the per-entry walk never outlives the pass budget, and a walk that cannot read a path refuses through _cls as
                # "scan-unfinished" instead of silently reading as "no marker".
                mscan = {}
                mwhy = marker_below(cp, time.time(), cap_s=max(1.0, min(MARKER_SCAN_S, a.max_seconds - (time.time() - t0))), stats=mscan)
                scan["dirs"] += mscan["dirs"]; scan["markers"] += mscan["markers"]; scan["max_dirs"] = max(scan["max_dirs"], mscan["dirs"])
                if mwhy:
                    tot["refused"] += 1
                    k = "keep marker (no floor)" if mwhy.startswith("keep marker ") else _cls(mwhy)
                    why_n[k] = why_n.get(k, 0) + 1
                    if log:
                        log.write(json.dumps({"t": int(time.time()), "path": cp, "refused": mwhy, **mscan}) + "\n")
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
    s = {"t": int(time.time()), "summary": True, "applied": bool(a.apply), "freed_gb": freed, **tot, "seconds": int(time.time() - t0), "refused_why": why_n,
         "marker_scan": scan}
    if a.apply:
        G.log_liveness({"t": s["t"], "host": G.self_alias(), "tool": "ot-sweep", "summary": True, **tot, "refused_why": why_n, "marker_scan": scan, "seconds": s["seconds"]},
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

#!/usr/bin/env python3
"""ot_sweep: OWNER 12-06 (hosts being terminated): every job folder is archived (best effort, elsewhere), deleted, or used by a RUNNING process / container.
No selector, age, keep, lease, listing or signed rule.  This sweep deletes every entry one level below each lane dir of the scratch claude roots
(and the lane dir itself once empty) unless ot_delete_guard.refuse (running-only) says a live process / container uses it.
Infrastructure dirs (the runtime snapshots the units run from, hub coordination, job spool, archive spool) are not job folders and are skipped.
DISK-EPYC10 12-16 (COORD): every applied delete writes a per-file delete manifest first (manifest(), named in the log line), and the kit of an ot-run
unit that died less than OT_SWEEP_DEAD_UNIT_HOLD_S (4 h) ago is refused so its logs can still be read (dead_units()).
OPS-LANE 12-14 (COORD B1), until now only in the ~/tools-patched/fleet-sweepguard-1214 fork every host's ot-sweep.service drop-in points at: a live
EXPLICIT .ot-keep-until at or up to 4 levels below an entry (no free-disk floor, marker_below) and a lane post under 24 h old (hub only) also refuse.
Dry unless --apply.  usage: ot_sweep.py [--roots R1,R2] [--max-seconds N] [--log F] [--apply]"""
import argparse, glob, json, os, re, shutil, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import delete_manifest as MF
import ot_delete_guard as G
import ot_status as ST
import ot_marker as M                    # MARKER-READ-1216: the one safe marker read (FIFO, byte, non-directory and message rules)
import pre_delete_export as PX

LANE_KEEP_MAX_S = 7 * 86400
# OWNER RULE 6 (12-06, COORD 12-18): only a RUNNING process / container keeps a path.  The sweep's own age / marker / post-name keeps are OFF by default and opt-in by env:
#   OT_SWEEP_LANE_MARKER=1   a lane dir's .ot-keep-until (7 d) skips the lane          (marker)
#   OT_SWEEP_LANE_POST=1     a hub lane with a post < 24 h is not swept                  (post name)
#   OT_SWEEP_MARKER_BELOW=1  an .ot-keep-until anywhere below an entry refuses it       (marker)
#   OT_SWEEP_DEAD_UNIT_HOLD_S=N  a dead ot-run unit's dir is held N s after it ended (age; default 0)
# Kept: INFRA names (the tooling dirs themselves), small trees (a size class, not a protection), the guard (G.refuse) and the live re-check before the delete.
LANE_MARKER = os.environ.get("OT_SWEEP_LANE_MARKER", "0") == "1"
LANE_POST = os.environ.get("OT_SWEEP_LANE_POST", "0") == "1"
MARKER_BELOW = os.environ.get("OT_SWEEP_MARKER_BELOW", "0") == "1"
DEAD_UNIT_HOLD_S = 0      # was 4 * 3600      # DISK-EPYC10 12-16 (COORD): a dead ot-run unit's kit stays readable for hours, not ~15 min (OT_SWEEP_DEAD_UNIT_HOLD_S)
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


def manifest(t):
    """DISK-EPYC10 12-16 (COORD): the 12:12:28 pass on epyc10 deleted KV-OVF-hg/v3T4 (the kv3_hg_v3 T4 arm kit, its container gone minutes earlier) and the
    only trace left was this tool's bare path line in log.jsonl -- no file list, no sizes, no shas -- so the lane's post-mortem had nothing to read.
    Every APPLIED delete now writes the same per-file record ot-delete writes (tools/fleet/delete_manifest.py, FLOW-OPS-0900): same module, same
    OT_DELETE_MANIFEST_SHA_MAX_MB bound, tool name "ot-sweep".  A record only, never a stop: a failure is printed and the delete goes on."""
    try:
        return MF.write(t, "ot-sweep")
    except Exception as e:               # noqa: BLE001 - a record, never a stop
        print("ot-sweep: manifest not written for %s: %s" % (t, e), file=sys.stderr)
        return None


def dead_units(now=None, hold_s=None, sdir=None):
    """DISK-EPYC10 12-16 (COORD: "a dead unit's kit must stay readable for a few hours, not 15 minutes"): -> [(path, unit, ended)] of the /srv paths
    of THIS host's ot-run units whose status record (ot_status: $OT_STATUS_DIR/otrun-<host>-<client pid>.json) was last written less than the hold ago.
    Signal: the record is the only host-local trace that maps a DEAD unit to a path (/var/tmp/ot-heavy/completions/<unit> knows the unit ended but not
    where it ran, and the scope, its cwd and the container are gone the moment it dies).  The paths are the ones the record's command line and log name
    (ot_delete_guard.SRV), exactly what the guard reads from a RUNNING client's command line (live_export), so a dir no job was ever pointed at is never
    held.  The record is rewritten when the unit ends, so its mtime is when the unit last changed state: the hold runs from the unit's death, not from
    the kit's own mtime (an unrelated write must not extend it, and a live unit is the liveness checks' business, not this one's).
    OT_SWEEP_DEAD_UNIT_HOLD_S overrides (0 = off)."""
    hold = DEAD_UNIT_HOLD_S if hold_s is None else hold_s
    try:
        hold = float(os.environ.get("OT_SWEEP_DEAD_UNIT_HOLD_S", hold))
    except ValueError:
        pass
    if hold <= 0:
        return []
    now = time.time() if now is None else now
    out = []
    try:
        it = os.scandir(sdir or ST.status_dir())
    except OSError:
        return out                       # no records on this host (a host whose lanes submit from elsewhere): nothing to hold
    with it:
        for e in it:
            if not (e.name.startswith("otrun-") and e.name.endswith(".json")):
                continue
            try:
                mtime = e.stat().st_mtime
                if now - mtime >= hold:
                    continue
                with open(e.path) as f:
                    r = json.load(f)
            except (OSError, ValueError):
                continue
            if r.get("kind") != "run":
                continue
            ended = r.get("t_end") or r.get("t_start") or int(mtime)
            for m in G.SRV.finditer("%s\n%s" % (r.get("cmd") or "", r.get("log") or "")):
                out.append((G.canon(m.group(0).rstrip("/")), r.get("unit") or e.name, ended))
    return out


def dead_unit_refusal(cp, units, now=None):
    """-> reason when cp IS, or HOLDS, the dir of a recently ended ot-run unit (dead_units).  Only a path AT or BELOW cp counts: a client that named the
    LANE dir (MERGED-DRC passes `--dir <lane dir>` on every job) must not hold every entry of that lane for hours (DISK-RECLAIM-R2 12-15)."""
    t = G.canon(cp.rstrip("/"))
    now = time.time() if now is None else now
    for p, unit, ended in units:
        if p == t or p.startswith(t + "/"):
            return "dead ot-run unit kit: %s last changed state %d min ago and names %s (a dead unit's kit keeps its logs; DISK-EPYC10 12-16)" % (
                unit, (now - ended) / 60, p)
    return None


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
    for k, pat in (("keep-tree", "KEEP-TREE"), ("kit-scope", "kit-scope:"), ("local-live", "running process or container uses"), ("fleet-live", "another host"), ("fleet-list-stale", "fleet live list"),
                   ("docker-no-answer", "docker did not answer"), ("recent-write", "written in the last"), ("recent-write", "copied, restored or relinked"), ("scan-unfinished", "recent-write scan"), ("scan-unfinished", "keep-marker scan"),
                   ("sealed", "sealed"), ("keep", "keep marker"), ("spool", "spool"), ("symlink", "symlink"), ("shallow", "too shallow")):
        if pat in w:
            return k
    return "other"


MARKER_SCAN_S = float(os.environ.get("OT_SWEEP_MARKER_SCAN_S", "900"))   # as the guard's OT_GUARD_RECENT_SCAN_S: a scan that does not finish refuses


def _marker_live(mp, now):
    """OPS-LANE 12-14 (COORD B1): an unexpired .ot-keep-until is read as written (first line epoch, at most 48 h past the file mtime), with NO
    free-disk floor: the guard's 150 GB floor "voids markers on a nearly full disk, which is when the sweep runs hardest".
    COORD 12-16: EXPLICIT markers only (G.marker_is_explicit, the raw[2] test ot_delete_guard.recent_write_refusal already applies).  The fork held
    a tree for ANY marker with a first-line epoch, which on this fleet means the keep_renew AUTO markers -- measured on epyc10, 538 of 578 markers
    at depth 2-4 are AUTO keep_renew and 522 of those live, so this restriction drops about 93 % of what the fork refused on (COORD census 12-16,
    superseding the 400-marker sample quoted when PR #90 was opened) -- and holding trees for those is what PR #37 decided against the same morning.
    -> True (live explicit marker), False (absent / expired / not explicit / garbage), None (PRESENT but unreadable: cannot tell, R-90 12-16)."""
    # MARKER-READ-1216: ot_marker.read_marker_line is the one safe read (FIFO rule, byte rule).  Never a bare open() here: that is the mistake this
    # function made twice in one review round, and PR #63 had already fixed the same class in the guard three weeks earlier.
    line, mtime, state = M.read_marker_line(mp)
    if state == M.ABSENT:
        return False
    if state != M.OK or mtime is None:
        return None                      # present but unreadable / non-regular: never read as "no marker"
    try:
        if not G.marker_is_explicit(line):
            return False
        return min(int(line.split()[0]), int(mtime) + M.KEEP_MAX_S) > now
    except (ValueError, IndexError):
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
    # rule 3 (ot_marker.is_marker_dir): a plain file / symlink entry holds no marker tree, and os.walk would report it through onerror as
    # NotADirectoryError, which must not read as "cannot tell".  A mode-000 DIRECTORY still passes and is caught by the walk below.
    if not M.is_marker_dir(cp):
        return None
    def unreadable(what):                # rule 4 (ot_marker.cannot_tell): one format application, because a path may itself contain '%'
        return M.cannot_tell(cp, what)
    for d, dirs, _f in os.walk(cp, followlinks=False, onerror=err.append):
        if err:
            return unreadable(type(err[0]).__name__)
        st["dirs"] += 1
        if time.time() - t0 > cap:
            return "keep-marker scan did not finish in %g s: cannot tell whether a %s at or below %s holds it (retried next pass)" % (cap, M.KEEP_MARK, cp)
        mp = os.path.join(d, M.KEEP_MARK)
        if os.path.exists(mp):
            st["markers"] += 1
            live = _marker_live(mp, now)
            if live is None:
                return M.cannot_tell(mp, "unreadable marker")
            if live:
                return "keep marker %s at or below %s (owner's explicit hold, no free-disk floor, max 48 h)" % (M.KEEP_MARK, d)
        if d.count("/") - base >= depth:
            dirs[:] = []
    if err:                              # a mode-000 cp yields nothing at all: os.walk reports it only through onerror
        return unreadable(type(err[0]).__name__)
    return None


def lane_post_guard_active():
    """FLEET-FIX 12-17: lane_post_recent reads ~/coord/lanes/posts, which exists on the HUB only; on a build host the 24 h lane-post protection is a no-op
    (the 12-17 05:08Z epyc7 deletion of SIGN-QC-HEAD-R2/handoff_stage2_freeze was protected by it on the hub and by nothing on epyc7).  run() says so loudly."""
    return os.path.isdir(os.path.expanduser("~/coord/lanes/posts"))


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
    kt_markers = []
    why_n = {}                           # refusal reasons of this pass by class (over-protection and "cannot tell" passes must be visible)
    scan = {"dirs": 0, "markers": 0, "max_dirs": 0}      # R-90 12-16: how much work the marker walk cost this pass, and the worst single entry
    free0 = {r: free_gb(r) for r in roots}
    post_guard = lane_post_guard_active()
    if LANE_POST and not post_guard:
        print("OT-SWEEP WARNING: the lane-post protection (a lane with a hub post < 24 h is not swept) is INACTIVE on this host (no ~/coord/lanes/posts): "
              "only .ot-keep-until leases, live processes and the recent-write rule (mtime 15 min; copied data 180 min) protect a lane's data here", file=sys.stderr, flush=True)
    recent_mode = G.recent_guard_mode()
    if recent_mode != "mtime+ctime":
        print("OT-SWEEP WARNING: the recent-write guard runs MTIME-ONLY (OT_GUARD_RECENT_CTIME=0): data copied or restored with its original mtimes "
              "(cp -p, rsync -a, tar x, hard links) reads as idle and can be deleted at the next pass", file=sys.stderr, flush=True)
    for r in roots:
        for lane in sorted(os.listdir(r)):
            lp = os.path.join(r, lane)
            if lane in INFRA or not os.path.isdir(lp) or os.path.islink(lp):
                continue
            # R39-1210 (COORD item 53): a lane dir can be leased as a whole with <lane dir>/.ot-keep-until (first line: epoch; at most 7 days from the file's
            # mtime, 150 GB free-disk floor as for entries), so a lane need not run a loop that touches every entry
            if LANE_MARKER and G.keep_marker_refusal(lp, max_s=LANE_KEEP_MAX_S):
                why_n["lane keep marker"] = why_n.get("lane keep marker", 0) + 1
                continue
            # OPS-LANE 12-14 (COORD B1): on the hub a lane that posted in the last 24 h is working; its entries are not swept at all.
            # R-90 12-16: ungated, like keep_marker_refusal immediately above -- the fork gated this on --apply, so a DRY pass counted those
            # entries as deleted and never emitted the counter.  A dry run that reports a different outcome from the real one is untrustworthy.
            if LANE_POST and lane_post_recent(lane):
                why_n["lane post < 24 h"] = why_n.get("lane post < 24 h", 0) + 1
                continue
            units = dead_units()             # re-read per lane: a unit that dies during a 3000 s pass still holds its kit in this pass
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
                mscan = {"dirs": 0, "markers": 0}
                mwhy = marker_below(cp, time.time(), cap_s=max(1.0, min(MARKER_SCAN_S, a.max_seconds - (time.time() - t0))), stats=mscan) if MARKER_BELOW else None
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
                    if "KEEP-TREE" in why:                 # KEEP-TREE 12-22: a marked tree is listed as PROTECTED, dry pass or applied; the marker's own path + owner go to the summary
                        mm = re.search(r"KEEP-TREE marker (\S+) \(owner ([^;)]*)", why)
                        if mm and len(kt_markers) < 50 and mm.group(1) not in {x["marker"] for x in kt_markers}:
                            kt_markers.append({"marker": mm.group(1), "owner": mm.group(2).strip()})
                        if log:
                            log.write(json.dumps({"t": int(time.time()), "path": cp, "protected": why}) + "\n")
                    continue
                dead = dead_unit_refusal(cp, units)      # checked before the size walk: it is O(units) and tells the truer reason
                if dead:
                    tot["refused"] += 1
                    why_n["dead ot-run unit"] = why_n.get("dead ot-run unit", 0) + 1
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
                mf = manifest(cp)        # per-file record of the tree before it goes (DISK-EPYC10 12-16); never blocks the delete
                now = G.live_usage_refusal(cp, fresh=True) or G.kit_consumer_refusal(cp, fresh=True)      # DELETE-SAFETY: the first look can be 20 s (cache) + 60 s (record) + the manifest walk old by now; a stage-2 holder that took its lock meanwhile is seen too (PR-REVIEW-276)
                if now:
                    tot["refused"] += 1
                    why_n[_cls(now)] = why_n.get(_cls(now), 0) + 1
                    continue
                G.log_liveness(G.liveness_row(cp, "ot-sweep", "delete", manifest=mf))   # fsynced BEFORE the delete: a killed pass still says what it removed
                try:
                    rm(cp)
                    tot["deleted"] += 1
                    if log:
                        log.write(json.dumps({"t": int(time.time()), "path": cp, "manifest": mf}) + "\n"); log.flush()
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
    s = {"t": int(time.time()), "summary": True, "applied": bool(a.apply), "freed_gb": freed, **tot, "seconds": int(time.time() - t0), "refused_why": why_n, "keep_tree_markers": kt_markers,
         "marker_scan": scan, "lane_post_guard": "active" if post_guard else "INACTIVE (no ~/coord/lanes/posts on this host)",
         "recent_guard": recent_mode}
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

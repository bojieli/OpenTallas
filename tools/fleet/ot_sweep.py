#!/usr/bin/env python3
"""ot_sweep: OWNER 12-06 (hosts being terminated): every job folder is archived (best effort, elsewhere), deleted, or used by a RUNNING process / container.
No selector, age, keep, lease, listing or signed rule.  This sweep deletes every entry one level below each lane dir of the scratch claude roots
(and the lane dir itself once empty) unless ot_delete_guard.refuse (running-only) says a live process / container uses it.
Infrastructure dirs (the runtime snapshots the units run from, hub coordination, job spool, archive spool) are not job folders and are skipped.
DISK-EPYC10 12-16 (COORD): every applied delete writes a per-file delete manifest first (manifest(), named in the log line), and the kit of an ot-run
unit that died less than OT_SWEEP_DEAD_UNIT_HOLD_S (4 h) ago is refused so its logs can still be read (dead_units()).
Dry unless --apply.  usage: ot_sweep.py [--roots R1,R2] [--max-seconds N] [--log F] [--apply]"""
import argparse, glob, json, os, shutil, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import delete_manifest as MF
import ot_delete_guard as G
import ot_status as ST
import pre_delete_export as PX

LANE_KEEP_MAX_S = 7 * 86400
DEAD_UNIT_HOLD_S = 4 * 3600      # DISK-EPYC10 12-16 (COORD): a dead ot-run unit's kit stays readable for hours, not ~15 min (OT_SWEEP_DEAD_UNIT_HOLD_S)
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
    for k, pat in (("local-live", "running process or container uses"), ("fleet-live", "another host"), ("fleet-list-stale", "fleet live list"),
                   ("docker-no-answer", "docker did not answer"), ("recent-write", "written in the last"), ("scan-unfinished", "recent-write scan"), ("scan-unfinished", "keep-marker scan"),
                   ("sealed", "sealed"), ("keep", "keep marker"), ("spool", "spool"), ("symlink", "symlink"), ("shallow", "too shallow")):
        if pat in w:
            return k
    return "other"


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
            units = dead_units()             # re-read per lane: a unit that dies during a 3000 s pass still holds its kit in this pass
            for c in sorted(os.listdir(lp)):
                if time.time() - t0 > a.max_seconds:
                    break
                # The shared Git mirror owns linked worktree metadata across lanes.
                if lane == "warm" and c == "OpenTallas.git":
                    continue
                cp = os.path.join(lp, c)
                why = G.refuse(cp)
                if why:
                    tot["refused"] += 1
                    why_n[_cls(why)] = why_n.get(_cls(why), 0) + 1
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
                now = G.live_usage_refusal(cp, fresh=True)      # DELETE-SAFETY: the first look can be 20 s (cache) + 60 s (record) + the manifest walk old by now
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

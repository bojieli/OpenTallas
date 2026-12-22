#!/usr/bin/env python3
"""live_lanes.py -- the live-lane map (P-DEAD-LANE-ROUTING, FABLE-FLOW-0847 A16, COORD 11-26).

lanes/LIVE-LANES.tsv: lane, die, classes, agent, last_post, status (live|dead), integrator.
Every watchdog notice (PLATEAU, NOPROG, SMELL, FLEET-WATCH, VIS-REOWN, CBC-RULES, OWNERS-SWEEP) is posted through post.sh, whose
tools/post_redirect.py consults this map: a notice addressed to a `dead` lane also reaches its die integrator (the `integrator` column).

    live_lanes.py build --spec live_spec.tsv --dead-from COORD-LANES-1125-2005.tsv --posts lanes/posts --out lanes/LIVE-LANES.tsv
    live_lanes.py resolve NAME [--map lanes/LIVE-LANES.tsv]         -> the lane that should receive a notice for NAME
spec columns: lane, die, classes, agent
"""
import argparse
import csv
import datetime
import os
import re
import sys

COLS = ["lane", "die", "classes", "agent", "last_post", "status", "integrator", "evidence"]   # LEDGER-INTEG 12-05: evidence = why the status is what it is
# TABLE-HYGIENE 12-05 (FABLE-REVIEW-R3 Q27): the five die / fleet integrators are dead; their notices go to COORD, QC ones to the live QC publisher
INTEGRATOR = {"S81": "COORD", "HEAD": "COORD", "QC": "QC-PUB", "KV": "COORD", "FLEET": "COORD"}
# TABLE-HYGIENE 12-05: lanes also stamp "2026-12-05T08:14:30-08:00" / without the "- " bullet (CODEX-* posts were absent from LIVE-LANES.tsv)
STAMP = re.compile(r"^(?:- )?(\d{4}-\d{2}-\d{2})[ T](\d{2}:\d{2})(?::\d{2})?(Z| UTC)?")
# FLEET-FIX 12-17 (R78 C2): DIE-QC posts "- 17:46 DIE-QC ..." every 30 min with no date, so it read dead since 12-12.  A time-only stamp is read
# only on the LAST such line of a file and anchored to the file's mtime (it must be within 90 min of it: the line is what the last write appended)
TIME_ONLY = re.compile(r"^(?:- )?(\d{2}):(\d{2})(?::\d{2})?\s")
DIE_TOKEN = re.compile(r"(?:^|[-_.])(S81|HEAD|QC|KV|FLEET)(?:[-_.]|$)", re.I)


def read_tsv(path):
    try:
        with open(path, newline="") as fh:
            return list(csv.DictReader(fh, delimiter="\t"))
    except OSError:
        return []


def post_file(posts_dir, lane):
    """posts/<lane>.md, case-insensitively (post.sh folds a lane to its first spelling: head-int-r2.md for HEAD-INT-R2)."""
    p = os.path.join(posts_dir, lane + ".md")
    if os.path.exists(p):
        return p
    cf = (lane + ".md").casefold()
    try:
        for f in os.listdir(posts_dir):
            if f.casefold() == cf:
                return os.path.join(posts_dir, f)
    except OSError:
        pass
    return p


def hub_stamp(day, hhmm, utc="", now=None):
    """-> "YYYY-MM-DD HH:MM" on the hub clock (UTC-8 here, as `since` below); a stamp marked UTC, or one in the future (an epyc UTC clock labelled PST), is moved"""
    now = now or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).replace(tzinfo=None)
    try:
        t = datetime.datetime.strptime(day + " " + hhmm, "%Y-%m-%d %H:%M")
    except ValueError:
        return ""
    if utc or t > now + datetime.timedelta(minutes=10):
        t -= datetime.timedelta(hours=8)
    return "" if t > now + datetime.timedelta(minutes=10) else t.strftime("%Y-%m-%d %H:%M")


def time_only_stamp(path, lines, now=None):
    """-> "YYYY-MM-DD HH:MM" for the last undated "HH:MM" line of `lines` when the trailing run of them is a cadence, anchored to the mtime of `path`; "" otherwise"""
    run = []                                 # the undated HH:MM lines after the last dated line, in file order
    for ln in lines:
        m = TIME_ONLY.match(ln)
        if m:
            hh, mm = int(m.group(1)), int(m.group(2))
            if hh > 23 or mm > 59:           # "- 99:99 x" is not a time; it neither counts nor breaks the run
                continue
            run.append(hh * 60 + mm)
        elif STAMP.match(ln):
            run = []                         # a dated line after them is the newer evidence
    # R78 PR-REVIEW-150 D3: ONE undated line proves nothing (a touch of a file at the same clock time on another day, rsync / git rewriting it,
    # stamps it as today).  A cron-style cadence is the evidence: the last THREE undated times must strictly advance by 1 min .. 6 h each
    # (one midnight wrap allowed); a single line or a flat / backwards series is ignored.
    if len(run) < 3:
        return ""
    tail = run[-3:]
    for x, y in zip(tail, tail[1:]):
        gap = (y - x) % 1440
        if not 1 <= gap <= 360:
            return ""
    try:
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(path), datetime.timezone(datetime.timedelta(hours=-8))).replace(tzinfo=None)
    except OSError:
        return ""
    t = mt.replace(hour=run[-1] // 60, minute=run[-1] % 60, second=0, microsecond=0)
    if t > mt + datetime.timedelta(minutes=10):
        t -= datetime.timedelta(days=1)
    return t.strftime("%Y-%m-%d %H:%M") if mt - t <= datetime.timedelta(minutes=90) else ""


def last_post(posts_dir, lane):
    """newest stamp in posts/<lane>.md and in posts-auto/<lane>.md (the ot-run automatic lines, split out 12-05: a running job is still lane activity)"""
    last = ""
    for d in (posts_dir, posts_dir.rstrip("/") + "-auto"):
        try:
            pf = post_file(d, lane)
            with open(pf, errors="replace") as fh:
                seen = set()
                lines = fh.readlines()
                last = max(last, time_only_stamp(pf, lines))
                for ln in lines:
                    m = STAMP.match(ln)
                    if m:
                        # LEDGER-INTEG 12-05: a line whose text (stamp removed) repeats an earlier line of the file is a templated heartbeat
                        # (CODEX-R 18:40 and 19:10 identical, CODEX-AC prE_ec 17:55 = 18:25): it never advances last_post
                        body = " ".join(ln[m.end():].split())
                        if body in seen:
                            continue
                        seen.add(body)
                        last = max(last, hub_stamp(*m.groups(default="")))
        except OSError:
            pass
    return last


def own_post(posts_dir, lane):
    """has the lane itself written a stamped line (posts-auto holds only ot-run's automatic job lines)"""
    try:
        pf = post_file(posts_dir, lane)
        with open(pf, errors="replace") as fh:
            lines = fh.readlines()
        return any(STAMP.match(ln) for ln in lines) or bool(time_only_stamp(pf, lines))
    except OSError:
        return False


def mark_jobs_only(rows, posts_dir, heartbeats=()):
    """REVIEW-R23 D6: an empty post file read as a live lane because job lines advanced it"""
    for r in rows:
        if r.get("status") == "live" and r["lane"] not in heartbeats and not own_post(posts_dir, r["lane"]):
            r["status"] = "live-with-jobs"
            r["evidence"] = "automatic job lines only: no stamped post by the lane"
    return rows


def infer_die(lane):
    m = DIE_TOKEN.search(lane)
    return m.group(1).upper() if m else ""


SCRATCH_LANE = re.compile(r"/srv/opentallas-scratch[0-9]*/claude/([A-Za-z0-9._+@=~-]+)")


def running_job_lanes(proc="/proc"):
    """FLEET-OPS-R5 11-29 (COORD 1.21): lane dirs (casefolded) of the ot-run jobs running on this host: the first path component under .../claude/ of the --dir of every
    ot-run command line (the ot-run lease owner is the same name).  One /proc scan, no lease-file reads (the lease dir holds ~26 000 files)."""
    out = set()
    try:
        pids = [p for p in os.listdir(proc) if p.isdigit()]
    except OSError:
        return out
    for p in pids:
        try:
            with open(os.path.join(proc, p, "cmdline"), "rb") as fh:
                argv = fh.read().decode("latin1").split("\0")
        except OSError:
            continue
        if not any(os.path.basename(a) == "ot-run" for a in argv[:3]) or "--dir" not in argv:
            continue
        i = argv.index("--dir")
        m = SCRATCH_LANE.match(argv[i + 1]) if i + 1 < len(argv) else None
        if m:
            out.add(m.group(1).casefold())
    return out


def running_lanes_from_probes(raw_dir):
    """COORD 12-11 (R47): lane dirs (casefolded) of the containers that RUN (not paused) on any host, from GAP-AUDIT/raw/probe_<host>.tsv 'C' lines
    (C, id, name, paused, started, mounts, args): the first path component under .../claude/ of every mounted source path."""
    out = set()
    try:
        names = [f for f in os.listdir(raw_dir) if f.startswith("probe_") and f.endswith(".tsv")]
    except OSError:
        return out
    for f in names:
        try:
            with open(os.path.join(raw_dir, f), errors="replace") as fh:
                for ln in fh:
                    p = ln.rstrip("\n").split("\t")
                    if len(p) < 6 or p[0] != "C" or p[3].lower() == "true":
                        continue
                    for m in SCRATCH_LANE.finditer(p[5]):
                        out.add(m.group(1).casefold())
        except OSError:
            continue
    return out


def lane_state(lp, lane, active_since, idle_since, running, integrator=False):
    """COORD 12-11 (R47): live = stamped post within the window (6 h); live-with-jobs = no recent post but a running unit or container; idle = neither but the
    last post is newer than idle_since (24 h); dead = otherwise.  Without active_since every lane is live (old behaviour)."""
    if not active_since or integrator or (lp != "" and lp >= active_since):
        return "live"
    if lane.casefold() in running:
        return "live-with-jobs"
    if idle_since and lp != "" and lp >= idle_since:
        return "idle"
    return "dead"


DATE_SUFFIX = re.compile(r"^(?P<base>.+)-(?P<mm>0[1-9]|1[0-2])(?P<dd>0[1-9]|[12][0-9]|3[01])$")


def successor_lanes(posts_dir, lane):
    """COORD 12-22: a lane that restarts under `<LANE>-MMDD` (S81-COLUMNS-1222 after S81-COLUMNS-1221 after S81-COLUMNS) is the same lane.  Only an exact
    base + dash + a valid MMDD date counts: S81-COLUMNS-EXTRA, PLAN-GROWTH-2 (for PLAN-GROWTH-1) and a lane that merely starts with the same words do not."""
    base = lane.casefold()
    found = []
    for d in (posts_dir, posts_dir.rstrip("/") + "-auto"):
        try:
            names = os.listdir(d)
        except OSError:
            continue
        for f in names:
            m = DATE_SUFFIX.match(f[:-3]) if f.endswith(".md") else None
            if m and m.group("base").casefold() == base and f[:-3].casefold() != base:
                found.append(f[:-3])
    return sorted(set(found))


def with_successors(rows, posts_dir, active_since, idle_since, running):
    """a row takes the newest post / running unit of its date-suffixed successors, so a notice to the base name reaches the live successor"""
    for x in rows:
        if x["lane"] in INTEGRATOR.values():
            continue
        succ = successor_lanes(posts_dir, x["lane"])
        if not succ:
            continue
        lp = max([x["last_post"]] + [last_post(posts_dir, s) for s in succ])
        succ_running = any(s.casefold() in running for s in succ)
        x["last_post"] = lp
        if active_since:
            x["status"] = lane_state(lp, x["lane"], active_since, idle_since, running | ({x["lane"].casefold()} if succ_running else set()))
    return rows


def build(spec, dead_rows, posts_dir, active_since="", running=(), pins=None, heartbeats=None, idle_since=""):
    """status per lane_state(): live / live-with-jobs (a unit of the lane runs: `running`, casefolded lane dir names) / idle (last post newer than `idle_since`) / dead; die integrators are live"""
    running = {x.casefold() for x in running}
    pins = {k.casefold(): v for k, v in (pins or {}).items()}                  # lane -> "YYYY-MM-DD HH:MM" the lane was pinned dead
    heartbeats = {k.casefold(): v for k, v in (heartbeats or {}).items()}      # lane -> "YYYY-MM-DD HH:MM" of lanes/heartbeat/<LANE>
    out, seen = [], set()

    def fin(rows):
        """LEDGER-INTEG 12-05: heartbeat-liveness. A heartbeat file written by the running agent (bin/lane-heartbeat.sh) within the window makes a lane live;
        a PINNED lane (agent known gone, lanes/DEAD-PINS.tsv) stays dead whatever its post file, auto lines or jobs say, until a heartbeat newer than the pin."""
        for x in rows:
            k = x["lane"].casefold()
            hb = heartbeats.get(k, "")
            fresh = bool(hb) and (not active_since or hb >= active_since)
            if k in pins:
                alive = fresh and hb > pins[k]
                x["status"] = "live" if alive else "dead"
                x["evidence"] = "heartbeat after pin" if alive else "pinned dead since %s (post/job activity not trusted)" % pins[k]
            elif fresh:
                x["status"], x["evidence"] = "live", "heartbeat %s" % hb
            else:
                st = x["status"]
                x["evidence"] = ("post %s" % x["last_post"] if st == "live" else "running unit or container, last post %s" % (x["last_post"] or "none") if st == "live-with-jobs"
                                 else "no unit or container running, last post %s (under 24 h): wake or replace if work is expected" % x["last_post"] if st == "idle"
                                 else "no heartbeat, no recent post, no running unit or container")
        return rows
    for r in spec:
        d = r["die"].upper()
        lp = last_post(posts_dir, r["lane"])
        # COORD 11-26 14:52: a lane with no post in the window is pruned from the live map (die integrators stay: notices fall through to them)
        out.append({"lane": r["lane"], "die": d, "classes": r.get("classes", ""), "agent": r.get("agent", "") or "-",
                    "last_post": lp, "status": lane_state(lp, r["lane"], active_since, idle_since, running, r["lane"] in INTEGRATOR.values()), "integrator": INTEGRATOR.get(d, "COORD"), "evidence": ""})
        seen.add(r["lane"])
    for r in dead_rows:
        if r["lane"] in seen:
            continue
        d = (r.get("die") or infer_die(r["lane"])).upper()
        lp = last_post(posts_dir, r["lane"])      # COORD 1.21: a stood-down lane that posts again, or runs a job, is live again (it was dead whatever its last post)
        out.append({"lane": r["lane"], "die": d, "classes": r.get("owns", ""), "agent": r.get("claude_agent", "") or "-",
                    "last_post": lp, "status": lane_state(lp, r["lane"], active_since, idle_since, running) if active_since else "dead", "integrator": INTEGRATOR.get(d, "COORD"), "evidence": ""})
        seen.add(r["lane"])
    if active_since:  # every other lane with a posts file: live when it posted since `active_since` ("YYYY-MM-DD HH:MM"), else dead
        have = {x["lane"].casefold() for x in out}
        for f in sorted(os.listdir(posts_dir)):
            if not f.endswith(".md") or f[:-3].casefold() in have:
                continue
            lane = f[:-3]
            lp = last_post(posts_dir, lane)
            d = infer_die(lane)
            out.append({"lane": lane, "die": d, "classes": "", "agent": "-", "last_post": lp,
                        "status": lane_state(lp, lane, active_since, idle_since, running), "integrator": INTEGRATOR.get(d, "COORD"), "evidence": ""})
            have.add(lane.casefold())
    return fin(with_successors(out, posts_dir, active_since, idle_since, running))


def resolve(name, rows):
    """lane that should receive a notice for NAME: itself when live or unknown, else the die integrator of a dead lane."""
    for r in rows:
        if r["lane"].casefold() == name.casefold():
            return r["lane"] if r["status"] in ("live", "live-with-jobs", "idle") else r["integrator"]
    return name


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--spec", required=True)
    b.add_argument("--dead-from", default="")
    b.add_argument("--posts", required=True)
    b.add_argument("--out", required=True)
    b.add_argument("--dead-out", default="", help="write the dead rows here (post_redirect reads both files); --out then holds live lanes only")
    b.add_argument("--active-hours", type=float, default=0, help="also add every posting lane: live when it posted within this many hours")
    b.add_argument("--pins", default="", help="DEAD-PINS.tsv (lane, since, reason): lanes whose agent is gone; never revived by post mtime, auto lines or jobs")
    b.add_argument("--idle-hours", type=float, default=0, help="a lane with no recent post and no running unit is idle (not dead) while its last post is newer than this many hours")
    b.add_argument("--probes-dir", default="", help="GAP-AUDIT/raw: running containers on every host count as running units of their lane")
    b.add_argument("--heartbeat-dir", default="", help="lanes/heartbeat: <LANE> files touched by the live agent (bin/lane-heartbeat.sh)")
    r = sub.add_parser("resolve")
    r.add_argument("name")
    r.add_argument("--map", default="/home/ubuntu/coord/lanes/LIVE-LANES.tsv")
    a = ap.parse_args(argv)
    if a.cmd == "resolve":
        print(resolve(a.name, read_tsv(a.map)))
        return 0
    since = ""
    if a.active_hours:
        since = (datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))) - datetime.timedelta(hours=a.active_hours)).strftime("%Y-%m-%d %H:%M")
    pins = {r["lane"]: r["since"] for r in read_tsv(a.pins) if r.get("lane")} if a.pins else {}
    hbs = {}
    if a.heartbeat_dir and os.path.isdir(a.heartbeat_dir):
        for f in os.listdir(a.heartbeat_dir):
            t = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(a.heartbeat_dir, f)), datetime.timezone(datetime.timedelta(hours=-8)))
            hbs[f] = t.strftime("%Y-%m-%d %H:%M")
    idle = (datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))) - datetime.timedelta(hours=a.idle_hours)).strftime("%Y-%m-%d %H:%M") if a.idle_hours else ""
    run = (running_job_lanes() | running_lanes_from_probes(a.probes_dir)) if since else ()
    rows = build(read_tsv(a.spec), read_tsv(a.dead_from) if a.dead_from else [], a.posts, since, run, pins, hbs, idle)
    mark_jobs_only(rows, a.posts, hbs)
    liveish = ("live", "live-with-jobs")
    live_rows = [x for x in rows if x["status"] in liveish] if a.dead_out else rows
    for path, rs in ((a.out, live_rows), (a.dead_out, [x for x in rows if x["status"] not in liveish])):
        if not path:
            continue
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(rs)
    print(", ".join("%d %s" % (sum(1 for x in rows if x["status"] == k), k) for k in ("live", "live-with-jobs", "idle", "dead")) + f" -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

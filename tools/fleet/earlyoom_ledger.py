#!/usr/bin/env python3
"""earlyoom_ledger (FLEET-FIX 12-22, COORD): every earlyoom kill of a host goes into ~/.local/state/ot-kill-ledger.jsonl and the owning lane gets a notice.

Measured 12-22 11:18-11:21Z on epyc13: about 14 victims (kv3_pv_v1n placement, kv3_hgi_v7, a merged-DRC klayout) and no line in ot-kill-ledger.jsonl.  The only
record was `ot-heavy-reconcile --exit-report`, which matches earlyoom's pid against the pids sampled from the job's own scope: a victim inside a docker container
(klayout, openroad of a plan kit) is not in that scope, so it was never reported.  This reads the earlyoom journal itself (all pids), records one line per pid
(earlyoom re-sends SIGTERM every 10 s), names the lane when the pid was sampled by a job whose meta.UNIT names a /claude/<LANE>/ dir (today meta.UNIT is only 'GB class', so most victims are 'unknown' and go to COORD: ot-heavy should write the cwd into meta) and writes a notice
line per lane to ~/.local/state/ot-kill-notices.jsonl; with --post it also posts it on the hub (best effort).  Run from a timer on every host; never raises."""
import json
import os
import re
import shlex
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_kill_ledger as KL  # noqa: E402

EO_RE = re.compile(r"^(\S+) .*earlyoom\[\d+\]: sending (SIG\w+) to process (\d+) uid \d+ \"([^\"]*)\".*?VmRSS (\d+) MiB")
STATE = os.path.expanduser("~/.local/state/earlyoom-ledger.json")      # {"since": "YYYY-mm-dd HH:MM:SS", "seen": {"<pid>:<start>": epoch}}
KEEP_S = 2 * 86400
OVERLAP_S = 120        # each run re-reads this much of the last window; the seen set removes the repeats
NOTICES = os.path.expanduser("~/.local/state/ot-kill-notices.jsonl")
PIDDIR = "/var/tmp/ot-heavy"


def parse_kills(lines):
    """[(iso_time, signal, pid, comm, rss_mib)], one per pid"""
    seen, out = set(), []
    for ln in lines:
        m = EO_RE.match(ln)
        if m and m[3] not in seen:
            seen.add(m[3])
            out.append((m[1], m[2], int(m[3]), m[4], int(m[5])))
    return out


def proc_start(pid):
    """the start time (clock ticks since boot) of a live process, '' when it is gone: a pid is only the same victim with the same start"""
    try:
        return open(f"/proc/{pid}/stat").read().rsplit(")", 1)[1].split()[19]
    except (OSError, IndexError):
        return ""


def kill_key(pid, t):
    return f"{pid}:{proc_start(pid) or t[:13]}"      # a dead victim: the hour of its first SIGTERM


def lane_of_text(text):
    m = re.search(r"/claude/([A-Za-z0-9_.-]+)/", text or "")
    return m[1] if m else ""


def owner_of(pid, piddir=PIDDIR):
    """(unit, lane) of the job that sampled this pid into pids.UNIT, or ("", "")"""
    try:
        names = os.listdir(piddir)
    except OSError:
        return "", ""
    for n in names:
        if n.startswith("pids."):
            try:
                if str(pid) in open(os.path.join(piddir, n)).read().split():
                    unit = n[5:]
                    try:
                        meta = open(os.path.join(piddir, "meta." + unit)).read()
                    except OSError:
                        meta = ""
                    return unit, lane_of_text(meta)
            except OSError:
                continue
    return "", ""


def record_kills(kills, ledger=None, notices=None, piddir=PIDDIR, lane_of=None, host=None, seen=None):
    """write one ledger line per kill + one notice line; -> [notice].  seen: {key: epoch} of the kills of earlier runs (updated here)"""
    out = []
    for t, sig, pid, comm, rss in kills:
        if seen is not None:
            k = kill_key(pid, t)
            if k in seen:
                continue
            seen[k] = time.time()
        unit, lane = owner_of(pid, piddir)
        if not lane and lane_of:
            lane = lane_of(pid) or ""
        why = f"EARLYOOM {sig} to {comm} pid {pid} VmRSS {rss / 1024:.1f} GiB at {t}: host memory exhausted" + (f"; unit {unit}" if unit else "")
        KL.record(who="earlyoom", why=why, unit=unit, target=pid, tool="earlyoom_ledger", cls="oom", echo=False, path=ledger)
        n = {"t": t, "host": host or os.uname().nodename, "lane": lane or "unknown", "unit": unit, "comm": comm, "pid": pid, "rss_gib": round(rss / 1024, 1), "text": why}
        out.append(n)
        try:
            p = notices or NOTICES
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "a").write(json.dumps(n, sort_keys=True) + "\n")
        except OSError:
            pass
    return out


def journal_lines(since):
    for pre in ([], ["sudo", "-n"]):
        try:
            r = subprocess.run(pre + ["journalctl", "-u", "earlyoom", "--since", since, "-o", "short-iso", "--no-pager"], capture_output=True, text=True, timeout=60)
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.splitlines()
        except (OSError, subprocess.SubprocessError):
            pass
    return []


def post_text(lane, ns):
    by = {}
    for n in ns:
        by.setdefault(n["comm"], []).append(n)
    host = ns[0]["host"]
    parts = ", ".join(f"{c} x{len(v)}" for c, v in sorted(by.items()))
    units = sorted({n["unit"] for n in ns if n["unit"]})
    return (f"[EARLYOOM] {host}: {len(ns)} process(es) killed for host memory between {ns[0]['t']} and {ns[-1]['t']}: {parts}"
            + (f"; units {' '.join(units)}" if units else "")
            + f" (lane {lane}). A result of this window with exit 137/143 is void: resume from the last stage. Ledger: ~/.local/state/ot-kill-ledger.jsonl on {host}")


def post(lane, ns, run=None):
    """ONE post per run and lane; every argument is quoted for the remote shell (a comm or unit name may hold anything)"""
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, timeout=30).returncode == 0)
    remote = "~/coord/bin/post.sh " + shlex.quote(lane) + " " + shlex.quote(post_text(lane, ns))
    try:
        return run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "intel2", remote])
    except (OSError, subprocess.SubprocessError):
        return False


def load_state(path=None):
    try:
        d = json.load(open(path or STATE))
        return d.get("since", ""), d.get("seen", {})
    except (OSError, ValueError, AttributeError):
        return "", {}


def save_state(since, seen, path=None):
    now = time.time()
    seen = {k: v for k, v in seen.items() if now - v < KEEP_S}
    try:
        p = path or STATE
        os.makedirs(os.path.dirname(p), exist_ok=True)
        json.dump({"since": since, "seen": seen}, open(p, "w"))
    except OSError:
        pass


def main(argv, journal=None, poster=None, state=None, **kw):
    since, seen = load_state(state)
    if not since:
        since = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time() - 1800))
    now = time.time()
    ns = record_kills(parse_kills((journal or journal_lines)(since)), seen=seen, **kw)
    if "--post" in argv:
        lanes = {}
        for n in ns:
            lanes.setdefault(n["lane"] if n["lane"] != "unknown" else "COORD", []).append(n)      # a victim whose lane cannot be named is reported to COORD
        for lane, v in sorted(lanes.items()):
            (poster or post)(lane, v)
    for n in ns:
        print(json.dumps(n, sort_keys=True))
    save_state(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now - OVERLAP_S)), seen, state)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

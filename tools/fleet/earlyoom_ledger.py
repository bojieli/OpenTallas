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
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_kill_ledger as KL  # noqa: E402

EO_RE = re.compile(r"^(\S+) .*earlyoom\[\d+\]: sending (SIG\w+) to process (\d+) uid \d+ \"([^\"]*)\".*?VmRSS (\d+) MiB")
STATE = os.path.expanduser("~/.local/state/earlyoom-ledger.state")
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


def record_kills(kills, ledger=None, notices=None, piddir=PIDDIR, lane_of=None, host=None):
    """write one ledger line per kill + one notice line; -> [notice]"""
    out = []
    for t, sig, pid, comm, rss in kills:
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


def post(n):
    """best effort: a post to the lane on the hub (hosts without outward ssh keep the notice file)"""
    lane = n["lane"] if n["lane"] != "unknown" else "COORD"        # a victim whose lane cannot be named still gets reported, to COORD
    txt = f"[EARLYOOM] {n['host']} killed {n['comm']} (pid {n['pid']}, {n['rss_gib']} GiB) {('of unit ' + n['unit']) if n['unit'] else ''} at {n['t']}: host memory was exhausted, resume from the last stage; see ~/.local/state/ot-kill-ledger.jsonl"
    try:
        return subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "intel2", "~/coord/bin/post.sh", lane, json.dumps(txt)], capture_output=True, timeout=30).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def main(argv):
    try:
        since = open(STATE).read().strip()
    except OSError:
        since = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time() - 1800))
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    for n in record_kills(parse_kills(journal_lines(since))):
        if "--post" in argv:
            post(n)
        print(json.dumps(n, sort_keys=True))
    try:
        os.makedirs(os.path.dirname(STATE), exist_ok=True)
        open(STATE, "w").write(now)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

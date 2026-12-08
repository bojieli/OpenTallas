#!/usr/bin/env python3
"""Hub OOM shield (no sudo): make build tools the first earlyoom/kernel victims and keep the scheduler, count and export
processes at the lowest score an unprivileged user may set (100).  Raising a score is always allowed for our own uid; lowering
works down to the process's oom_score_adj_min.  Loops every 15 s."""
import os
import re
import subprocess
import sys
import time

TOOLS = re.compile(r"^(openroad|sta|yosys|yosys-abc|klayout|verilator_bin|verilator_bin_dbg|cc1plus|cc1|make)$")
CORE = re.compile(r"(autopilot\.py|auto_export\.py|kit_wave\.py|count_hourly|stage1_tally|stage1_backfill|ot_fairshare\.py|release_tree_plan|coord-commit|gap_run)")
TOOL_ADJ, CORE_ADJ = 500, 100                 # 100 = the user manager's own score, the lowest the kernel lets us write


def want(comm, cmd):
    """pure: the score a process should have, or None to leave it"""
    if comm in ("python3", "python", "bash") and CORE.search(cmd.split(" --")[0][:400]):
        return CORE_ADJ
    return TOOL_ADJ if TOOLS.match(comm) else None


KEEP = os.path.expanduser("~/.config/ot-hub-shield.keep")          # one substring of a container mount per line


def kept_ids():
    """ids of the containers whose mounts match the keep list: their tools get the protected score, not the victim score"""
    try:
        pats = [x.strip() for x in open(KEEP) if x.strip() and not x.startswith("#")]
    except OSError:
        return []
    if not pats:
        return []
    r = subprocess.run("docker ps -q --no-trunc | xargs -r docker inspect -f '{{.Id}} {{range .Mounts}}{{.Source}} {{end}}'",
                       shell=True, capture_output=True, text=True, timeout=60)
    return [l.split()[0] for l in r.stdout.splitlines() if any(p in l for p in pats)]


def sweep():
    done = failed = 0
    keep = kept_ids()
    for p in os.listdir("/proc"):
        if not p.isdigit():
            continue
        try:
            with open("/proc/%s/comm" % p) as f:
                comm = f.read().strip()
            with open("/proc/%s/cmdline" % p, "rb") as f:
                cmd = f.read().replace(b"\0", b" ").decode(errors="replace")
            w = want(comm, cmd)
            if w is None:
                continue
            with open("/proc/%s/oom_score_adj" % p) as f:
                cur = int(f.read())
            if w == TOOL_ADJ and keep:
                with open("/proc/%s/cgroup" % p) as f:
                    if any(i in f.read() for i in keep):
                        if cur <= CORE_ADJ:
                            continue
                        w = CORE_ADJ
            if cur == w or (w == TOOL_ADJ and (cur > w or cur <= -1000)):    # never touch a die job protected at -1000
                continue
            with open("/proc/%s/oom_score_adj" % p, "w") as f:
                f.write(str(w))
            done += 1
        except OSError:
            failed += 1
    return done, failed


if __name__ == "__main__":
    last = 0
    while True:
        d, bad = sweep()
        if d or time.time() - last > 3600:
            print("ot-hub-shield: set %d, refused %d" % (d, bad), flush=True)
            last = time.time()
        if "--once" in sys.argv:
            break
        time.sleep(15)

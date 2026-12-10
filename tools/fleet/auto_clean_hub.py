#!/usr/bin/env python3
"""Watch the configured scratch maintenance timer and report reclaimed space.

Hosts that enable ot-auto-clean use its completion stamp and disk log.
Hosts with only ot-wave-retire enabled use its applied completion summaries.
The hub cron alerts on stale completion and reports reclaimed space every four hours.
usage: auto_clean_hub.py [--hosts h1,h2] [--report] [--dry]"""
import concurrent.futures as cf, fcntl, json, os, re, subprocess, sys, time

HOSTS = ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]   # TABLE-HYGIENE 12-05: intel1 / epyc2 terminated   # DISK 12-01: the hub runs the same timer and is watched like every live host
STATE = os.path.expanduser("~/.local/state/auto-clean")
RT = "/srv/opentallas-scratch2/claude/rt/current/tools/fleet"
REPORT_EVERY_S = 4 * 3600
STALE_S = 90 * 60
POST = os.path.expanduser("~/coord/bin/post.sh")
SSH = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", "-o", "ControlPath=none"]


def retirement_summary(line):
    """Parse a completed, applied wave retirement pass."""
    if not line.startswith("{"):
        return None
    try:
        row = json.loads(line)
    except ValueError:
        return None
    if (row.get("summary") is True and row.get("applied") is True
            and isinstance(row.get("t"), (int, float)) and isinstance(row.get("gb"), (int, float))):
        return row
    return None


def read_status(host, run=subprocess.run):
    """Return last completion age, report lines, and the timer responsible for them."""
    legacy = "ot-auto-clean.timer"
    retire = "ot-wave-retire.timer"
    cmd = (
        f"legacy=$(systemctl --user is-enabled {legacy} 2>/dev/null); "
        f"retire=$(systemctl --user is-enabled {retire} 2>/dev/null); "
        'if { [ "$legacy" = disabled ] || [ "$legacy" = not-found ]; } && [ "$retire" = enabled ]; then '
        f"echo {retire}; echo ---; "
        # The service writes the durable receipt before printing its journal line.
        "grep '\"summary\"[[:space:]]*:[[:space:]]*true' ~/.local/state/ot-wave-retire/log.jsonl 2>/dev/null | tail -n 24; "
        "journalctl --user-unit=ot-wave-retire.service --since '5 hours ago' "
        "--grep='summary.*true' --no-pager -o cat 2>/dev/null; "
        "else cat ~/.local/state/auto-clean/last-pass 2>/dev/null; echo ---; "
        "tail -n 120 ~/.local/state/auto-clean/host.log 2>/dev/null; fi"
    )
    try:
        r = run(SSH + [host, cmd], capture_output=True, text=True, timeout=60)
        head, _, tail = (r.stdout or "").partition("---\n")
        lines = tail.splitlines()
        if head.strip() == retire:
            summaries = {row["t"]: line for line in lines if (row := retirement_summary(line))}
            last = max(summaries, default=None)
            return time.time() - last if last is not None else None, list(summaries.values()), retire
        return time.time() - float(head.strip()) if head.strip() else None, lines, legacy
    except Exception:
        return None, [], legacy


def freed_since(lines, since):
    """GB freed (sum of positive after-before) by passes logged after `since` (epoch)"""
    tot = 0.0
    for l in lines:
        row = retirement_summary(l)
        if row:
            if row["t"] > since:
                tot += row["gb"]
            continue
        m = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) .*before_gb=(\d+) free_gb=(\d+)", l)
        if not m:
            continue
        try:
            if time.mktime(time.strptime(m.group(1), "%Y-%m-%d %H:%M:%S")) > since:
                tot += max(0, int(m.group(3)) - int(m.group(2)))
        except ValueError:
            pass
    return tot


def watchdog(hosts, st, now=None, run=subprocess.run, poster=None):
    """ALERT (one per host per hour) when a host's last pass is older than STALE_S or missing; -> ({host: lines}, [alerts])"""
    now = now or time.time(); alerts, logs = [], {}
    al = st.setdefault("alerted", {})
    for h in hosts:
        age, lines, timer = read_status(h, run); logs[h] = lines
        if (age is None or age > STALE_S) and now - al.get(h, 0) >= 3600:
            al[h] = now
            t = "ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] %s: the cleanup timer has not completed a pass for %s (limit %d min): check `systemctl --user status %s` on %s" % (
                h, "ever" if age is None else "%d min" % (age / 60), STALE_S // 60, timer, h)
            alerts.append(t)
            (poster or (lambda x: subprocess.run(["bash", POST, "FLEET-OPS-R", x], capture_output=True, timeout=120)))(t)
    return logs, alerts


FAILED_UNITS_RE = re.compile(r"^[^A-Za-z0-9]*((?:ot-[A-Za-z0-9_.@-]+|wt-reaper)\.service)\s", re.M)


def failed_units(host, run=subprocess.run):
    """FAILED-UNITS-1119 (COORD, FABLE-FLOW-1355: the disk auto-prune unit failed 203/EXEC every 10 min on intel1 and epyc2 for 15 h, unseen): the ot-* / wt-reaper user units of a host that are in
    state failed.  -> sorted unit names ([] when none, None when the host did not answer)"""
    try:
        r = run(SSH + [host, "systemctl --user --failed --no-legend --plain 2>/dev/null"], capture_output=True, text=True, timeout=60)
    except Exception:
        return None
    if r.returncode not in (0, 1):
        return None
    return sorted({m.group(1) for m in FAILED_UNITS_RE.finditer(r.stdout or "")})


def top_writers(host, run=subprocess.run, window_h=4):
    cmd = "timeout 900 python3 -I %s/lane_quota.py scan --root /srv/opentallas-scratch2/claude --window-h %d --quota-gb 0" % (RT, window_h)
    try:
        r = run(SSH + [host, cmd], capture_output=True, text=True, timeout=1000)
        d = json.loads((r.stdout or "").strip().splitlines()[-1])
        return sorted(d.items(), key=lambda kv: -kv[1])[:5]
    except Exception:
        return None


def report(freed, now=None, run=subprocess.run, poster=None):
    """freed = {host: GB freed since the last report}; one post with the top 5 writers per host"""
    with cf.ThreadPoolExecutor(max_workers=len(HOSTS)) as ex:
        tw = dict(zip(HOSTS, ex.map(lambda h: top_writers(h, run), HOSTS)))
    parts = []
    for h in HOSTS:
        w = tw.get(h)
        parts.append("%s freed %.0f GB, top writers 4 h: %s" % (h, freed.get(h, 0.0), ", ".join("%s %.0f GB" % kv for kv in w) if w else "scan did not return"))
    with cf.ThreadPoolExecutor(max_workers=len(HOSTS)) as ex:
        fu = dict(zip(HOSTS, ex.map(lambda h: failed_units(h, run), HOSTS)))
    bad = ["%s: %s" % (h, ", ".join(u)) for h, u in fu.items() if u]
    text = "INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: " + " | ".join(parts)
    text += " | FAILED UNITS: " + ("; ".join(bad) if bad else "none") + "".join(" | %s unit state unreadable" % h for h, u in fu.items() if u is None)
    (poster or (lambda t: subprocess.run(["bash", POST, "FLEET-OPS-R", t], capture_output=True, timeout=120)))(text)
    return text


def main(argv=None):
    """watchdog every run; the 4-hourly report"""
    a = sys.argv[1:] if argv is None else argv
    hosts = a[a.index("--hosts") + 1].split(",") if "--hosts" in a else HOSTS
    os.makedirs(STATE, exist_ok=True)
    lk = open(os.path.join(STATE, "lock"), "w")
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return 0
    sf = os.path.join(STATE, "state.json")
    try:
        st = json.load(open(sf))
    except (OSError, ValueError):
        st = {}
    logs, alerts = watchdog(hosts, st)
    for t in alerts:
        print(t)
    now = time.time()
    if "--report" in a or now - st.get("report_t", 0) >= REPORT_EVERY_S:
        since = st.get("report_t", now - REPORT_EVERY_S)
        print(report({h: freed_since(logs.get(h, []), since) for h in hosts}, now))
        st["report_t"] = now
    json.dump(st, open(sf, "w"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

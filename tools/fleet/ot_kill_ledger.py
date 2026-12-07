#!/usr/bin/env python3
"""ot_kill_ledger (FLOW-RESUME 12-06, COORD): one line per kill: who, why, when.

Measured 12-06: 494 ot-run jobs (1,264 job-hours) ended by SIGTERM since 11-20 and 335 of them (662 h) have no sender record anywhere (the host
journal says only "Stopping oth-...scope"); 111 more were `ot-run --cancel` with no reason.  A death with no record cannot be classified
(tool / infra / design / deliberate), so it can be neither resumed nor counted.  Every stop path writes ONE line here before it stops anything:

  record(who, why, unit=..., target=..., tool=..., cls=...)   append to ~/.local/state/ot-kill-ledger.jsonl on the machine that stops
      who   the caller: an explicit name (noprog_watchdog, watchdog.py, a lane) or, by default, OT_LANE + the caller's process chain
      why   free text; "unspecified" is recorded as such (and is itself a finding)
      cls   design | infra | hang | manual | oom | drain | retire | unknown: what the stop means for a resume (flow_fail reads it)
  find(unit=None, target=None, since=None)   the newest matching line, for the DIED post and for flow_resume
  ot_kill_ledger.py show [--unit U] [--since EPOCH] [--tail N]

The line is also printed ("OT-KILL-LEDGER {json}") and sent to the journal (logger -t ot-kill), so a client that watches the job's output and
`journalctl -t ot-kill` both see it.  Stdlib only; never raises: a ledger problem never blocks a stop."""
import json
import os
import re
import subprocess
import sys
import time

LEDGER = os.path.join(os.path.expanduser(os.environ.get("OT_KILL_LEDGER_DIR") or "~/.local/state"), "ot-kill-ledger.jsonl")
MARK = "OT-KILL-LEDGER "
CLASSES = ("design", "infra", "hang", "manual", "oom", "drain", "retire", "unknown")
CLS_RE = (("design", r"design|noprog|no.progress|unsignable|diverg|overflow|converg|setup WNS|DESIGN-FAIL|supersed"), ("hang", r"hang|hung|stall|idle"),
          ("oom", r"\boom\b|memory|earlyoom"), ("drain", r"drain|disk floor|disk full"), ("retire", r"retire|cleanup|reap"),
          ("infra", r"infra|host|reboot|migrat|spill"), ("manual", r"manual|lane|stop all|owner|coord"))


def caller_chain(pid=None, depth=4):
    """'cmd <- parent cmd <- ...' of the calling process's ancestors (the sender, when nobody names one)"""
    out, pid = [], pid or os.getppid()
    for _ in range(depth):
        try:
            cmd = open(f"/proc/{pid}/cmdline").read().replace("\0", " ").strip()
            ppid = int(open(f"/proc/{pid}/stat").read().rsplit(")", 1)[1].split()[1])
        except (OSError, ValueError, IndexError):
            break
        if cmd:
            out.append(f"{pid} {cmd[:140]}")
        if ppid <= 1:
            break
        pid = ppid
    return " <- ".join(out)


def classify(why, cls=None):
    if cls in CLASSES:
        return cls
    for name, rx in CLS_RE:
        if re.search(rx, why or "", re.I):
            return name
    return "unknown"


def record(who=None, why=None, unit=None, target=None, tool=None, cls=None, echo=True, now=None, path=None):
    """-> the record (written when possible)"""
    env = os.environ
    rec = {"t": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(now)), "ts": round(now or time.time(), 1), "host": os.uname().nodename,
           "unit": unit or "", "target": str(target or ""), "tool": tool or os.path.basename(sys.argv[0] or "?"),
           "who": who or env.get("OT_STOP_WHO") or env.get("OT_LANE") or "", "why": (why or env.get("OT_STOP_REASON") or "unspecified")[:400],
           "caller": caller_chain(), "ssh": (env.get("SSH_CLIENT") or "").split(" ")[0]}
    rec["cls"] = classify(rec["why"], cls or env.get("OT_STOP_CLS"))
    if not rec["who"]:
        rec["who"] = "unnamed (see caller)"
    line = json.dumps(rec, sort_keys=True)
    try:
        p = path or LEDGER
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a") as f:
            f.write(line + "\n")
    except OSError:
        pass
    if echo:
        try:
            print(MARK + line, flush=True)
            subprocess.run(["logger", "-t", "ot-kill", line[:900]], capture_output=True, timeout=10)
        except Exception:                       # noqa: BLE001
            pass
    return rec


def read(path=None, tail=4000):
    out = []
    try:
        with open(path or LEDGER, errors="replace") as f:
            for ln in f.readlines()[-tail:]:
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    pass
    except OSError:
        pass
    return out


def find(unit=None, target=None, since=None, path=None, rows=None):
    """the newest record for this unit (exact) or whose target is, contains or lies under `target`; None when there is none"""
    for r in reversed(rows if rows is not None else read(path)):
        if since and float(r.get("ts") or 0) < since:
            break
        if unit and r.get("unit") == unit:
            return r
        t = r.get("target") or ""
        if target and t and (t == target or target.startswith(t.rstrip("/") + "/") or t.startswith(target.rstrip("/") + "/") or t in target):
            return r
    return None


def one_line(r):
    return f"stopped by {r.get('who')} ({r.get('tool')}, class {r.get('cls')}): {r.get('why')} at {r.get('t')}"


def parse_marks(text):
    """the ledger records a job's output carries (OT-KILL-LEDGER lines)"""
    out = []
    for ln in (text or "").splitlines():
        i = ln.find(MARK)
        if i >= 0:
            try:
                out.append(json.loads(ln[i + len(MARK):]))
            except ValueError:
                pass
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["show"]:
        unit = a[a.index("--unit") + 1] if "--unit" in a else None
        since = float(a[a.index("--since") + 1]) if "--since" in a else None
        n = int(a[a.index("--tail") + 1]) if "--tail" in a else 40
        rows = [r for r in read() if (not unit or r.get("unit") == unit) and (not since or float(r.get("ts") or 0) >= since)]
        for r in rows[-n:]:
            print(json.dumps(r, sort_keys=True))
    elif a[:1] == ["record"]:
        kw = {a[i][2:]: a[i + 1] for i in range(1, len(a) - 1, 2) if a[i].startswith("--")}
        record(**{k: v for k, v in kw.items() if k in ("who", "why", "unit", "target", "tool", "cls")})
    else:
        sys.exit(__doc__)

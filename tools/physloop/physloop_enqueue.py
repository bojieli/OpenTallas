#!/usr/bin/env python3
"""physloop_enqueue.py (PHYSLOOP/CORE): kits that fail on OVERFLOW / DRC / a router error enter the physical loop by themselves.

Hook point: the same hourly verdict list AUTOLOOP uses (~/coord/lanes/TYPE-STATUS.tsv, tools/autopilot/type_status.py; its
cause_class already folds in the no-progress watchdog's stops).  An ENTRY, not a gate: it reads verdicts after the kit has
ended, launches detached user units, writes only under ~/coord/lanes, and no kit ever waits for it.
  tick: every physical row (HBM excluded) whose (die, type, kit) is new, or whose loop is in progress, gets one call of
        physloop.py.  Classification is read-only for every die.  A type is applied + verified only when its die is listed
        in "apply", its family is not under redesign, CLASS-OWNERS names no other live owner (physloop.py decides) and
        TYPE-STATUS shows no live job; otherwise classify-only.
Config ~/coord/autopilot/physloop.json {"mode": "run"|"off", "apply": ["QC", "HEAD"], "max_per_tick": 8}; stop file
~/coord/autopilot/physloop.stop.  Ledger ~/coord/lanes/PHYSLOOP.tsv.

  physloop_enqueue.py plan [--coord D]     list, launches nothing
  physloop_enqueue.py tick [--coord D]     the timer
"""
import argparse
import fcntl
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import census as CS  # noqa: E402
import registry as R  # noqa: E402

DEFAULTS = {"mode": "run", "apply": ["QC", "HEAD"], "max_per_tick": 8}
COLS = ("die", "type", "host", "kit", "cause_class", "apply", "unit", "launched", "exit", "verdict", "classes", "owner", "note")
FINAL = ("PASS", "STUCK", "HELD-REDESIGN", "REBUILD-FAILED")


def config(coord):
    try:
        return dict(DEFAULTS, **json.loads((coord / "autopilot/physloop.json").read_text()))
    except (OSError, ValueError):
        return dict(DEFAULTS)


def ledger_read(path):
    try:
        return {(r["die"], r["type"]): r for r in CS.rows_of(path.read_text())}
    except OSError:
        return {}


def ledger_write(path, led):
    tmp = path.with_suffix(".tmp")
    tmp.write_text("\t".join(COLS) + "\n" + "".join(
        "\t".join(str(led[k].get(c, "")).replace("\t", " ").replace("\n", " ") for c in COLS) + "\n" for k in sorted(led)))
    os.replace(tmp, path)


def live_job(row):
    return str(row.get("newest_run", "")).startswith("live") or "live:" in row.get("fix_in_flight", "") or "live:" in row.get("wave_state", "")


def read_state(coord, die, type_id):
    try:
        return json.loads((coord / "lanes/handoff/PHYSLOOP/state" / die / type_id / "autoloop_state.json").read_text())
    except (OSError, ValueError):
        return {}


def unit_active(unit):
    try:                                     # COORD-MOVE 12-06: a ledger unit that still runs on the old hub is alive
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot"))
        import foreign_drivers as _FD
        if _FD.unit_host(unit):
            return True
    except ImportError:
        pass
    r = subprocess.run(["systemctl", "--user", "is-active", unit], capture_output=True, text=True)
    return r.stdout.strip() in ("active", "activating", "deactivating")


def select(rows, led, coord, cfg, active=unit_active):
    """-> [(row, apply?)] to call now, new entries first; updates the ledger rows from the loop states"""
    new, again = [], []
    for row in rows:
        if not CS.physical(row):
            continue
        key = (row["die"], row["type"])
        old = led.get(key)
        st = read_state(coord, *key)
        if old and st:
            old.update(verdict=st.get("verdict", ""), classes=",".join("%s=%s" % kv for kv in sorted(st.get("by_family", {}).items())),
                       owner=st.get("owner_lane", ""))
        if old and old.get("unit") and active(old["unit"]):
            continue
        apply = row["die"] in cfg["apply"] and not R.held(*key) and not live_job(row)
        if not old or old.get("kit") != row["kit_dir"]:
            new.append((row, apply))
        elif st.get("verdict") == "RUNNING" and old.get("apply") == "yes":
            again.append((row, True))
        elif not st:
            again.append((row, apply))          # the earlier call left no state (tool error): once more
    return new + again


def launch(row, apply, coord):
    die, t = row["die"], row["type"]
    unit = "pl-enq-%s-%s-%d" % (die, hashlib.sha256(t.encode()).hexdigest()[:10], int(time.time()))
    log = coord / "lanes/handoff/PHYSLOOP/state" / die / t / "enqueue.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    argv = ["python3", "-B", str(HERE / "physloop.py"), "run", "--die", die, "--type", t, "--kit", row["kit_dir"], "--host", row["host"]]
    if not apply:
        argv.append("--classify-only")
    sh = "exec >> %s 2>&1; %s; echo PL_RC=$?" % (shlex.quote(str(log)), shlex.join(argv + ["--wait"]))
    r = subprocess.run(["systemd-run", "--user", "--collect", "--quiet", "--unit", unit, "--setenv=PATH=%s/.local/bin:/usr/local/bin:/usr/bin:/bin" % Path.home(),
                        "--nice=5", "bash", "-c", sh], capture_output=True, text=True)
    return unit, "" if r.returncode == 0 else r.stderr.strip()[:200]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("plan", "tick"))
    ap.add_argument("--coord", default=os.path.expanduser("~/coord"))
    a = ap.parse_args(argv)
    os.environ.setdefault("XDG_RUNTIME_DIR", "/run/user/%d" % os.getuid())
    coord = Path(a.coord)
    cfg = config(coord)
    if a.cmd == "tick" and (cfg["mode"] == "off" or (coord / "autopilot/physloop.stop").exists()):
        return 0
    rows = CS.rows_of((coord / "lanes/TYPE-STATUS.tsv").read_text())
    ledger = coord / "lanes/PHYSLOOP.tsv"
    if a.cmd == "plan":
        for row, apply in select(rows, ledger_read(ledger), coord, cfg):
            print("\t".join((row["die"], row["type"], row["cause_class"], "apply" if apply else "classify-only", row["host"])))
        return 0
    lock = open(coord / "lanes/.physloop.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    led = ledger_read(ledger)
    todo = select(rows, led, coord, cfg)
    for row, apply in todo[: cfg["max_per_tick"]]:
        unit, err = launch(row, apply, coord)
        led[(row["die"], row["type"])] = dict(die=row["die"], type=row["type"], host=row["host"], kit=row["kit_dir"], cause_class=row["cause_class"],
                                              apply="yes" if apply else "no", unit=unit, launched=time.strftime("%Y-%m-%d %H:%M"), note=err)
    ledger_write(ledger, led)
    print("%s physloop tick: %d waiting, %d launched, %d in ledger" % (time.strftime("%F %T"), len(todo), len(todo[: cfg["max_per_tick"]]), len(led)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

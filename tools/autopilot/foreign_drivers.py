#!/usr/bin/env python3
"""foreign_drivers (COORD-MOVE 12-06, OWNER: "move the coordination to localhost."): the coord hub moved while ~300 item drivers
(transient systemd --user units kw-*/kwp-*/ap-*/runitem-*) kept running on the OLD hub.  The wave judges "alive" with a LOCAL
`systemctl --user is-active`, so a tick on the new hub would read every one of them as ended and launch the row again.

This module is the one place that knows a unit can live on another machine:
  registry   ~/.local/state/ap-foreign/<host>.json  {"host", "t_list", "t_sync", "alive": {unit: [coord-relative paths]}}
             written ONLY by `foreign_drivers.py sync` on the new hub (the old hub cannot reach it).
  unit_host  the tick's question: -> host when the registry lists the unit as alive, None otherwise.  A configured host whose
             registry is missing or unreadable owns EVERY unit (fail closed: "cannot tell" is never "ended").
  refusal    the launch gate: an item with a row or PLACE service whose unit lives on a foreign host is never launched.
  sync       one pass per host: (1) list the transient active units there, with the coord paths their command lines name;
             (2) pull those paths (item dirs: unit.log, result.json, place logs) with rsync --update, no delete;
             (3) only when the pull succeeded, publish the new registry.  A unit therefore leaves "alive" only AFTER the files it
             wrote before it ended are on this machine: the tick never collects a row from a half-copied item dir.
Nothing here stops, starts or deletes anything.  Off unless AP_FOREIGN_DRIVER_HOSTS names a host (the old hub's units never set it).
usage: foreign_drivers.py sync [--coord DIR] [--host H ...] | status        Stdlib only."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SSH = ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "-o", "ControlPath=none"]
STALE_WARN_S = 900.0
ALIVE_STATES = "active,activating,reloading,deactivating"
# transient units only: a unit backed by a unit file (timers' services, holders) is the old hub's own service, not a driver
LIST_SH = (
    "set -u; systemctl --user list-unit-files --type=service,scope --no-legend --plain --no-pager | awk '$2 != \"transient\" {print \"F \" $1}'; "
    "echo \"#FD-FILES $?\"; "
    "u=$(systemctl --user list-units --type=service,scope --state=" + ALIVE_STATES + " --no-legend --plain --no-pager | awk '{print $1}'); "
    "echo \"#FD-UNITS $?\"; "
    "for x in $u; do echo \"U $x\"; done; "
    "[ -z \"$u\" ] || systemctl --user show --property=Id,ExecStart $u | sed 's/^/S /'; "
    "echo \"#FD-END $(date +%s)\"")
COORD_PATH = re.compile(r"(?:/home/[A-Za-z0-9._-]+/coord|/srv/opentallas-scratch[0-9]*/claude/hub-coord|~/coord|\$HOME/coord)"
                        r"/(autopilot/[A-Za-z0-9._+@=-]+/[A-Za-z0-9._+@=-]+)")
_CACHE = {}


def hosts():
    """the foreign driver hosts: $AP_FOREIGN_DRIVER_HOSTS when set (empty = off), else ~/.config/ap-foreign/hosts (new hub only), so
    every process on the new hub (tick, lane CLI, drivers) answers the same way without each unit carrying the variable"""
    v = os.environ.get("AP_FOREIGN_DRIVER_HOSTS")
    if v is None and "PYTEST_CURRENT_TEST" in os.environ:
        v = ""                              # a test run on the new hub never reads that machine's own driver hosts
    if v is None:
        try:
            v = " ".join(ln.split("#", 1)[0] for ln in Path(os.path.expanduser("~/.config/ap-foreign/hosts")).read_text().splitlines())
        except OSError:
            v = ""
    return [h for h in v.replace(",", " ").split() if h]


def self_name():
    """the name of the machine a driver unit is started on (row field drv_host)"""
    import socket
    return os.environ.get("OT_HUB_NAME") or socket.gethostname()


def reg_dir():
    return Path(os.environ.get("AP_FOREIGN_DRIVER_DIR") or os.path.expanduser("~/.local/state/ap-foreign"))


def base(unit):
    return re.sub(r"\.(service|scope)$", "", str(unit or "").strip())


def registry(host):
    """-> {"alive": {unit: [paths]}, "t_list": float, ...} or None when missing / unreadable / malformed (callers fail closed)"""
    p = reg_dir() / f"{host}.json"
    try:
        s = p.stat()
        sig = (s.st_mtime_ns, s.st_size)
        c = _CACHE.get(str(p))
        if c and c[0] == sig:
            return c[1]
        r = json.loads(p.read_text())
        if not isinstance(r.get("alive"), dict) or r.get("host") != host or not float(r.get("t_list") or 0):
            return None
        _CACHE[str(p)] = (sig, r)
        return r
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def unit_host(unit):
    """the foreign host this unit lives on, or None.  An unreadable registry owns every unit (fail closed)."""
    u = base(unit)
    if not u:
        return None
    for h in hosts():
        r = registry(h)
        if r is None or u in r["alive"]:
            return h
    return None


def alive_units():
    """every unit name the registries list (plain and with .service), for the tick's active-unit set"""
    out = set()
    for h in hosts():
        for u in ((registry(h) or {}).get("alive") or {}):
            out.add(u)
            out.add(u + ".service")
    return out


def stale():
    """[(host, age_s or None)] of registries that are missing or older than STALE_WARN_S: the tick logs them (alive stays alive)"""
    out = []
    for h in hosts():
        r = registry(h)
        age = None if r is None else time.time() - float(r["t_list"])
        if age is None or age > STALE_WARN_S:
            out.append((h, age))
    return out


def refusal(items, die, item):
    """launch gate -> reason ('' = may launch).  items = the wave state's {key: row}"""
    hs = hosts()
    if not hs:
        return ""
    for h in hs:
        if registry(h) is None:
            return f"FOREIGN-LIVE: the driver registry of {h} is missing or unreadable (foreign_drivers.py sync): nothing is launched until it can be read"
    for key, r in (items or {}).items():
        if not isinstance(r, dict) or r.get("die") != die or r.get("item") != item:
            continue
        units = [r.get("unit")]
        try:
            units.append(json.loads((Path(r.get("dir") or "/nonexistent") / "place_service.json").read_text()).get("unit"))
        except (OSError, ValueError, AttributeError):
            pass
        for u in units:
            h = unit_host(u)
            if h:
                return f"FOREIGN-LIVE: {base(u)} of row {key}@{r.get('attempt')} is still running on {h}: not launched again"
    return ""


# ---------------------------------------------------------------------------------------------------------------- sync (new hub only)
def parse_listing(text):
    """LIST_SH output -> ({unit: [coord-relative paths]}, t_remote) or None when any part is missing or failed"""
    if not re.search(r"(?m)^#FD-FILES 0$", text) or not re.search(r"(?m)^#FD-UNITS 0$", text):
        return None
    m = re.search(r"(?m)^#FD-END (\d+)$", text)
    if not m:
        return None
    files = {base(ln[2:].strip()) for ln in text.splitlines() if ln.startswith("F ")}
    units = [base(ln[2:].strip()) for ln in text.splitlines() if ln.startswith("U ")]
    paths, cur = {}, None
    for ln in text.splitlines():
        if ln.startswith("S Id="):
            cur = base(ln[5:].strip())
        elif ln.startswith("S ExecStart=") and cur:
            paths.setdefault(cur, set()).update(COORD_PATH.findall(ln))
    return {u: sorted(paths.get(u, ())) for u in units if u and u not in files}, int(m.group(1))


def state_dirs(coord, units):
    """{unit: [coord-relative item dir]} from the wave state on THIS machine (rows whose unit is in units)"""
    out = {}
    try:
        items = json.loads((Path(coord) / "autopilot/kit_wave_state.json").read_text()).get("items") or {}
    except (OSError, ValueError):
        return out
    root = str(Path(coord).resolve()) + "/"
    for r in items.values():
        u, d = base(r.get("unit")), str(r.get("dir") or "")
        if u in units and d:
            try:
                rd = str(Path(d).resolve())
            except OSError:
                continue
            for pre in (root, str(Path(coord)) + "/"):
                if rd.startswith(pre) or d.startswith(pre):
                    out.setdefault(u, []).append((rd if rd.startswith(pre) else d)[len(pre):].rstrip("/"))
                    break
    return out


def pull_ok(rc, err):
    """rsync result -> True when everything that exists on the source was copied (a listed path that is not there is fine)"""
    if rc in (0, 24):
        return True
    if rc != 23:
        return False
    bad = [ln for ln in (err or "").splitlines() if ln.strip() and "No such file or directory" not in ln
           and not ln.startswith("rsync error: some files/attrs were not transferred")]
    return not bad


def sync_host(host, coord, run=subprocess.run, now=None, log=print):
    """one pass for one host -> (ok, text).  Never lowers 'alive' unless the pull of the leaving units' paths succeeded."""
    now = time.time() if now is None else now
    try:
        r = run(SSH + [host, LIST_SH], capture_output=True, text=True, timeout=120)
    except (subprocess.TimeoutExpired, OSError) as e:
        return False, f"{host}: listing failed ({type(e).__name__}); registry unchanged"
    got = parse_listing(r.stdout or "") if r.returncode == 0 else None
    if got is None:
        return False, f"{host}: listing rc {r.returncode} incomplete; registry unchanged"
    live, t_remote = got
    prev = (registry(host) or {}).get("alive") or {}
    names = set(live) | set(prev)
    sd = state_dirs(coord, names)
    paths = {u: sorted(set(live.get(u, [])) | set(prev.get(u, [])) | set(sd.get(u, []))) for u in names}
    want = sorted({p for ps in paths.values() for p in ps if p and ".." not in p.split("/")})
    if want:
        with tempfile.NamedTemporaryFile("w", suffix=".lst", delete=False) as f:
            f.write("\n".join(want) + "\n")
        try:
            cmd = ["rsync", "-a", "-r", "--update", "--timeout=300", "--exclude=__pycache__/", "--exclude=*.lock", "-e", " ".join(SSH[:1] + SSH[2:]),
                   f"--files-from={f.name}", f"{host}:coord/", str(Path(coord)) + "/"]
            try:
                p = run(cmd, capture_output=True, text=True, timeout=1500)
                ok = pull_ok(p.returncode, p.stderr)
                why = f"rsync rc {p.returncode}"
            except (subprocess.TimeoutExpired, OSError) as e:
                ok, why = False, f"rsync {type(e).__name__}"
        finally:
            try:
                os.unlink(f.name)
            except OSError:
                pass
    else:
        ok, why = True, "nothing to pull"
    ended = sorted(set(prev) - set(live))
    alive = {u: paths[u] for u in (live if ok else names)}
    reg = {"host": host, "t_list": now, "t_remote": t_remote, "t_sync": time.time(), "pull": why, "alive": alive}
    d = reg_dir()
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / f".{host}.json.{os.getpid()}"
    tmp.write_text(json.dumps(reg, indent=0, sort_keys=True))
    os.replace(tmp, d / f"{host}.json")
    if ended and ok:
        with open(d / f"{host}.ended.log", "a") as f:
            for u in ended:
                f.write(f"{int(now)} {u} {' '.join(paths.get(u, []))}\n")
    return ok, (f"{host}: alive {len(alive)} (listed {len(live)}), ended {len(ended) if ok else 0}"
                + ("" if ok else f", {len(ended)} kept alive: pull failed ({why})") + f", pulled {len(want)} paths ({why})")


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sync")
    s.add_argument("--coord", default=os.path.expanduser("~/coord"))
    s.add_argument("--host", action="append")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    if a.cmd == "status":
        for h in hosts():
            r = registry(h)
            print(f"{h}: " + ("registry missing or unreadable (fail closed: every unit counts as alive)" if r is None else
                              f"alive {len(r['alive'])}, listed {int(time.time() - float(r['t_list']))} s ago, {r.get('pull')}"))
        return 0
    rc = 0
    for h in (a.host or hosts()):
        ok, text = sync_host(h, a.coord)
        print(time.strftime("%Y-%m-%d %H:%M:%S ") + text, flush=True)
        rc = rc or (0 if ok else 1)
    return rc


if __name__ == "__main__":
    sys.exit(main())

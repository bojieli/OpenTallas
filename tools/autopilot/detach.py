#!/usr/bin/env python3
"""Start a background job that outlives the service that starts it (S81-BIND 11-30).

autopilot.service and the other fleet timers are Type=oneshot with KillMode=control-group: when the tick ends systemd SIGTERMs
every process left in its cgroup, start_new_session=True or not.  Every auto die bind started by a tick was killed that way
(autopilot/auto_bind/*.log "interrupted (signal 15 ...)").  detach.Popen has the subprocess.Popen call form; inside a .service
cgroup it runs argv in its own transient user unit (systemd-run), elsewhere (shell, pytest) it is subprocess.Popen."""
import os
import re
import subprocess
import time

ENV_KEEP = ("PATH", "HOME", "USER", "LANG", "LC_ALL", "TZ")
ENV_PREFIX = ("OT_", "KW_", "AP_", "NOPROG_")
ENV_DROP = ("KW_LOCK_HELD", "OT_RUN_UNIT", "OT_RUN_STAGE", "KW_RUNITEM_UNIT")          # facts about the parent process only
ALIVE = ("active", "activating", "reloading", "deactivating", "refreshing", "maintenance")


def in_service(cgroup=None, env=None):
    """True when this process is in the cgroup of a service (not the user manager itself, not a login-session scope)"""
    env = os.environ if env is None else env
    if cgroup is None:
        if env.get("PYTEST_CURRENT_TEST"):
            return False
        try:
            with open("/proc/self/cgroup") as f:
                cgroup = f.read()
        except OSError:
            return False
    for line in cgroup.splitlines():
        parts = line.rsplit(":", 1)[-1].split("/")
        if any(p.endswith(".service") and not p.startswith("user@") for p in parts):
            return True
    return False


class Unit:
    def __init__(self, unit, pid):
        self.unit, self.pid = unit, pid


def unit_argv(argv, unit, env, log=None, cwd=None):
    cmd = ["systemd-run", "--user", "--quiet", "--collect", f"--unit={unit}", f"--working-directory={cwd or os.getcwd()}"]
    out = f"append:{log}" if log else "null"
    cmd += [f"--property=StandardOutput={out}", f"--property=StandardError={out}"]
    for k in sorted(env):
        if (k in ENV_KEEP or k.startswith(ENV_PREFIX)) and k not in ENV_DROP and "\n" not in env[k]:
            cmd.append(f"--setenv={k}={env[k]}")
    return cmd + ["--"] + [str(a).replace("$", "$$") for a in argv]                     # systemd expands $VAR in ExecStart


def main_pid(unit, run=subprocess.run):
    try:
        r = run(["systemctl", "--user", "show", unit, "-p", "MainPID", "--value"], capture_output=True, text=True, timeout=60)
        return int(r.stdout.strip() or 0)
    except (OSError, ValueError, subprocess.SubprocessError):
        return 0


def unit_alive(unit, run=subprocess.run):
    """is the transient unit still running?  An unanswered systemctl counts as alive (never start a duplicate on a bus error)"""
    try:
        r = run(["systemctl", "--user", "is-active", unit], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return True
    state = r.stdout.strip()
    return state in ALIVE or not state


def Popen(argv, unit=None, run=subprocess.run, service=None, **kw):
    """subprocess.Popen(argv, **kw); in a service -> Unit(unit, pid).  stdout: a named file (appended to) or discarded.
    OSError when systemd-run refuses (the job did not start)."""
    if not (in_service() if service is None else service):
        return subprocess.Popen(argv, **kw)
    if not unit:
        stem = "-".join(os.path.basename(str(a)) for a in list(argv)[:4] if str(a).endswith((".py", ".sh", "-bg")))
        stem = re.sub(r"[^A-Za-z0-9_.-]", "_", stem or os.path.basename(str(argv[0])))[:60]
        unit = f"ot-bg-{stem}-{os.getpid()}-{time.time_ns()}"
    out = kw.get("stdout")
    log = getattr(out, "name", None) if isinstance(getattr(out, "name", None), str) else None
    env = kw.get("env") or os.environ
    try:
        r = run(unit_argv(argv, unit, env, log=os.path.abspath(log) if log else None, cwd=kw.get("cwd")),
                capture_output=True, text=True, timeout=120)
    except subprocess.SubprocessError as e:
        raise OSError(f"systemd-run {unit}: {e}") from e
    if r.returncode:
        raise OSError(f"systemd-run {unit} rc {r.returncode}: {(r.stderr or '').strip()[-300:]}")
    return Unit(unit, main_pid(unit, run))

#!/usr/bin/env python3
"""autoloop.py (AUTOLOOP/CORE): driver of the automatic setup-closure loop (INTERFACE.md).  One command per type, runs on
the hub, resumable and NON-BLOCKING: every call advances as far as it can without waiting on a heavy job (those run as
detached user units that go through ot-run).

    autoloop.py run    --die D --type T --kit DIR [--host H] [--root STATE_ROOT] [--allowlist F] [--dry-run] [--sensor setup|physical]
    autoloop.py status [--die D] [--type T] [--root R] [--json] [--sensor setup|physical]

One entry point: --sensor setup (default, timing) or physical (congestion / DRC: tools/physloop/physloop.PhysLoop, a subclass
of Loop; its names Loop, World, held, runnable, rebuild_script, parse_rebuild, last_line, WAIT_REFUSALS, status_rows,
status_line, sha_of, Q and the exit codes stay stable).  Both take the same per die/type rebuild lock before a launch.

BUILD FIRST, EQUIVALENCE IN PARALLEL (STRATEGY DECISION-4, owner 12-03): exactness never blocks a rebuild.  After APPLY the
rebuild is launched at once; exact_check runs in its own unit and is collected by a later call.  Every build that changes
cycles or constraints carries EQUIVALENCE_PENDING.json (record dir and kit dir; equivalence.py).  equivalence = PENDING
until the check finishes, PASS only when it passed, DEFECT only for a real failure (ledger note + one hub post); the
timing verdict and the exit codes are unchanged.  An external inserter plugs in as --apply-cmd (NETPIPE-HOOK.md).

Steps: measure (classify.py on the kit host: the kit's own reports -> cut_request.json) -> apply (family adapter of
families.json or --apply-cmd, in a driver-owned tree) -> rebuild at once (the adapter's rebuild command through the
normal flow), exact_check.py in parallel -> measure the new kit -> ...

Exit codes of `run`:
   0  PASS           0 endpoints < -42 ps on a routed kit: hand to the normal sign-off chain
  10  IN PROGRESS    call again later
  20  STUCK          per-bundle reason in the state file (a report, not a gate); also verdict REBUILD-FAILED
  30  HELD-REDESIGN  S81 col/leaf/svc/dsdv/serdes and all KV (owner 12-03): measured, classified, applied and checked, NOT
                     rebuilt; final until the allowlist or the kit changes
   1  tool error     (the same step is retried by the next call; after 3 in a row it becomes STUCK)
State: <root>/<die>/<type>/autoloop_state.json (default root ~/coord/lanes/handoff/AUTOLOOP/state), copied next to the kit
item.  Every attempt keeps its own directory it<N>/<step><k>/; nothing is overwritten.

Allowlist: ~/coord/autopilot/autoloop.json key "representatives" (any nesting; entries "<type>" or {"type","host","kit"}).
A representative's rebuild is its owner lane's kit: the driver adopts the kit named in the entry, it never launches one.

Rebuild contract (non-held types): cut_response rebuild.spec is ONE shell command line, run on the hub from the root of
the driver tree (env AUTOLOOP_DIE/TYPE/ITER/KIT/HOST/APPLY/OUT for information).  Idempotent and non-blocking (its heavy
steps go through ot-run / the kit launcher); exit 0 once the kit is launched or already exists, printing exactly one line
`AUTOLOOP_KIT <host> <kit dir>` (optionally `AUTOLOOP_UNIT <unit>`).  Nonzero exit: its last line is the reason.  A
refusal starting LIVE-JOB / HOLD / NO-HOST is waiting (exit 10, run again by a later call); TOOL-ERROR is a tool error;
anything else is verdict REBUILD-FAILED (exit 20), run again only when the response changes.  A spec that is not a
runnable command: STUCK REBUILD-NOT-EXECUTABLE.
After a launch the kit may not exist, or have no report, for hours: exit 10.  While its unit is active, a flow container
runs, or no report with a propagated number exists, nothing is measured (and the old kit is never measured again).  A
failed unit, a failing re-run of the (idempotent) spec, or a kit that ended without any such report: REBUILD-FAILED.
"""
import argparse
import fcntl
import hashlib
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))
import cutreq as C  # noqa: E402
import equivalence as E  # noqa: E402
import ledger as LG  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot"))
import ot_hub as HUBID  # noqa: E402   COORD-MOVE 12-06: hub identity from one place (intel2 is a remote build host when the hub is elsewhere)
import foreign_drivers as FD  # noqa: E402   COORD-MOVE 12-06: units that still run on the old hub count as alive

PASS, WAIT, STUCK, HELD, ERROR = 0, 10, 20, 30, 1
STATE_SCHEMA = "autoloop.state.v1"
HOME = Path(os.path.expanduser("~"))
DEF_ROOT = HOME / "coord/lanes/handoff/AUTOLOOP/state"
DEF_ALLOW = HOME / "coord/autopilot/autoloop.json"
DRIVER = Path(os.environ.get("AUTOLOOP_DRIVER", "/srv/opentallas-scratch2/claude/AUTOLOOP/driver"))
HUB = HUBID.name()
HUB_BUILD = HUB if HUBID.is_build_host() else os.environ.get("OT_RUN_HUB_ALIAS", "intel2")   # COORD-MOVE 12-06: the build host a "localhost" job dir lives on
HELD_TYPES = {"KV": re.compile(r".*"), "S81": re.compile(r"(col_|ot_s81sl_|svc_|dsdv_|serdes).*")}
MAX_TOOL_ERRORS = 3
NOT_RUN = re.compile(r"NOT[- ]RUN")          # ot-run could not admit the job (memory / disk floor): wait, not a tool error
# sparse cone of the driver tree (adapters and exact_check read their generator / bench inputs from it; a missing input is a
# tool error).  Added to an existing tree at every apply.
CONE = os.environ.get("AUTOLOOP_CONE", ",".join((
    "tools", "rtl", "physical/die_plan", "physical/common_flow", "physical/asap7_memory_macros_v2", "physical/hbm_norm_split_20261008",
    "results/arch/s81_slice4_pincycles_1111", "results/arch/s81_dv_1016", "results/arch/s81_station_stage_1203",
    "results/rtl/dsrom_qelem_pq_20261006")))
REPORTS = ("signoff/tt/ep_tt.tsv", "postcts_paths_TT.tsv", "tt_paths_cts.tsv", "place_setup_stop.json", "postplace_paths_TT.tsv")
WAIT_REFUSALS = ("LIVE-JOB", "HOLD", "NO-HOST")
CLASSIFY_MEM = int(os.environ.get("AUTOLOOP_CLASSIFY_MEM", "48"))
Q = shlex.quote


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S %Z")


def sha_of(p):
    try:
        return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]
    except OSError:
        return ""


def representatives(path):
    """-> {type id: {"host", "kit"}} from the "representatives" key, any nesting"""
    try:
        cfg = json.loads(Path(path).read_text()).get("representatives", {})
    except (OSError, ValueError, AttributeError):
        return {}
    out = {}

    def walk(v):
        if isinstance(v, str):
            out.setdefault(v, {})
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            if isinstance(v.get("type"), str):
                out[v["type"]] = {k: v[k] for k in ("host", "kit") if v.get(k)}
            else:
                for x in v.values():
                    walk(x)
    walk(cfg)
    return out


def held(die, type_id):
    r = HELD_TYPES.get(die)
    return bool(r and r.fullmatch(type_id))


def kit_state_script(kit):
    """prints up to three counts: containers that mount the kit READ-WRITE (its own flow stages: run_kit mounts it as /work;
    a census or review mounts read-only and is not the kit running), run_kit processes of the kit, verdict records.  An eco
    copy counts as its parent kit.  Names repeat across kits, so the directory is what identifies the run."""
    k = re.sub(r"/eco[^/]*/x[0-9]+/?$", "", kit.rstrip("/"))
    esc = re.escape(k).replace("\\/", "/")
    mounts = "(^| )%s(/| |$)" % esc
    run = "run_kit[A-Za-z0-9_]*\\.sh +%s(/| |$)" % esc
    return ("docker ps -q | xargs -r docker inspect -f '{{range .Mounts}}{{if .RW}}{{.Source}} {{end}}{{end}}' 2>/dev/null | grep -c -E -- %s; "
            "ps -eo args | grep -c -E -- %s; test -d %s && ls %s %s/signoff 2>/dev/null | grep -c -E '^(signoff.json|FAIL_|PROBE|DONE)'"
            % (Q(mounts), Q(run), Q(kit), Q(kit), Q(kit)))


# ------------------------------------------------------------ the outside world (replaced in tests)
class World:
    """detached jobs and kit-host queries"""

    def submit(self, jobdir, unit):
        env = dict(os.environ)
        env.setdefault("XDG_RUNTIME_DIR", "/run/user/%d" % os.getuid())
        # a user unit starts without the login PATH: ot-run lives in ~/.local/bin
        sh = "export HOME=%s PATH=%s; bash %s > %s 2>&1; echo $? > %s" % (
            Q(str(HOME)), Q("%s/.local/bin:/usr/local/bin:/usr/bin:/bin" % HOME), Q(str(jobdir / "cmd.sh")), Q(str(jobdir / "log")), Q(str(jobdir / "rc")))
        r = subprocess.run(["systemd-run", "--user", "--collect", "--quiet", "--unit", unit, "bash", "-c", sh], env=env, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError("systemd-run failed: %s" % r.stderr.strip())

    def poll(self, jobdir, unit):
        """None = still running; else the exit status (-1 = the unit vanished without one)"""
        env = dict(os.environ)
        env.setdefault("XDG_RUNTIME_DIR", "/run/user/%d" % os.getuid())
        rc = jobdir / "rc"
        if rc.is_file() and rc.read_text().strip():
            return int(rc.read_text().split()[0])
        if FD.unit_host(unit):               # COORD-MOVE 12-06: still running on the old hub
            return None
        r = subprocess.run(["systemctl", "--user", "is-active", unit], env=env, capture_output=True, text=True)
        if r.stdout.strip() in ("active", "activating", "deactivating"):
            return None
        if rc.is_file() and rc.read_text().strip():
            return int(rc.read_text().split()[0])
        return -1

    def kit_state(self, host, kit):
        """'running' (the kit's own run is live) | 'done' (a verdict / sign-off record, nothing live) | 'idle'"""
        r = subprocess.run(["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", host, kit_state_script(kit)], capture_output=True,
                           text=True, timeout=90)
        n = r.stdout.split()
        if r.returncode == 255 or len(n) < 2:
            raise RuntimeError("cannot query kit on %s: %s" % (host, r.stderr.strip()[:200]))
        if int(n[0]) > 0 or int(n[1]) > 0:
            return "running"
        return "done" if len(n) > 2 and int(n[2]) > 0 else "idle"

    def unit_state(self, unit):
        """'active' | 'failed' | 'inactive' (ended or collected)"""
        env = dict(os.environ)
        env.setdefault("XDG_RUNTIME_DIR", "/run/user/%d" % os.getuid())
        if FD.unit_host(unit):               # COORD-MOVE 12-06
            return "active"
        r = subprocess.run(["systemctl", "--user", "is-active", unit], env=env, capture_output=True, text=True).stdout.strip()
        return "active" if r in ("active", "activating", "deactivating", "reloading") else "failed" if r == "failed" else "inactive"

    def kit_reports(self, host, kit):
        """does the kit hold a report with a propagated number (measure.py's sources)?"""
        names = " ".join(Q(kit.rstrip("/") + "/" + n) for n in REPORTS)
        r = subprocess.run(["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", host, "ls -d %s 2>/dev/null | head -1" % names],
                           capture_output=True, text=True, timeout=90)
        if r.returncode == 255:
            raise RuntimeError("cannot query kit on %s: %s" % (host, r.stderr.strip()[:200]))
        return bool(r.stdout.strip())

    def run_spec(self, tree, spec):
        """the rebuild command is idempotent and non-blocking: asking again is how its chain state is read"""
        r = subprocess.run(["bash", "-c", spec], cwd=str(tree), capture_output=True, text=True, timeout=600)
        return r.returncode, r.stdout + "\n" + r.stderr

    def pick_host(self):
        r = subprocess.run(["ot-run", "--pick", "--mem", "16", "--disk", "10", "--threads", "4", "--dir", "/srv/opentallas-scratch2/claude"],
                           capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300)
        lines = r.stdout.strip().splitlines()
        if r.returncode or not lines or len(lines[-1].split()) != 1:
            raise RuntimeError("ot-run --pick found no live host with room: NOT RUN")
        return lines[-1].strip()

    def put_marker(self, host, kit, name, text):
        """write the marker into the kit dir (and its signoff dir) once the kit exists -> True when written"""
        k = kit.rstrip("/")
        sh = "test -d %s || exit 3; cat > %s && { test ! -d %s || cp %s %s; }" % (Q(k), Q(k + "/" + name), Q(k + "/signoff"), Q(k + "/" + name), Q(k + "/signoff/"))
        try:
            r = subprocess.run(["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=8", host, sh], input=text, text=True, capture_output=True, timeout=40)
        except (OSError, subprocess.SubprocessError):
            return False
        return r.returncode == 0

    def mirror(self, host, kit, text):
        try:
            subprocess.run(["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=5", host, "cat > %s" % Q(kit.rstrip("/") + "/autoloop_state.json")],
                           input=text, text=True, capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            pass


# ------------------------------------------------------------ job scripts
def measure_script(st, jobdir, tool=HERE):
    die, t, k = st["die"], st["type"], st["kit"]
    # Different batch stamps can measure the same type in a directory named measure1.
    attempt = hashlib.sha256(str(jobdir.resolve()).encode()).hexdigest()[:12]
    r = str(DRIVER / die / t / (jobdir.name + "-" + attempt))
    ssh = "ssh -o ControlPath=none %s" % Q(k["host"])
    stage = " ".join("--stage %s" % Q(x) for x in (r, k["dir"]))
    return "\n".join([
        "set -uo pipefail",
        "%s %s || exit 90" % (ssh, Q("mkdir -p %s/tool %s/die_plan %s/out" % (r, r, r))),
        # Immutable RT archives record the source directory mode on ".".
        "tar -C %s --exclude=__pycache__ -cf - . | %s %s || exit 90"
        % (Q(str(tool)), ssh, Q("tar --no-overwrite-dir -C %s/tool -xf -" % r)),
        # The classifier also looks beside its tool directory for the post-place Tcl.
        "tar -C %s -cf - tt_setup_repair.tcl tt_path_dump.tcl loop_strip.tcl | %s %s || exit 90"
        % (Q(str(Path(tool).parent / "die_plan")), ssh, Q("tar -C %s/die_plan -xf -" % r)),
        # --disk: the job writes reports and one netlist-fact file (< 1 GB); the default 20 GB holds it on a filling disk
        "ot-run --mem %d --threads 2 --disk 3 --hosts %s --dir %s %s -- python3 -B %s/tool/classify.py run --die %s --type %s --kit %s --host %s --iter %d --out %s/out"
        % (CLASSIFY_MEM, Q(k["host"]), Q(r), stage, r, die, Q(t), Q(k["dir"]), Q(k["host"]), st["iter"], r),
        "rc=$?",
        "%s %s | tar -C %s -xf - 2>/dev/null" % (ssh, Q("cd %s/out && tar --exclude=postplace_paths_TT.tsv --exclude=graph.json -cf - ." % r), Q(str(jobdir))),
        "exit $rc", ""])


def otrun_argv(tree, mem, threads, stages=(), host=None):
    """ot-run's isolation rule: every absolute host path named by the command words (or by a .sh it runs) lies under --dir
    or a --stage path.  Every job of the driver tree names only tree paths, plus the declared `stages`."""
    argv = ["ot-run", "--mem", str(mem), "--threads", str(threads), "--disk", "8", "--hosts", host if host and host != "localhost" else HUB_BUILD, "--dir", str(tree), "--stage", str(tree)]
    for p in stages:
        argv += ["--stage", str(p)]
    return argv + ["--"]


def remote(host):
    return bool(host) and host not in (HUB, "localhost")


SSH = "ssh -n -o ControlPath=none -o ConnectTimeout=15"


def apply_script(tree, adapter, request, out_rel, jobdir, host=None):
    """the request is copied into the tree's out dir: the adapter never sees a path outside the tree.  host = another live
    host (the hub's disk is below its floor): the tree lives there, ot-run runs the adapter there, outputs are copied back."""
    clone = "%s/ot-lane-clone" % (REPO / "tools/fleet")
    argv = [adapter[0]] + [str(tree / a) if a.endswith(".py") else a for a in adapter[1:]]
    out = tree / out_rel
    mem = os.environ.get("AUTOLOOP_APPLY_MEM", "16")
    run = " ".join(Q(a) for a in otrun_argv(tree, mem, 4, host=host) + argv + ["apply", "--request", str(out / "cut_request.json"), "--out", str(out)])
    clone_at = str(tree.parent / "ot-lane-clone") if remote(host) else clone
    prep = [
        "set -u",
        "[ -d %s ] || python3 -I %s --cone %s %s || exit 90" % (Q(str(tree)), Q(clone_at), Q(CONE), Q(str(tree))),
        "cd %s || exit 90" % Q(str(tree))]
    if not remote(host):
        # a launched rebuild chain runs from this tree for hours: never move it under that unit
        prep.append("if systemctl --user list-units 'autoloop-rebuild-*' --state=active,activating --no-legend --full 2>/dev/null | grep -qF %s; "
                    "then echo TREE-IN-USE by a rebuild unit; exit 75; fi" % Q(str(tree) + "/"))
    prep += [
        # the refspec is explicit: a warm mirror has no remote HEAD to fetch
        "git fetch -q origin +refs/heads/main:refs/remotes/origin/main && git checkout -q -f --detach origin/main || exit 90",
        "git sparse-checkout add %s || exit 90" % " ".join(Q(c) for c in CONE.split(",")),
        # a lag table left by an earlier type's apply is not this one's input (nothing here is ever pushed from this tree)
        "git clean -q -f -- 'physical/die_plan/*/autoloop_lag.json' 'physical/die_plan/*/die_lock.json'",
        "rm -rf %s; mkdir -p %s" % (Q(str(out)), Q(str(out)))]
    tables = "for f in physical/die_plan/*/autoloop_lag.json physical/die_plan/*/die_lock.json; do [ -f $f ] && cp $f %s/; done" % Q(str(out))
    lock = "mkdir -p %s\nflock %s.lock bash %s\n" % (Q(str(tree.parent)), Q(str(tree)), Q(str(jobdir / "apply.sh")))
    if not remote(host):
        inner = prep + ["cp %s %s || exit 90" % (Q(str(request)), Q(str(out / "cut_request.json"))), run, "rc=$?", tables,
                        "cp -a %s/. %s/" % (Q(str(out)), Q(str(jobdir))), "exit $rc", ""]
        (jobdir / "apply.sh").write_text("\n".join(inner))
        return lock
    (jobdir / "prep.sh").write_text("\n".join(prep + [""]))
    at = "%s %s" % (SSH, Q(host))
    pipe = "ssh -o ControlPath=none -o ConnectTimeout=15 %s" % Q(host)
    inner = [
        "set -u",
        "%s %s || exit 90" % (at, Q("mkdir -p %s" % Q(str(tree.parent)))),
        "%s %s < %s || exit 90" % (pipe, Q("cat > %s" % Q(clone_at)), Q(str(clone))),
        "%s 'bash -s' < %s || exit 90" % (pipe, Q(str(jobdir / "prep.sh"))),
        "%s %s < %s || exit 90" % (pipe, Q("cat > %s" % Q(str(out / "cut_request.json"))), Q(str(request))),
        run, "rc=$?",
        "%s %s" % (at, Q("cd %s && %s" % (Q(str(tree)), tables))),
        "%s %s | tar -C %s -xf -" % (at, Q("tar -C %s -cf - ." % Q(str(out))), Q(str(jobdir))),
        "exit $rc", ""]
    (jobdir / "apply.sh").write_text("\n".join(inner))
    return lock


def exact_script(tree, apply_out, resp, jobdir, adopt=None, host=None):
    """exact_check on the response in the tree's apply dir, output next to it (both inside the tree), as ONE ot-run job.
    adopt = {"source", "their_root", "their_out", "their_twin", "their_logs"}: the finished benches of another lane are
    adopted (column family, exact_s81col.py assembles the evidence): no bench runs; those four paths are declared (they are
    on the hub, so adoption always runs there).  host as in apply_script."""
    rel = os.path.relpath(str(apply_out), str(tree))
    ex = Path(str(apply_out) + "_exact_" + jobdir.name)
    response = Path(apply_out) / "cut_response.json"
    check = ["python3", "-B", str(tree / "tools/autoloop/exact_check.py"), "--response", str(response), "--out", str(ex), "--root", str(tree)]
    far = remote(host)
    if far or (Path(apply_out) / "autoloop_lag.json").is_file():
        check += ["--lag-table", str(Path(apply_out) / "autoloop_lag.json")]
    lines, stages = ["set -u", "cd %s || exit 90" % Q(str(tree))], []
    if adopt:
        if far:
            raise RuntimeError("adopted evidence lives on the hub: no remote exact run with --adopt-evidence")
        ev = ex / "evidence.json"
        lines.append(" ".join(Q(str(a)) for a in [
            "python3", "-B", str(tree / "tools/autoloop/exact_s81col.py"), "--response", str(response), "--their-root", adopt["their_root"],
            "--their-out", adopt["their_out"], "--their-twin", adopt["their_twin"], "--their-logs", adopt["their_logs"],
            "--bench-out", rel + "/bench_out", "--twin", rel + "/bench", "--out", str(ev), "--source", adopt["source"]]) + " || exit 2")
        check += ["--evidence", str(ev)]
        stages = [adopt["their_root"], adopt["their_out"], adopt["their_logs"]]
        mem, threads = 16, 4
    else:
        x = (resp.get("exact") or {}).get("x_run") or {}
        mem, threads = max(24, 2 * int(x.get("mem", 8)) + 8), max(8, 2 * int(x.get("threads", 4)))
        check += ["--runner", "local", "--jobs", "2"]
    lines += [" ".join(Q(str(a)) for a in check), ""]
    (jobdir / "exact.sh").write_text("\n".join(lines))
    run = " ".join(Q(a) for a in otrun_argv(tree, mem, threads, stages, host=host) + ["bash", str(ex / "exact.sh")])
    if not far:
        return "\n".join([
            "mkdir -p %s && cp %s %s || exit 90" % (Q(str(ex)), Q(str(jobdir / "exact.sh")), Q(str(ex / "exact.sh"))),
            "flock -s %s.lock %s" % (Q(str(tree)), run), "rc=$?",
            "cp -a %s/*.json %s/*.log %s/ 2>/dev/null" % (Q(str(ex)), Q(str(ex)), Q(str(jobdir))),
            "exit $rc", ""])
    pipe = "ssh -o ControlPath=none -o ConnectTimeout=15 %s" % Q(host)
    back = "cd %s && tar -cf - $(ls | grep -E '\\.(json|log)$')" % Q(str(ex))
    return "\n".join([
        "%s %s < %s || exit 90" % (pipe, Q("mkdir -p %s && cat > %s" % (Q(str(ex)), Q(str(ex / "exact.sh")))), Q(str(jobdir / "exact.sh"))),
        "mkdir -p %s" % Q(str(tree.parent)),
        "flock -s %s.lock %s" % (Q(str(tree)), run), "rc=$?",
        "%s %s %s | tar -C %s -xf - 2>/dev/null" % (SSH, Q(host), Q(back), Q(str(jobdir))),
        "exit $rc", ""])


def hub_spec(spec, apply_out, tree, hub_dir):
    """rebuild.spec of an apply run on another host: its apply dir (absolute or relative to the tree) -> the hub copy"""
    out = spec.replace(str(apply_out), str(hub_dir))
    return out.replace(os.path.relpath(str(apply_out), str(tree)), str(hub_dir))


def route(die, type_id, construct, families=C.FAMILIES_JSON):
    """who applies a handed-over cut_request of this construct: a re-seat -> the die's re-seat adapter (families "reseat"),
    a register stage -> the netlist inserter (families "fallback"); None = NO-TOOL.  Never a held family."""
    if held(die, type_id):
        return None
    entry = C.lookup_family(die, type_id, families) or {}
    key = {"reseat": "reseat", "stage": "fallback"}.get(construct)
    return entry.get(key) if key else None


def runnable(spec, tree):
    """is rebuild.spec a command line (and not a description)?  Its first word after VAR=value must name a program."""
    if not spec or "\n" in spec.strip():
        return False
    try:
        words = shlex.split(spec)
    except ValueError:
        return False
    while words and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", words[0]):
        words = words[1:]
    if not words:
        return False
    w = words[0]
    if "/" in w:
        return (Path(w) if os.path.isabs(w) else Path(tree) / w).is_file()
    return w in ("bash", "sh", "env", "python3", "timeout", "flock", "cd") or shutil.which(w) is not None and len(words) > 1 and (
        words[1].startswith("-") or "/" in words[1])


def last_line(text):
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    return lines[-1][:400] if lines else "no output"


def response_sha(resp):
    """what a rebuild depends on: the response without its attempt-specific directory names and counters"""
    text = C.canonical({k: v for k, v in resp.items() if k not in ("iter", "request_sha")})
    return hashlib.sha256(re.sub(r"it\d+[_/]apply\d+", "it_apply", text).encode()).hexdigest()


def rebuild_script(tree, spec, st, apply_dir, jobdir):
    env = dict(AUTOLOOP_DIE=st["die"], AUTOLOOP_TYPE=st["type"], AUTOLOOP_ITER=str(st["iter"]), AUTOLOOP_KIT=st["kit"]["dir"],
               AUTOLOOP_HOST=st["kit"]["host"], AUTOLOOP_APPLY=str(apply_dir), AUTOLOOP_OUT=str(jobdir))
    return "cd %s || exit 90\nflock -s %s.lock env %s bash -c %s > %s 2> %s\nrc=$?\ncat %s %s\nexit $rc\n" % (
        Q(str(tree)), Q(str(tree)), " ".join("%s=%s" % (k, Q(v)) for k, v in env.items()), Q(spec),
        Q(str(jobdir / "rebuild.out")), Q(str(jobdir / "rebuild.err")), Q(str(jobdir / "rebuild.out")), Q(str(jobdir / "rebuild.err")))


def parse_rebuild(text):
    """-> (kit dict, unit or "") from the command's stdout; ValueError unless exactly one AUTOLOOP_KIT line"""
    kits = re.findall(r"^AUTOLOOP_KIT[ \t]+(\S+)[ \t]+(\S.*?)[ \t]*$", text, re.M)
    if len(kits) != 1:
        raise ValueError("%d AUTOLOOP_KIT lines (exactly one expected)" % len(kits))
    units = re.findall(r"^AUTOLOOP_UNIT[ \t]+(\S+)", text, re.M)
    return {"host": kits[0][0], "dir": kits[0][1].rstrip("/")}, units[-1] if units else ""


# ------------------------------------------------------------ driver
class Loop:
    def __init__(self, die, type_id, kit, host, root=DEF_ROOT, allowlist=DEF_ALLOW, families=C.FAMILIES_JSON, world=None, tree=None, dry=False,
                 coord=None):
        self.die, self.type, self.allowlist, self.families, self.dry = die, type_id, Path(allowlist), families, dry
        self.coord = Path(coord or LG.default_coord())
        self.dir = Path(root) / die / type_id
        self.world = world or World()
        self.tree = Path(tree or DRIVER / "tree")
        self.state_path = self.dir / "autoloop_state.json"
        given = {"host": host, "dir": kit.rstrip("/")}
        if self.state_path.is_file():
            self.st = json.loads(self.state_path.read_text())
            self.reopen(given)
        else:
            self.st = {"schema": STATE_SCHEMA, "die": die, "type": type_id, "kit0": given, "kit": dict(given), "iter": 0, "step": "measure",
                       "verdict": "RUNNING", "job": None, "attempt": {}, "errors": 0, "history": [], "refused": {}, "stuck": {}, "log": [],
                       "wns_ps": None, "n_endpoints": None, "by_family": {}, "equiv": {}, "inputs": self.inputs()}

    def inputs(self):
        h = hashlib.sha256()
        for p in sorted((HERE / "adapters").glob("*")):
            if p.is_file():
                h.update(p.name.encode() + p.read_bytes())
        return {"families": sha_of(self.families), "allowlist": sha_of(self.allowlist), "adapters": h.hexdigest()[:12]}

    def reopen(self, given):
        """a final verdict is re-opened only when what it depended on changed"""
        s = self.st
        new_kit = given != s["kit0"] and given != s["kit"]
        changed = s.get("inputs") != self.inputs()
        # a launch failure is also judged against the adapters / launcher that LAUNCHED it (a later call records it)
        if s["verdict"] == "REBUILD-FAILED" and (s.get("rebuild_failed") or {}).get("adapters") != self.inputs()["adapters"]:
            self.note("the adapters / launcher changed since the failed launch: retry")
            s.update(step="measure", verdict="RUNNING", job=None, errors=0, stuck={}, refused={})
            s.pop("rebuild_failed", None)
        if new_kit:
            self.note("new kit given %s:%s" % (given["host"], given["dir"]))
            s.update(kit0=given, kit=dict(given), step="measure", verdict="RUNNING", job=None, errors=0, stuck={}, refused={}, iter=s["iter"] + 1)
        elif changed and s["verdict"] in ("STUCK", "REBUILD-FAILED"):
            self.note("families.json / allowlist / adapters changed: retry")
            s.update(step="measure", verdict="RUNNING", job=None, errors=0, stuck={}, refused={})
            if (s.get("inputs") or {}).get("adapters") != self.inputs()["adapters"]:
                s.pop("rebuild_failed", None)   # the failure may have been the launcher's (an adapters/ file): launch again
        elif changed and s["verdict"] == "HELD-REDESIGN":
            self.note("families.json / allowlist changed: re-evaluate the hold")
            s.update(step="rebuild", verdict="RUNNING", job=None, errors=0)
        if s["verdict"] == "CHECK-BLIND":                     # an older state: exactness no longer stops the loop
            s.update(verdict="RUNNING", step="measure", job=None)
            s.pop("reason", None)
        s.setdefault("equiv", {})
        s["inputs"] = self.inputs()

    def note(self, text):
        self.st["log"] = (self.st["log"] + ["%s it%d %s %s" % (now(), self.st["iter"], self.st["step"], text)])[-200:]

    def save(self, mirror=True):
        self.dir.mkdir(parents=True, exist_ok=True)
        self.st["updated"] = now()
        C.write_json(self.st, str(self.state_path))
        if mirror and not self.dry:
            self.world.mirror(self.st["kit"]["host"], self.st["kit"]["dir"], self.state_path.read_text())

    def stuck(self, reason, per_bundle=None):
        self.st["verdict"] = "STUCK"
        self.st["reason"] = reason
        if per_bundle:
            self.st["stuck"].update(per_bundle)
        self.note("STUCK " + reason)
        return STUCK

    def stepdir(self, step, new=False):
        key = "it%d/%s" % (self.st["iter"], step)
        n = self.st["attempt"].get(key, 0) + (1 if new else 0)
        self.st["attempt"][key] = n
        return self.dir / ("it%d" % self.st["iter"]) / ("%s%d" % (step, n))

    def job(self, step, script):
        """submit once, then poll.  -> (None, None) while running, else (rc, jobdir)"""
        j = self.st.get("job")
        if not j or j["step"] != step:
            d = self.stepdir(step, new=True)
            d.mkdir(parents=True, exist_ok=False)
            (d / "cmd.sh").write_text(script(d))
            unit = "al-%s-%s-%d-%s%d-%d" % (self.die, re.sub(r"[^A-Za-z0-9_]", "_", self.type)[:60], self.st["iter"], step,
                                           self.st["attempt"]["it%d/%s" % (self.st["iter"], step)], int(time.time()))
            if self.dry:
                print("DRY-RUN would submit %s:\n%s" % (unit, (d / "cmd.sh").read_text()))
                return None, None
            self.world.submit(d, unit)
            j = self.st["job"] = {"step": step, "dir": str(d), "unit": unit, "started": now()}
            self.note("submitted %s %s" % (unit, d))
        rc = self.world.poll(Path(j["dir"]), j["unit"])
        if rc is None:
            return None, None
        self.st["job"] = None
        self.note("job %s ended rc %s" % (j["unit"], rc))
        return rc, Path(j["dir"])

    def tool_error(self, what):
        self.st["errors"] += 1
        self.note("tool error: " + what)
        if self.st["errors"] >= MAX_TOOL_ERRORS:
            return self.stuck("TOOL-ERROR %d times in step %s: %s" % (self.st["errors"], self.st["step"], what))
        return ERROR

    # -------------------------------------------------------- steps; each returns an exit code or None (= go on)
    def new_kit_wait(self):
        """None = the kit the loop launched / adopted has finished and has a report; else the exit code of this call"""
        s = self.st
        host, kit, unit = s["kit"]["host"], s["kit"]["dir"], s.get("kit_unit", "")
        us = self.world.unit_state(unit) if unit else ""
        state = self.world.kit_state(host, kit)
        if state == "running" or us == "active":
            self.note("new kit running (%s %s)" % (state, us))
            return WAIT
        if us == "failed":
            return self.launch_failed("unit %s failed" % unit)
        if s.get("rebuild_spec"):
            rc, out = self.world.run_spec(s.get("rebuild_root") or self.tree, s["rebuild_spec"])
            if rc != 0:
                reason = last_line(out)
                if reason.startswith(WAIT_REFUSALS) or reason.startswith("TOOL-ERROR"):
                    self.note("waiting: " + reason)
                    return WAIT
                return self.launch_failed("rc %s: %s" % (rc, reason))
        if not self.world.kit_reports(host, kit):
            if state == "done":
                return self.launch_failed("the new kit ended without any report with a propagated number")
            self.note("new kit has no report yet")
            return WAIT
        if state != "done" and not unit:
            self.note("new kit not finished")
            return WAIT
        return None

    def launch_failed(self, reason):
        s = self.st
        back = s.pop("before_rebuild", None)
        if back:
            s.update(kit=back["kit"], iter=back["iter"])
        s.update(new_kit=False, kit_unit="", rebuild_spec="")
        return self.rebuild_failed(s.get("rebuild_sha", ""), reason)

    def step_measure(self):
        s = self.st
        if not s.get("job"):
            # a kit the loop launched or adopted is measured once it has finished; a kit it was given, unless it is running
            if s.get("new_kit"):
                rc = self.new_kit_wait()
                if rc is not None:
                    return rc
            elif self.world.kit_state(s["kit"]["host"], s["kit"]["dir"]) == "running":
                self.note("kit still running")
                return WAIT
        rc, d = self.job("measure", lambda d: measure_script(s, d))
        if rc is None:
            return WAIT
        if rc != 0 or not (d / "cut_request.json").is_file():
            if self.not_run(d):
                return WAIT
            return self.tool_error("classify rc %s (%s/log)" % (rc, d))
        req = C.load_request(str(d / "cut_request.json"))
        s["request"] = str(d / "cut_request.json")
        s["errors"] = 0
        s.update(new_kit=False, kit_unit="", rebuild_spec="")
        s.pop("before_rebuild", None)
        sm = req["summary"]
        bundles = sorted("%s:%s" % (q["family"], q["bundle"]["name"]) for q in req["requests"])
        s.update(wns_ps=sm["wns_ps"], n_endpoints=sm["n_endpoints"], by_family={k: v for k, v in sm["by_family"].items() if v}, stage=req["kit"]["stage"])
        prev = s["history"][-1] if s["history"] else None
        if req.get("x_stale_paths"):
            return self.stuck("STALE-PATHS: " + req["x_stale_paths"].get("why", "path dump of a rejected database"))
        if sm["n_endpoints"] == 0:
            if req["kit"]["stage"] == "route":
                s["verdict"] = "PASS"
                self.note("PASS: 0 endpoints < -42 on the routed kit")
                return PASS
            if self.world.kit_state(s["kit"]["host"], s["kit"]["dir"]) != "done":
                self.note("no setup failure at %s; the kit is not finished" % req["kit"]["stage"])
                return WAIT
            return self.stuck("NO-SETUP-FAILURE-AT-%s but the kit ended without a route: another cause" % req["kit"]["stage"].upper())
        if prev and prev["iter"] != s["iter"]:
            smaller = set(bundles) < set(prev["bundles"]) or sm["n_endpoints"] < prev["n_endpoints"] or sm["wns_ps"] > prev["wns_ps"]
            new = any("%s=%s" % (b, q["construct"]) not in prev["applied"] for b, q in
                      (("%s:%s" % (q["family"], q["bundle"]["name"]), q) for q in req["requests"]))
            if not (smaller or new):
                return self.stuck("NO-PROGRESS: the failing set is not smaller and no new construct is left",
                                  {b: "still failing after %s" % [a for a in prev["applied"] if a.startswith(b + "=")] for b in bundles})
        s["history"] = [h for h in s["history"] if h["iter"] != s["iter"]] + [
            {"iter": s["iter"], "kit": dict(s["kit"]), "stage": req["kit"]["stage"], "wns_ps": sm["wns_ps"], "n_endpoints": sm["n_endpoints"],
             "bundles": bundles, "applied": list(prev["applied"]) if prev else []}]
        s["step"] = "apply"
        return None

    def current_request(self):
        """the request with every already-refused construct replaced by the bundle's next alternative"""
        s = self.st
        req = C.load_request(s["request"])
        out, dead = [], {}
        for q in req["requests"]:
            name = "%s:%s" % (q["family"], q["bundle"]["name"])
            tried = s["refused"].get(name, {})
            options = [{"construct": q["construct"], "ask": q["ask"]}] + q["alternatives"]
            left = [o for o in options if o["construct"] not in tried]
            if not left:
                dead[name] = "; ".join("%s: %s" % kv for kv in tried.items())
                continue
            q = dict(q, construct=left[0]["construct"], ask=left[0]["ask"], alternatives=left[1:])
            out.append(q)
        # the summary keeps describing the measured failure
        return dict(req, requests=out), dead

    def step_apply(self):
        s = self.st
        # the insertion step is pluggable: an external command with the same contract (cut_request in, cut_response out)
        fam = {"family": "external", "adapter": shlex.split(s["apply_cmd"])} if s.get("apply_cmd") else \
            C.lookup_family(self.die, self.type, self.families)
        if fam is not None and s.get("fallback_iter") == s["iter"]:
            base = C.lookup_family(self.die, self.type, self.families) or {}
            if base.get("fallback"):
                fam = {"family": "fallback", "adapter": base["fallback"]}
        if fam is None:
            return self.stuck("NO-ADAPTER: no families.json entry for %s %s" % (self.die, self.type),
                              {b: "NO-ADAPTER" for b in s["history"][-1]["bundles"]})
        req, dead = self.current_request()
        s["stuck"] = dead
        if not req["requests"]:
            return self.stuck("every bundle refused with every alternative", dead)

        def script(d):
            C.dump(req, str(d / "cut_request.json"))
            s["sent"] = str(d / "cut_request.json")
            # under results/: exact_check's evidence comparison ignores generated-source hashes of paths there
            rel = "results/autoloop_out/%s/%s/it%d_%s" % (self.die, self.type, s["iter"], d.name)
            s["apply_out"] = str(self.tree / rel)
            return apply_script(self.tree, fam["adapter"], d / "cut_request.json", rel, d, self.exec_host())
        rc, d = self.job("apply", script)
        if rc is None:
            return WAIT
        if rc == 75 and "TREE-IN-USE" in ((d / "log").read_text(errors="replace") if (d / "log").is_file() else ""):
            self.note("driver tree in use by a rebuild unit: apply later")
            return WAIT
        if rc not in (0, 3) and self.not_run(d):
            return WAIT
        if rc not in (0, 3) or not (d / "cut_response.json").is_file():
            return self.tool_error("adapter %s rc %s (%s/log)" % (fam["family"], rc, d))
        sent = C.load_request(s["sent"])
        resp = C.load_response(str(d / "cut_response.json"), sent)
        s["errors"] = 0
        s["response"] = str(d / "cut_response.json")
        byid = {q["id"]: q for q in sent["requests"]}
        if self.try_fallback(sent, resp, byid):
            return None
        missing = E.missing_consumers(sent, resp) + s.get("fallback_missing", {}).get(str(s["iter"]), [])
        retry, applied = False, []
        for r in resp["results"]:
            q = byid[r["id"]]
            name = "%s:%s" % (q["family"], q["bundle"]["name"])
            if r["status"] == "REFUSED":
                s["refused"].setdefault(name, {})[q["construct"]] = r["reason"]
                # NO-CONSUMER is a report: this cut is not applied, nothing else of the type is held
                if q["alternatives"] and not r["reason"].startswith(("NOT-MY-FAMILY", "NO-CONSUMER")):
                    retry = True
                else:
                    s["stuck"][name] = r["reason"]
            else:
                applied.append("%s=%s" % (name, q["construct"]))
        changed = any(r["status"] in ("APPLIED", "WIDENED") for r in resp["results"])
        if retry and not changed:
            self.note("all refused, retrying with the next alternative")
            return None
        if not applied:
            return self.stuck("adapter %s refused every request" % fam["family"], s["stuck"])
        h = s["history"][-1]
        fresh = [a for a in applied if a not in h["applied"]]
        h["applied"] = h["applied"] + fresh
        if not changed:
            if not resp["rebuild"].get("types"):
                return self.stuck("ALREADY: the generator reports every construct present and names nothing to rebuild",
                                  {a.split("=")[0]: "ALREADY applied, still failing" for a in applied})
            s["step"] = "rebuild"
            return None
        self.open_equivalence(sent, resp, missing)
        s["step"] = "rebuild"
        return None

    def try_fallback(self, sent, resp, byid):
        """families.json "fallback" (netpipe, the netlist stage inserter): when the family generator applied NOTHING and
        refused a stage only for lack of a knob or consumer, the same request goes to the fallback.  Never a held family."""
        s = self.st
        base = C.lookup_family(self.die, self.type, self.families) or {}
        if not base.get("fallback") or s.get("fallback_iter") == s["iter"] or held(self.die, self.type):
            return False
        if any(r["status"] != "REFUSED" for r in resp["results"]):
            return False
        why = [r for r in resp["results"] if byid[r["id"]]["construct"] == "stage" and
               r["reason"].startswith(("NO-GENERATOR-KNOB", "NO-CONSUMER"))]
        if not why:
            return False
        s["fallback_iter"] = s["iter"]
        s.setdefault("fallback_missing", {})[str(s["iter"])] = E.missing_consumers(sent, resp)
        self.note("the family generator refused every request (%d stage ask(s) for lack of a knob / consumer): trying the fallback %s"
                  % (len(why), " ".join(base["fallback"])))
        return True

    def not_run(self, d):
        log = (d / "log").read_text(errors="replace") if (d / "log").is_file() else ""
        if NOT_RUN.search(log):
            self.note("not admitted (ot-run NOT RUN): wait")
            return True
        return False

    # -------------------------------------------------------- equivalence: runs beside the build, never in front of it
    def open_equivalence(self, sent, resp, missing):
        s = self.st
        key = str(s["iter"])
        ch = E.changes(sent, resp)
        e = s["equiv"][key] = {"state": "PENDING", "rating": "NOT-RUN", "reason": "exact check not finished", "unobserved": [],
                               "changes": ch, "missing": missing, "plan_sha": sent.get("plan", ""), "response": s["response"],
                               "sent": s["sent"], "apply_out": s["apply_out"], "tries": 0}
        if resp.get("exact"):
            self.submit_exact(key, e)
        else:
            e["reason"] = "NO-PROOF: the response declares no exact block"
        self.note("equivalence PENDING, %d change(s); exact check started in parallel" % len(ch))

    def submit_exact(self, key, e):
        e["seq"] = e.get("seq", 0) + 1                    # a directory per submission: an old rc file is never read again
        d = self.dir / ("it%s" % key) / ("exact%d" % e["seq"])
        d.mkdir(parents=True, exist_ok=True)
        e["tries"] += 1
        (d / "cmd.sh").write_text(exact_script(self.tree, e["apply_out"], C.load_response(e["response"]), d, self.st.get("adopt"), self.exec_host()))
        unit = "al-%s-%s-%s-exact%d-%d" % (self.die, re.sub(r"[^A-Za-z0-9_]", "_", self.type)[:60], key, e["tries"], int(time.time()))
        if self.dry:
            return
        self.world.submit(d, unit)
        e["job"] = {"dir": str(d), "unit": unit}
        self.note("submitted %s %s (parallel)" % (unit, d))

    def collect_exact(self):
        """finished exact jobs -> records.  A PENDING state changes only on a result file; time never makes it PASS."""
        s = self.st
        for key, e in sorted(s.get("equiv", {}).items()):
            j = e.get("job")
            if j:
                rc = self.world.poll(Path(j["dir"]), j["unit"])
                if rc is None:
                    continue
                e.pop("job")
                e["record"] = str(Path(j["dir"]) / "exact.json")
                self.note("exact job %s ended rc %s" % (j["unit"], rc))
                if not Path(e["record"]).is_file():
                    e.pop("record")
                    e.update(state="PENDING", rating="NOT-RUN", reason="exact check did not run (rc %s, %s)" % (rc, j["dir"]))
                    if self.not_run(Path(j["dir"])):
                        e["tries"] -= 1                       # not admitted is not an attempt: ask again later
                    if e["tries"] < MAX_TOOL_ERRORS:
                        self.submit_exact(key, e)
            if e.get("record"):                               # re-read each time: a stronger checker may re-judge it
                try:
                    doc = json.loads(Path(e["record"]).read_text())
                except (OSError, ValueError):
                    continue
                v = E.judge(doc)
                changed = (v["state"], v["rating"], v["reason"]) != (e["state"], e["rating"], e["reason"])
                e.update(v)
                if changed:
                    self.note("equivalence %s (rating %s) %s" % (v["state"], v["rating"], v["reason"][:200]))
                    self.record_measured(e, doc)
        self.sync_equivalence()

    def record_measured(self, e, doc):
        """a measured lag: the die lockfile takes the as-built source (bind sha, lag.json sha) of the exactness run"""
        layer = doc.get("layers", {}).get("asbuilt", {})
        self.st["lag_mode"] = layer.get("mode", "not-judged")
        if self.st["lag_mode"] == "measured" and e.get("sent"):
            try:
                root = self.dir if remote(self.st.get("exec_host")) else self.tree      # no hub copy of a remote tree
                C.record_lock(str(root), C.load_request(e["sent"]), C.load_response(e["response"]), layer["source"])
            except (C.CutError, OSError, KeyError) as x:
                self.note("lock not updated: %s" % str(x)[:200])

    # -------------------------------------------------------- one rebuild of a type at a time, whatever the sensor
    def lock_file(self):
        return self.coord / "lanes/handoff/AUTOLOOP/rebuild-locks" / ("%s__%s.json" % (self.die, re.sub(r"[^A-Za-z0-9_.]", "_", self.type)))

    def rebuild_lock(self):
        """take the die/type rebuild lock before a launch -> "" (taken) or who holds it.  The lock names the owner's state
        file; it is held while that loop is launching or the kit it launched is still being built, and is stale otherwise,
        so nothing has to release it."""
        if self.dry:
            return ""
        path = self.lock_file()
        path.parent.mkdir(parents=True, exist_ok=True)
        me = {"sensor": self.st.get("x_loop") or "setup", "state": str(self.state_path)}
        with open(str(path) + ".flock", "w") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            try:
                owner = json.loads(path.read_text())
            except (OSError, ValueError):
                owner = None
            if owner and owner.get("state") != me["state"] and self.lock_busy(owner):
                return "%s loop (%s)" % (owner.get("sensor"), owner.get("state"))
            C.write_json(me, str(path))
            self.save(mirror=False)          # the other sensor judges this lock from this state file
        return ""

    def lock_busy(self, owner):
        try:
            st = json.loads(Path(owner["state"]).read_text())
        except (OSError, ValueError, KeyError):
            return False
        if st.get("verdict") != "RUNNING":
            return False
        if st.get("step") == "rebuild":
            return True
        if not st.get("new_kit"):
            return False
        unit = st.get("kit_unit", "")
        return bool(unit and self.world.unit_state(unit) == "active") or self.world.kit_state(st["kit"]["host"], st["kit"]["dir"]) == "running"

    def exec_host(self):
        """where apply / exact run: the hub, or the live host given / picked by ot-run (--exec-host auto)"""
        h = self.st.get("exec_host") or ""
        if h == "auto":
            h = self.world.pick_host()
            self.st["exec_host"] = h
            self.note("apply / exact host picked by ot-run: %s" % h)
        return h or None

    def post(self, name, line):
        if self.dry:
            return
        p = self.coord / "lanes/posts" / name
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "a") as f:
            f.write("- %s %s\n" % (time.strftime("%Y-%m-%d %H:%M PST"), line))

    def ledger(self, **fields):
        if not self.dry:
            LG.update(self.die, self.type, str(self.coord), **fields)

    def sync_equivalence(self):
        """markers into the record dir and the kit, ledger note, one hub post per marker and per defect"""
        s = self.st
        entries = s.get("equiv", {})
        state, reason = E.overall(entries)
        s["equivalence"] = E.text(state, reason)
        for key, e in sorted(entries.items()):
            if e.get("state") == "DEFECT" and e.get("defect_posted") != e["reason"]:
                e["defect_posted"] = e["reason"]
                self.ledger(note="equivalence DEFECT it%s: %s" % (key, e["reason"]))
                self.post("AUTOLOOP.md", "DEFECT [AUTOLOOP/driver -> AUTOLOOP, DIECOMP, COORD] %s %s it%s: equivalence DEFECT (known defect to fix on this "
                          "type; the build is not stopped): %s; record %s" % (self.die, self.type, key, e["reason"], e.get("record", "-")))
            if not e.get("launched"):
                continue
            m = E.marker(self.die, self.type, entries, int(key))
            if m is None:
                continue
            text = json.dumps(m, indent=1, sort_keys=True) + "\n"
            sha = hashlib.sha256(text.encode()).hexdigest()
            rec = self.dir / ("it%s" % key) / E.MARKER
            if e.get("marker_sha") != sha:
                rec.parent.mkdir(parents=True, exist_ok=True)
                rec.write_text(text)
                e["marker_sha"], e["marker"] = sha, str(rec)
            if not e.get("listed"):
                e["listed"] = True
                self.post("DIECOMP.md", "PENDING-LIST [AUTOLOOP -> DIECOMP] die %s type %s change %s marker %s check owed: %s owner AUTOLOOP"
                          % (self.die, self.type, ",".join("%s:%s:%d" % (c["kind"], c["where"], c["cycles"]) for c in m["changes"])[:600], rec,
                             "exact_check + lag consumers (%d missing)" % len(m["lag_consumers_missing"])))
            kit = e.get("kit")
            if kit and e.get("kit_sha") != sha and not self.dry and self.world.put_marker(kit["host"], kit["dir"], E.MARKER, text):
                e["kit_sha"] = sha

    def step_rebuild(self):
        s = self.st
        reps = representatives(self.allowlist)
        if held(self.die, self.type):
            rep = reps.get(self.type)
            if rep is None or not rep.get("kit"):
                s["verdict"] = "HELD-REDESIGN"
                self.note("HELD-REDESIGN: %s, not rebuilt" % ("representative without a kit" if rep is not None else "family under redesign"))
                return HELD
            new = {"host": rep.get("host", s["kit"]["host"]), "dir": rep["kit"].rstrip("/")}
            if new == s["kit"] or any(h["kit"] == new for h in s["history"]):
                s["verdict"] = "HELD-REDESIGN"
                self.note("HELD-REDESIGN: the representative kit is already measured")
                return HELD
            self.note("representative: adopting the owner lane's kit %s:%s" % (new["host"], new["dir"]))
            s.update(kit=new, iter=s["iter"] + 1, step="measure", refused={}, new_kit=True, kit_unit="", rebuild_spec="")
            return None
        resp = C.load_response(s["response"])
        spec = resp["rebuild"].get("spec", "")
        if not runnable(spec, REPO if remote(s.get("exec_host")) else self.tree):
            return self.stuck("REBUILD-NOT-EXECUTABLE: rebuild.spec is not a runnable command line: %r" % spec[:300])
        sha = response_sha(resp)
        if s.get("rebuild_failed", {}).get("response_sha") == sha:
            return self.rebuild_failed(sha, s["rebuild_failed"]["reason"] + " (response unchanged: not run again)")
        busy = self.rebuild_lock()
        if busy:
            self.note("waiting: the type's rebuild is held by the %s" % busy)
            return WAIT

        def script(d):
            # said before it happens: one paid run per iteration, never a duplicate
            self.post("AUTOLOOP.md", "LAUNCH [AUTOLOOP/driver -> AUTOLOOP, COORD] %s %s it%d: submitting the rebuild (job %s); response %s; equivalence %s"
                      % (self.die, self.type, s["iter"], d, s["response"], s.get("equivalence", "NONE")))
            self.ledger(iter=str(s["iter"]), step="rebuild", verdict="LAUNCHING")
            e = s["equiv"].get(str(s["iter"]))
            if e is not None:
                e["launched"] = True
                self.sync_equivalence()                      # the marker exists before the build does
            if remote(s.get("exec_host")):
                hub_dir = str(Path(s["response"]).parent)
                return rebuild_script(REPO, hub_spec(spec, s["apply_out"], self.tree, hub_dir), s, Path(hub_dir), d)
            return rebuild_script(self.tree, spec, s, Path(s["response"]).parent, d)
        rc, d = self.job("rebuild", script)
        if rc is None:
            return WAIT
        out = (d / "rebuild.out").read_text(errors="replace") if (d / "rebuild.out").is_file() else ""
        err = (d / "rebuild.err").read_text(errors="replace") if (d / "rebuild.err").is_file() else ""
        if rc == -1:
            return self.tool_error("rebuild job vanished without an exit status (%s)" % d)
        if rc != 0:
            reason = last_line(out + "\n" + err)
            if reason.startswith(WAIT_REFUSALS):
                self.note("waiting: " + reason)
                return WAIT
            if reason.startswith("TOOL-ERROR"):
                return self.tool_error("rebuild: %s (%s/log)" % (reason, d))
            return self.rebuild_failed(sha, "rc %s: %s (%s/log)" % (rc, reason, d))
        try:
            nk, unit = parse_rebuild(out)
        except ValueError as e:
            return self.rebuild_failed(sha, "exit 0 but %s (%s/log)" % (e, d))
        self.note("rebuild launched: %s:%s %s" % (nk["host"], nk["dir"], unit))
        if str(s["iter"]) in s["equiv"]:
            s["equiv"][str(s["iter"])]["kit"] = nk
        self.ledger(iter=str(s["iter"]), step="rebuild", verdict="RUNNING", host=nk["host"], unit=unit, kit=nk["dir"])
        self.post("AUTOLOOP.md", "RUNNING [AUTOLOOP/driver -> AUTOLOOP, COORD] %s %s it%d: unit %s host %s kit %s, equivalence %s"
                  % (self.die, self.type, s["iter"], unit or "-", nk["host"], nk["dir"], s.get("equivalence", "NONE")))
        s.pop("rebuild_failed", None)
        if remote(s.get("exec_host")):
            s["rebuild_root"] = str(REPO)
            spec = hub_spec(spec, s["apply_out"], self.tree, Path(s["response"]).parent)
        s.update(before_rebuild={"kit": s["kit"], "iter": s["iter"]}, rebuild_spec=spec, rebuild_sha=sha, rebuild_inputs=self.inputs()["adapters"],
                 kit=nk, kit_unit=unit, new_kit=True, iter=s["iter"] + 1, step="measure", refused={}, errors=0)
        return WAIT

    def rebuild_failed(self, sha, reason):
        self.st["rebuild_failed"] = {"response_sha": sha, "reason": reason.split(" (response unchanged")[0],
                                     "adapters": self.st.pop("rebuild_inputs", None) or self.inputs()["adapters"]}
        self.st["verdict"] = "REBUILD-FAILED"
        self.st["reason"] = reason
        self.st["step"] = "apply"      # a re-opened loop asks the adapter again and rebuilds only a changed response
        self.note("REBUILD-FAILED " + reason)
        return STUCK

    def run(self):
        s = self.st
        done = {"PASS": PASS, "STUCK": STUCK, "REBUILD-FAILED": STUCK, "HELD-REDESIGN": HELD}
        self.collect_exact()
        if s["verdict"] in done:
            return done[s["verdict"]]
        for _ in range(12):
            try:
                rc = getattr(self, "step_" + s["step"])()
            except (C.CutError, RuntimeError, OSError, subprocess.SubprocessError) as e:
                rc = self.tool_error(str(e)[:600])
            self.sync_equivalence()
            self.save(mirror=rc is not None)
            if rc is not None:
                return rc
        return WAIT


def status_rows(root, die=None, type_id=None):
    rows = []
    for p in sorted(Path(root).glob("*/*/autoloop_state.json")):
        try:
            s = json.loads(p.read_text())
        except (OSError, ValueError):
            continue
        if (die and s["die"] != die) or (type_id and s["type"] != type_id):
            continue
        rows.append({"die": s["die"], "type": s["type"], "iter": s["iter"], "wns_ps": s.get("wns_ps"), "endpoints": s.get("n_endpoints"),
                     "families": s.get("by_family", {}), "step": s["step"], "verdict": s["verdict"], "reason": s.get("reason", "") if s["verdict"] in ("STUCK", "REBUILD-FAILED") else "",
                     "equivalence": s.get("equivalence", "NONE"),
                     "kit": s["kit"], "updated": s.get("updated", "")})
    return rows


def status_line(r):
    fam = ",".join("%s=%s" % kv for kv in sorted(r["families"].items())) or "-"
    return "\t".join(map(str, [r["die"], r["type"], "iter=%d" % r["iter"], "wns=%s" % r["wns_ps"], "left=%s" % fam, "step=%s" % r["step"],
                               r["verdict"] + (" " + r["reason"][:120] if r["reason"] else ""),
                               ("timing PASS, " if r["verdict"] == "PASS" else "") + "equivalence " + r.get("equivalence", "NONE")[:160]]))


def physical(a):
    """the physical sensor is PhysLoop's own command line: the same arguments are passed on, its exit code returned"""
    sys.path.insert(0, str(HERE.parent / "physloop"))
    sys.modules.setdefault("autoloop", sys.modules[__name__])       # PhysLoop subclasses THIS module's Loop
    import physloop
    argv = [a.cmd]
    for name in ("die", "type"):
        if getattr(a, name):
            argv += ["--" + name, getattr(a, name)]
    if a.root:
        argv += ["--root", a.root]
    if a.cmd == "status":
        argv += ["--json"] if a.json else []
    else:
        argv += ["--kit", a.kit, "--host", a.host]
        argv += ["--classify-only"] if a.classify_only else []
        argv += ["--take", a.take] if a.take else []
        argv += ["--dry-run"] if a.dry_run else []
        argv += ["--wait"] if a.wait else []
    return physloop.main(argv)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--die", required=True, choices=C.DIES)
    r.add_argument("--type", required=True)
    r.add_argument("--kit", required=True)
    r.add_argument("--host", default=socket.gethostname())
    r.add_argument("--allowlist", default=str(DEF_ALLOW))
    r.add_argument("--tree", default="")
    r.add_argument("--adopt-evidence", default="", help="JSON {source, their_root, their_out, their_twin, their_logs}: the exact step "
                   "adopts these finished benches instead of running any (remembered in the state)")
    r.add_argument("--exec-host", default="", help="host of the apply / exact jobs and their tree when the hub cannot admit them; "
                   "'auto' = ot-run picks a live host once (remembered in the state)")
    r.add_argument("--apply-cmd", default="", help="external insertion command used instead of the family adapter: it is run as "
                   "`CMD apply --request cut_request.json --out DIR` and writes DIR/cut_response.json (remembered in the state)")
    r.add_argument("--dry-run", action="store_true", help="show the job that would be submitted; no state, no job")
    r.add_argument("--classify-only", action="store_true", help="--sensor physical: classify, apply nothing")
    r.add_argument("--take", default="", help="--sensor physical: apply although another lane owns the type (the reason, recorded)")
    r.add_argument("--wait", action="store_true", help="--sensor physical: stay while the loop's own short job runs")
    st = sub.add_parser("status")
    st.add_argument("--die")
    st.add_argument("--type")
    st.add_argument("--json", action="store_true")
    for p in (r, st):
        p.add_argument("--root", default=None, help="state root (default per sensor)")
        p.add_argument("--sensor", default="setup", choices=("setup", "physical"),
                       help="setup = timing (this driver); physical = congestion / DRC (tools/physloop/physloop.PhysLoop), same exit codes")
    a = ap.parse_args(argv)
    if a.sensor == "physical":
        return physical(a)
    a.root = a.root or str(DEF_ROOT)
    if a.cmd == "status":
        rows = status_rows(a.root, a.die, a.type)
        print(json.dumps(rows, indent=1) if a.json else "\n".join(map(status_line, rows)))
        return 0
    if a.dry_run:
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            rc = Loop(a.die, a.type, a.kit, a.host, d, a.allowlist, tree=a.tree or None, dry=True).run()
        return rc
    d = Path(a.root) / a.die / a.type
    d.mkdir(parents=True, exist_ok=True)
    with open(d / ".lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            print("autoloop: another call holds %s" % d)
            return WAIT
        loop = Loop(a.die, a.type, a.kit, a.host, a.root, a.allowlist, tree=a.tree or None)
        if a.adopt_evidence:
            adopt = json.loads(Path(a.adopt_evidence).read_text())
            missing = [k for k in ("source", "their_root", "their_out", "their_twin", "their_logs") if not adopt.get(k)]
            if missing:
                ap.error("--adopt-evidence: missing %s" % ", ".join(missing))
            loop.st["adopt"] = adopt
        if a.apply_cmd:
            loop.st["apply_cmd"] = a.apply_cmd
        if a.exec_host and loop.st.get("exec_host") in (None, "", "auto"):
            loop.st["exec_host"] = a.exec_host
        rc = loop.run()
        loop.save()
        print(status_line(status_rows(a.root, a.die, a.type)[0]) + "\texit=%d" % rc)
        return rc


if __name__ == "__main__":
    sys.exit(main())

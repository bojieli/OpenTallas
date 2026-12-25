#!/usr/bin/env python3
"""idle_fill.py -- IDLE-FILL controller (FLEET-UTIL 12-06, OWNER: "the fleet will be underutilized if I do not push you after several days").

A standing BACKLOG of launchable, useful work (more radical arms per type, second seeds, a winning form replicated across its family,
Codex-race arms, probes for types that never ran) and a controller that, whenever a host has free admission (>= --min-gb GB admitted AND
>= --min-idle idle cores AND no waiter queued on it) launches the next backlog item by priority.  It does NOT replace the wave: kit_wave /
ot_sched launch the wave's own ENQUEUED rows first and keep honouring kit_wave.json holds; this only fills what is left.  The status text and
host arithmetic are ot-run's own (`ot-run --status`; under_use.host_idle for the cores), never a second admission model.

  backlog.tsv  (tab separated, header first; `idle_fill.py add` appends)
    id  stage  prio  kind  die  dir  mem_gb  threads  portable  key  requires  supersede_if  cmd
    stage 1 = stage-1 critical path (route + export), 2 = timing, 3 = merged DRC / equivalence; items run in (stage, prio) order, so stage 3
              never launches while a stage-1 item fits the host.
    kind   arm | seed | replicate | race | probe | other (label only; `replicate` items are shell commands such as ot_fanout.py, run without ot-run)
    portable  1 = the inputs exist on every host, so the controller may pin the launch to the idle host; 0 = unpinned, ot-run places it
    key       kit_wave_state key (die|item|...) of the row the item belongs to: a CANCELLED / SUPERSEDED / signed row is never launched
    requires  a path that must exist on the hub; supersede_if a path whose existence means "superseded" (e.g. <dir>/.superseded)
  state: idle-fill-state.json (launched ids; an id launches once), idle-fill.log, idle-events.tsv (every run: idle hosts, backlog size, action).
Never launches onto localhost when ot-run reports it DRAINING / refusing job dirs; never more than --max-per-run launches per run; --dry changes nothing."""
import argparse, fcntl, json, os, re, shlex, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ot_hub as HUBID   # COORD-MOVE 12-06
D = os.environ.get("IDLE_FILL_DIR", os.path.expanduser("~/coord/autopilot/idle_fill"))
COLS = "id stage prio kind die dir mem_gb threads portable key requires supersede_if cmd".split()
DEAD = ("CANCELLED", "SUPERSEDED", "SIGNED", "SIGNED-LINKED", "SIGNED-UNVERSIONED", "ARCHIVED", "DEDUP-CREDITED")
HOST = re.compile(r"([A-Za-z0-9_.-]+) admits (-?\d+) GB.*?load (\d+(?:\.\d+)?)/(\d+)\b(.*)")
TERMINATED = {"epyc2", "epyc3", "epyc4", "epyc5", "epyc6", "epyc11", "epyc12", "intel1"}


def parse_status(text):
    """-> {host: dict(admits, cores, load, idle, waiters, refusing)} from the `ot-run --status` text"""
    out = {}
    for part in (text or "").split("|"):
        m = HOST.search(part)
        if not m:
            continue
        h, rest = m.group(1), m.group(5)
        w = re.search(r"waiters (\d+):", rest)
        out[h] = dict(admits=int(m.group(2)), cores=int(m.group(4)), load=float(m.group(3)), idle=max(0, int(round(int(m.group(4)) - float(m.group(3))))),
                      waiters=int(w.group(1)) if w else 0, refusing=("DRAINING" in rest or "refused" in rest))
    return out


def free_hosts(hosts, min_gb=48, min_idle=8):
    """hosts with free admission and idle cores and nothing queued, most idle cores first"""
    ok = [h for h, v in hosts.items() if h not in TERMINATED and v["admits"] >= min_gb and v["idle"] >= min_idle and v["waiters"] == 0 and not v["refusing"]]
    return sorted(ok, key=lambda h: -hosts[h]["idle"])


def read_backlog(path):
    rows = []
    if not os.path.exists(path):
        return rows
    for i, l in enumerate(open(path, encoding="utf-8")):
        if i == 0 or not l.strip() or l.startswith("#"):
            continue
        p = l.rstrip("\n").split("\t")
        p += [""] * (len(COLS) - len(p))
        r = dict(zip(COLS, p[:len(COLS)]))
        try:
            r.update(stage=int(r["stage"] or 3), prio=int(r["prio"] or 100), mem_gb=int(float(r["mem_gb"] or 8)), threads=int(r["threads"] or 1))
        except ValueError:
            continue
        rows.append(r)
    return rows


FS_HOST = os.environ.get("IDLE_FILL_FS_HOST", "intel2")     # the build host whose disk backlog paths (requires / supersede_if / dir) were written against


def hub_exists(path, run=subprocess.run):
    """COORD-MOVE 12-06: backlog paths name files on the old hub's disk.  On a hub that is a build host: a local test, as before.  On a
    coordination-only hub: asked on FS_HOST over ssh; no answer raises (the caller skips the run: "cannot tell" never launches or supersedes)."""
    if HUBID.is_build_host():
        return os.path.exists(path)
    r = run(HUBID.argv(FS_HOST, "test -e %s && echo Y || echo N" % shlex.quote(path)), capture_output=True, text=True, timeout=60)
    a = (r.stdout or "").strip()
    if r.returncode != 0 or a not in ("Y", "N"):
        raise OSError("idle_fill: no answer from %s for %s" % (FS_HOST, path))
    return a == "Y"


def skip_reason(r, state, wave_items, exists=hub_exists):
    """why this item must not launch (None = launchable): never a superseded row, never twice"""
    if r["id"] in state:
        return "already launched"
    if r["requires"] and not exists(r["requires"]):
        return "requires missing"
    if r["supersede_if"] and exists(r["supersede_if"]):
        return "superseded (marker)"
    if r["dir"] and exists(os.path.join(r["dir"], ".superseded")):
        return "superseded (dir marker)"
    if r["key"]:
        w = (wave_items or {}).get(r["key"])
        if w is not None and w.get("status") in DEAD:
            return "wave row " + w.get("status")
    return None


def pick(rows, state, wave_items, host_view, exists=hub_exists):
    """-> next launchable item that fits host_view {admits, idle}: lowest (stage, prio); fit = mem <= admits and threads <= idle (replicate items fit anywhere)"""
    for r in sorted(rows, key=lambda r: (r["stage"], r["prio"], r["id"])):
        if skip_reason(r, state, wave_items, exists):
            continue
        if r["kind"] != "replicate" and (r["mem_gb"] > host_view["admits"] or r["threads"] > host_view["idle"]):
            continue
        return r
    return None


def argv_for(r, host):
    if r["kind"] == "replicate":
        return ["bash", "-c", r["cmd"]] if HUBID.is_build_host() else HUBID.argv(FS_HOST, r["cmd"])     # COORD-MOVE 12-06: never a shell job on a coordination-only hub
    a = ["ot-run"]
    if r["portable"] == "1" and host:
        a += ["--hosts", host]
    a += ["--mem", str(r["mem_gb"]), "--threads", str(r["threads"])]
    if r["dir"]:
        a += ["--dir", r["dir"]]
    return a + ["--", "bash", "-c", r["cmd"]]


def load_json(p, d):
    try:
        return json.load(open(p))
    except Exception:
        return d


def status_text():
    return subprocess.run(["ot-run", "--status"], capture_output=True, text=True, timeout=240).stdout


def paused_hosts(path=None):
    """FAIRSHARE-1207: hosts whose ot-fairshare status line shows paused jobs (idle cores there are not free slots)"""
    try:
        with open(path or os.path.join(os.path.dirname(os.path.dirname(D)), "lanes/FAIRSHARE-STATUS.txt")) as f:
            return {m.group(1) for m in re.finditer(r"^([\w.-]+): running .*\| paused ([1-9]\d*) jobs", f.read(), re.M)}
    except OSError:
        return set()


def run_once(dry=False, min_gb=48, min_idle=8, max_per_run=4, status=None, now=None, launcher=None):
    os.makedirs(D, exist_ok=True)
    lock = open(os.path.join(D, ".lock"), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return ["busy"]
    now = now or time.time()
    st_path = os.path.join(D, "idle-fill-state.json")
    state = load_json(st_path, {})
    hosts = parse_status(status if status is not None else status_text())
    rows = read_backlog(os.path.join(D, "backlog.tsv"))
    wave = (load_json(os.environ.get("KIT_WAVE_STATE", os.path.expanduser("~/coord/autopilot/kit_wave_state.json")), {}) or {}).get("items", {})
    free = [h for h in free_hosts(hosts, min_gb, min_idle) if h not in paused_hosts()]
    acts, launched = [], 0
    try:
        [skip_reason(r, state, wave) for r in rows]          # COORD-MOVE 12-06: path tests may need the old hub; unreachable = no run
    except (OSError, subprocess.TimeoutExpired) as e:
        return [f"skipped: {e}"]
    for h in free:
        if launched >= max_per_run:
            break
        view = dict(hosts[h])
        r = pick(rows, state, wave, view)
        if not r:
            continue
        argv = argv_for(r, h)
        acts.append(f"{'DRY ' if dry else ''}LAUNCH {r['id']} stage {r['stage']} {r['kind']} -> {h if r['portable'] == '1' else 'ot-run places'} ({r['mem_gb']} GB {r['threads']} thr)")
        if not dry:
            log = open(os.path.join(D, f"launch-{r['id']}.log"), "ab")
            env = dict(os.environ, OT_LANE="FLEET-UTIL")
            p = (launcher or subprocess.Popen)(argv, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True, env=env)
            state[r["id"]] = dict(at=int(now), host=h, pid=getattr(p, "pid", 0), argv=" ".join(map(shlex.quote, argv))[:400])
            hosts[h]["admits"] -= r["mem_gb"]; hosts[h]["idle"] -= r["threads"]
        launched += 1
    pending = [r for r in rows if not skip_reason(r, state, wave)]
    wave_q = sum(1 for w in wave.values() if w.get("status") == "ENQUEUED")      # the wave's own rows (it launches them; never duplicated here)
    if acts:
        why = ";".join(acts)
    elif free and not pending and wave_q:
        why = f"idle host, backlog empty, wave has {wave_q} ENQUEUED rows: wave placement lag, not lack of work"
    elif free and not pending:
        why = "idle host, backlog empty AND no wave rows: lanes need to add work (idle_fill.py add)"
    else:
        why = "nothing to do"
    line = f"{time.strftime('%FT%T', time.gmtime(now))}Z\tidle_hosts={','.join(free) or '-'}\tbacklog_pending={len(pending)}\twave_enqueued={wave_q}\tlaunched={launched}\t" + why
    if not dry:
        json.dump(state, open(st_path, "w"))
        open(os.path.join(D, "idle-events.tsv"), "a").write(line + "\n")
    return [line] + acts


def add(a):
    os.makedirs(D, exist_ok=True)
    p = os.path.join(D, "backlog.tsv")
    new = not os.path.exists(p)
    with open(p, "a", encoding="utf-8") as f:
        if new:
            f.write("\t".join(COLS) + "\n")
        f.write("\t".join(str(getattr(a, c)) for c in COLS).replace("\n", " ") + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run"); r.add_argument("--dry", action="store_true"); r.add_argument("--min-gb", type=int, default=48); r.add_argument("--min-idle", type=int, default=8); r.add_argument("--max-per-run", type=int, default=4)
    sp.add_parser("list")
    ad = sp.add_parser("add")
    for c in COLS:
        ad.add_argument("--" + c.replace("_", "-"), dest=c, default={"stage": "1", "prio": "100", "kind": "arm", "mem_gb": "48", "threads": "8", "portable": "0"}.get(c, ""))
    a = ap.parse_args(argv)
    if a.cmd == "run":
        print("\n".join(run_once(a.dry, a.min_gb, a.min_idle, a.max_per_run)))
    elif a.cmd == "add":
        add(a)
    else:
        state = load_json(os.path.join(D, "idle-fill-state.json"), {})
        for r in read_backlog(os.path.join(D, "backlog.tsv")):
            print(r["id"], r["stage"], r["prio"], r["kind"], "LAUNCHED" if r["id"] in state else (skip_reason(r, state, {}) or "pending"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

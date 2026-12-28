#!/usr/bin/env python3
"""BIND-DOOM-1122 (FABLE-FLOW-0350 B1): a die bind that started before a pre-check landed keeps running without it.  Two QC binds
died 2.6 h and 3.3 h in on one coll_core tap name that plan_gate_pre TAPNAME (landed later) refuses in seconds.

Every tick the autopilot calls step(): it posts the findings of the last sweep and, when a sweep is due, starts one detached
(`python3 -I bind_doom.py sweep`).  A sweep lists every live `tools/die_plan/bind.py bind|elab` process on the fleet, and on that
host runs plan_gate_pre of the host's rt/current (the newest pre-checks) against the bind's own plan, tree (OT_REPO_ROOT or process cwd) and
--asbuilt, with only the classes a bind dies of late: TAPNAME, EMITNAME and RESETPUB (COORD: QC V3 n3/cr/b2r reset edge mismatch).  A bind is re-checked when it is new (launch), when
rt/current changed (a new pre-check landed) and at least every RECHECK_S (hourly).

A FAIL posts one `BIND-DOOMED <host>:<pid> <rule>` NEEDS-ACTION to the owning lane (the scratch dir of the bind tree / out) and
writes the plan into autopilot/DOOMED-PLANS.tsv (sha256 + path + rule) so a lane composing on that plan can see it is known bad.
TAPNAME-UNCHECKED (the density base could not be solved in the bind's own tree) is logged, never posted as doomed.  Nothing
is cancelled: the owning lane decides.  Never raises into the tick.

12-26 (COORD): autopilot/bind_doom_skip.tsv on the hub (PATH-PREFIX<TAB>reason, read at every sweep) leaves out the binds whose plan, tree or output
lies in that folder; the tick names them in its log.  A check starts only while a bind that needs it still runs."""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

SWEEP_S = 600                 # a new bind is checked within ~10 min of its start
RECHECK_S = 3600              # every live bind at least hourly
CHECK_TIMEOUT_S = 3600        # COORD 11-22: a cold QC TAPNAME density solve took > 900 s (2 of 5 epyc10 QC binds were left unchecked)
CHECK_PAR = 4                 # checks run in parallel per host; binds of the same (plan path, sha, tree, asbuilt) share one check
RUN_STALE_S = 4 * 3600
STATE = "bind_doom.json"
RUNFILE = "bind_doom.run"
SKIPFILE = "bind_doom_skip.tsv"
DOOMED_TSV = "DOOMED-PLANS.tsv"
POSTED = "bind_doom_posted.json"   # written by the tick only (a detached sweep never races the posted marks)
ONLY = ("TAPNAME", "EMITNAME", "RESETPUB")
DOOM_RE = re.compile(r"^FAIL (TAPNAME|TAPNAME-RETAP|EMITNAME|RESETPUB)[ :]")
LANE_RE = re.compile(r"^/srv/opentallas-scratch\d*/claude/([^/]+)/")
RT_DEFAULT = "/srv/opentallas-scratch2/claude/rt/current"

# runs on each host (python3 -I - <json args>): live binds + the pre-check of each one not in "skip"
REMOTE = r'''
import json, os, subprocess, sys, time, hashlib
a = json.loads(sys.argv[1])
rt = os.path.realpath(a["rt"])
pgp = os.path.join(rt, "tools", "die_plan", "plan_gate_pre.py")
classes = a["classes"]
out = {"rt": rt, "has_pgp": os.path.isfile(pgp), "binds": []}
try:
    up = float(open("/proc/uptime").read().split()[0]); hz = os.sysconf("SC_CLK_TCK")
except Exception:
    up, hz = 0.0, 100
for p in os.listdir("/proc"):
    if not p.isdigit():
        continue
    try:
        argv = open(f"/proc/{p}/cmdline", "rb").read().decode(errors="replace").split("\0")
    except OSError:
        continue
    i = next((k for k, x in enumerate(argv) if x.endswith("tools/die_plan/bind.py")), None)
    if i is None or len(argv) < i + 3 or argv[i + 1] not in ("bind", "elab"):
        continue
    try:
        cwd = os.readlink(f"/proc/{p}/cwd")
        start = int(open(f"/proc/{p}/stat").read().rsplit(")", 1)[1].split()[19])
    except (OSError, ValueError, IndexError):
        continue
    rest = argv[i + 2:]
    plan = rest[0]
    opt = {}
    for k, x in enumerate(rest[:-1]):
        if x in ("--asbuilt", "--out"):
            opt[x[2:]] = rest[k + 1]
    ab = lambda f: f if not f or os.path.isabs(f) else os.path.join(cwd, f)
    plan_abs = os.path.abspath(ab(plan))
    try:
        sha = hashlib.sha256(open(plan_abs, "rb").read()).hexdigest()
    except OSError:
        continue
    # Forked bind workers may chdir into the source tree. Command-line
    # paths still belong to cwd, but PRE needs the actual repo root.
    tree = cwd
    try:
        with open(f"/proc/{p}/environ", "rb") as f:
            root = next((os.fsdecode(x[13:]) for x in f.read().split(b"\0") if x.startswith(b"OT_REPO_ROOT=")), "")
        if root:
            tree = os.path.realpath(ab(root))
    except OSError:
        pass
    b = {"tree": tree, "pid": int(p), "start": start, "key": f"{p}@{start}", "age_s": round(up - start / hz), "sub": argv[i + 1], "cwd": cwd,
         "plan": plan_abs, "plan_sha": sha, "asbuilt": ab(opt.get("asbuilt")), "out": ab(opt.get("out")), "findings": None}
    out["binds"].append(b)
def inside(p, root):
    return bool(p) and any(q == root or q.startswith(root + "/") for q in (os.path.normpath(p), os.path.realpath(p)))


def alive(b):
    try:
        with open(f"/proc/{b['pid']}/stat") as f:
            x = f.read().rsplit(")", 1)[1].split()
        return x[0] not in "ZX" and int(x[19]) == b["start"]
    except (OSError, ValueError, IndexError):
        return False


jobs = {}
for b in out["binds"]:
    b["left_out"] = next((r for r in a.get("skip_paths") or [] if any(inside(b[k], r) for k in ("plan", "tree", "cwd", "out"))), None)
    if b["left_out"]:
        continue
    if b["key"] + "|" + b["plan_sha"] + "|" + rt not in a["skip"] and out["has_pgp"]:
        # Equal JSON in different directories may use distinct adjacent remap bases.
        jobs.setdefault((b["plan_sha"], b["tree"], b["asbuilt"], b["plan"]), []).append(b)


def check(job):
    sha, cwd, asb, plan_abs = job
    b = {"cwd": cwd, "plan": plan_abs, "asbuilt": asb}
    if not any(alive(x) for x in jobs[job]):
        b["error"] = "the bind ended before its check"
    else:
        plan_abs = b["plan"]
        cmd = [sys.executable, "-I", "-B", pgp, "check", "--tree", cwd, "--plan", plan_abs, "--quiet"]
        if b["asbuilt"]:
            cmd += ["--asbuilt", b["asbuilt"]]
        for c in a["all_classes"]:
            if c not in classes:
                cmd += ["--skip", c]
        try:
            # Bound every background solve independently of the live bind.
            env = dict(os.environ, OT_RESET_POOL_J="2", OT_REPO_ROOT=cwd)
            r = subprocess.run(["nice", "-n", "10", "timeout", str(a["timeout"])] + cmd, cwd=cwd, env=env, capture_output=True, text=True)
            lines = (r.stdout + r.stderr).splitlines()
            b["rc"] = r.returncode
            b["findings"] = [x for x in lines if x.startswith("FAIL ")][:20]
            b["verdict"] = next((x for x in lines if x.startswith("PLAN-GATE-PRE ")), "")[:300]
            if not b["verdict"]:
                b["error"] = ("check timed out after %ss" % a["timeout"]) if r.returncode == 124 else "\n".join(lines[-3:])[:400]
        except OSError as e:
            b["error"] = str(e)[:300]
    for x in jobs[job]:
        x.update({k: b[k] for k in ("rc", "findings", "verdict", "error") if k in b})


if jobs:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=max(1, int(a.get("par") or 1))) as ex:
        list(ex.map(check, list(jobs)))
print(json.dumps(out))
'''

ALL_CLASSES = ("SCHEMA", "INPUT", "TOOLS", "ROWS", "GEOM", "KITFIT", "FIXEDCYC", "ROWSINK", "MODULES", "TOOLSTALE", "LANDREMAP", "ABSPATH",
               "ISTCYC", "DEADIN", "TAPNAME", "R8STALE", "RELAYSINK", "EMITNAME", "RESETPUB")


def lane_of(b, lanes=()):
    """owning lane of a bind: the claude/<dir> scratch folder of its tree or out dir, upper-cased (matched to a registry lane when one fits)"""
    for p in (b.get("cwd"), b.get("out"), b.get("plan")):
        m = LANE_RE.match(str(p or "") + "/")
        if m:
            name = m.group(1).upper()
            for ln in lanes:
                if ln.upper() == name:
                    return ln
            return name
    return ""


def doomed(b):
    """-> [finding] that kill this bind late (TAPNAME / TAPNAME-RETAP / EMITNAME FAIL lines); UNCHECKED is not doom"""
    return [x for x in (b.get("findings") or []) if DOOM_RE.match(x)]


def ssh(host, hub):
    return [] if host in ("localhost", hub) else ["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", host]


def probe_host(host, hub, skip, rt=RT_DEFAULT, timeout=CHECK_TIMEOUT_S, run=subprocess.run, skip_paths=()):
    """one host: -> parsed REMOTE output, or {'error': ...}"""
    arg = json.dumps({"rt": rt, "classes": list(ONLY), "all_classes": list(ALL_CLASSES), "skip": sorted(skip), "timeout": timeout, "par": CHECK_PAR, "skip_paths": list(skip_paths)})
    cmd = ssh(host, hub)
    if cmd:                                       # remote: the code goes as one quoted argument
        import shlex
        cmd = cmd + ["cd / && python3 -I -c " + shlex.quote(REMOTE) + " " + shlex.quote(arg)]
    else:
        cmd = ["python3", "-I", "-c", REMOTE, arg]
    try:
        r = run(cmd, capture_output=True, text=True, timeout=RUN_STALE_S - 600, cwd="/")
        return json.loads(r.stdout.strip().splitlines()[-1]) if r.stdout.strip() else {"error": (r.stderr or "")[-300:]}
    except (subprocess.TimeoutExpired, ValueError, IndexError, OSError) as e:
        return {"error": f"{type(e).__name__}: {str(e)[:200]}"}


def merge(state, host, res, now):
    """fold one host's probe into state['binds'] (key host|pid@start); binds gone from the host are dropped"""
    binds = state.setdefault("binds", {})
    if res.get("error"):
        state.setdefault("errors", {})[host] = res["error"]
        return
    state.setdefault("errors", {}).pop(host, None)
    live = set()
    for b in res.get("binds") or []:
        k = f"{host}|{b['key']}"
        live.add(k)
        old = binds.get(k) or {}
        b["host"] = host
        if b.get("left_out"):                     # no finding and no check time: checked at once when the folder leaves the list
            binds[k] = b
            continue
        if b.get("findings") is None:             # skipped (already checked on this rt + plan): keep the last result
            for f in ("findings", "verdict", "rc", "checked_t", "rt"):
                if f in old:
                    b[f] = old[f]
        else:
            b["checked_t"], b["rt"] = now, res.get("rt")
        binds[k] = b
    for k in [k for k in binds if k.startswith(host + "|") and k not in live]:
        del binds[k]


def skip_set(state, host, now):
    """bind keys whose check is current: same plan sha and rt, checked < RECHECK_S ago"""
    out = set()
    for k, b in (state.get("binds") or {}).items():
        if b.get("host") == host and b.get("checked_t") and now - float(b["checked_t"]) < RECHECK_S:
            out.add(f"{b['key']}|{b.get('plan_sha')}|{b.get('rt')}")
    return out


def skip_paths(ap_dir):
    """-> ([folder], [rejected line]) of SKIPFILE.  Only absolute folders at least two levels below /srv or /dev/shm: a short prefix would switch
    the check off for a whole host"""
    good, bad = [], []
    try:
        lines = Path(ap_dir, SKIPFILE).read_text().splitlines()
    except FileNotFoundError:
        return good, bad
    except (OSError, ValueError) as e:
        return good, [f"{SKIPFILE} unreadable: {e}"[:200]]
    for ln in lines:
        f = ln.split("\t")[0].strip()
        if not f or f.startswith("#"):
            continue
        n = os.path.normpath(f)
        (good if re.match(r"^(/srv/[^/]+/claude/[^/]+/[^/]+|/dev/shm/[^/]+/[^/]+)", n) and not re.search(r"[*?]", n) else bad).append(n)
    return good, bad


def sweep(ap_dir, hosts, hub, rt=RT_DEFAULT, probe=probe_host, now=None):
    ap_dir = Path(ap_dir)
    p = ap_dir / STATE
    try:
        state = json.loads(p.read_text())
    except (OSError, ValueError):
        state = {}
    from concurrent.futures import ThreadPoolExecutor
    now = now or time.time()
    roots, state["skip_bad"] = skip_paths(ap_dir)
    state["skip_paths"] = roots
    kw = {"skip_paths": roots} if roots else {}
    with ThreadPoolExecutor(max_workers=max(1, len(hosts))) as ex:
        res = dict(zip(hosts, ex.map(lambda h: probe(h, hub, skip_set(state, h, now), rt, **kw), hosts)))
    for h, r in res.items():
        merge(state, h, r, now)
    state["swept_t"] = now
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=1))
    os.replace(tmp, p)
    return state


def posts(state, posted, lanes=()):
    """-> [(bind key, lane, line text)] for doomed binds not yet posted for this plan sha; marks them in posted {key: plan sha}"""
    out = []
    for k in [k for k in posted if k not in (state.get("binds") or {})]:
        del posted[k]
    for k, b in sorted((state.get("binds") or {}).items()):
        d = doomed(b)
        if not d or posted.get(k) == b.get("plan_sha"):
            continue
        lane = lane_of(b, lanes)
        rules = sorted({x.split()[1] for x in d})
        txt = (f"BIND-DOOMED {b['host']}:{b['pid']} {'+'.join(rules)} ({b.get('sub')} {round(float(b.get('age_s') or 0) / 3600, 1)} h in, plan "
               f"{b.get('plan')} sha {str(b.get('plan_sha'))[:12]}, tree {b.get('tree') or b.get('cwd')}): plan_gate_pre of rt {Path(str(b.get('rt') or '')).name} "
               f"refuses this plan, so the bind will die at the same check: " + " | ".join(x[:300] for x in d[:3])
               + f" -- cancel it and fix the plan; DOOMED-PLANS.tsv marks this plan sha so no lane composes on it")
        posted[k] = b.get("plan_sha")
        out.append((k, lane, txt))
    return out


def doomed_rows(state, old_text=""):
    """DOOMED-PLANS.tsv text: one row per (plan sha, rule), kept across sweeps"""
    head = "plan_sha256\tplan\trule\thost_pid\tfirst_seen\n"
    rows = {}
    for ln in (old_text or "").splitlines()[1:]:
        f = ln.split("\t")
        if len(f) >= 5:
            rows[(f[0], f[2])] = ln
    for b in (state.get("binds") or {}).values():
        for x in doomed(b):
            r = x.split()[1]
            rows.setdefault((b["plan_sha"], r), "\t".join([b["plan_sha"], b["plan"], r, f"{b['host']}:{b['pid']}",
                                                           time.strftime("%Y-%m-%d %H:%M")]))
    return head + "".join(v + "\n" for _, v in sorted(rows.items()))


HUB_AP_DIR = os.path.expanduser("~/coord/autopilot")
LOCK = os.path.expanduser("~/.local/state/bind_doom.sweep.lock")


def may_launch(ap_dir, env=None):
    """BIND-DOOM-STORM-1122: a sweep runs real ssh + checks on the whole fleet, so it starts only from the hub autopilot dir and never
    under pytest (the merge queue's autopilot tests ran step() with a temp AP_DIR: 64 concurrent fleet sweeps, epyc9 load 197).
    -> (ok, why)"""
    env = os.environ if env is None else env
    if env.get("PYTEST_CURRENT_TEST") or "pytest" in sys.modules:
        return False, "under pytest"
    if env.get("BIND_DOOM") == "off":
        return False, "BIND_DOOM=off"
    try:
        if Path(ap_dir).resolve() != Path(env.get("BIND_DOOM_AP_DIR") or HUB_AP_DIR).resolve():
            return False, f"not the hub autopilot dir ({ap_dir})"
    except OSError as e:
        return False, f"ap dir unreadable: {e}"
    return True, ""


def single_flight(path=LOCK):
    """-> an open, exclusively locked file (keep it open for the sweep), or None when another sweep holds the lock"""
    import fcntl
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    f = open(path, "a")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return f
    except OSError:
        f.close()
        return None


def _detach_popen(argv, **kw):
    """detach.Popen: its own systemd unit when this process is a service (whose cgroup is killed when it ends); a copied-out file uses Popen"""
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.append(here)
    try:
        import detach
    except ImportError:
        return subprocess.Popen(argv, **kw)
    return detach.Popen(argv, **kw)


def due(state, now, rt_now=None):
    """a sweep is due SWEEP_S after the last one, or at once when rt/current moved (a new pre-check landed)"""
    if not state.get("swept_t") or now - float(state["swept_t"]) >= SWEEP_S:
        return True
    return bool(rt_now and state.get("rt_seen") and state["rt_seen"] != rt_now)


def step(AP):
    """autopilot tick: post the last sweep's findings; start a detached sweep when due.  Never raises."""
    try:
        ap_dir = Path(AP.AP_DIR)
        p = ap_dir / STATE
        try:
            state = json.loads(p.read_text())
        except (OSError, ValueError):
            state = {}
        try:
            lanes = [ln.split("\t")[0] for ln in AP.read_coord("lanes/agent_ids.tsv").splitlines() if ln.strip()]
        except Exception:
            lanes = []
        pp = ap_dir / POSTED
        try:
            posted = json.loads(pp.read_text())
        except (OSError, ValueError):
            posted = {}
        new = posts(state, posted, lanes)
        for _k, lane, txt in new:
            AP.coord_append("lanes/COORD-REVIEW-QUEUE.md",
                            f"- {time.strftime('%Y-%m-%d %H:%M %Z')} NEEDS-ACTION [AUTOPILOT -> {lane or 'COORD'}, COORD] {txt}"[:2000])
            AP.log(f"BIND-DOOM {txt[:300]}")
        if new:
            tsv = ap_dir / DOOMED_TSV
            tsv.write_text(doomed_rows(state, tsv.read_text() if tsv.exists() else ""))
        left = sorted(f"{b.get('host')}:{b.get('pid')} ({b['left_out']})" for b in (state.get("binds") or {}).values() if b.get("left_out"))
        if left or state.get("skip_bad"):
            AP.log(f"BIND-DOOM left out by {SKIPFILE}: {', '.join(left[:8]) or 'no running bind'}" + (f" +{len(left) - 8}" if len(left) > 8 else "")
                   + (f"; NOT used: {'; '.join(state['skip_bad'][:4])}" if state.get("skip_bad") else ""))
        n_unc = sum(1 for b in (state.get("binds") or {}).values() if any("UNCHECKED" in x for x in b.get("findings") or []))
        now = time.time()
        rt_now = os.path.realpath(os.environ.get("OT_RT_CURRENT") or RT_DEFAULT)
        ok, why_not = may_launch(ap_dir)
        if due(state, now, rt_now) and not AP.DRY and ok:
            run = ap_dir / RUNFILE
            if not (run.exists() and now - run.stat().st_mtime < RUN_STALE_S):
                run.write_text(str(os.getpid()))
                hosts = [h for h in os.environ.get("OT_FLEET_HOSTS", "intel2,epyc7,epyc8,epyc9,epyc10,epyc13,epyc14,intel3").split(",") if h]
                _detach_popen([sys.executable, "-I", str(Path(__file__).resolve()), "sweep", str(ap_dir), ",".join(hosts), str(AP.HUB_NAME)],
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
                AP.log(f"BIND-DOOM sweep started ({len(hosts)} hosts, rt {Path(rt_now).name}; {len(state.get('binds') or {})} bind(s) known, "
                       f"{sum(1 for b in (state.get('binds') or {}).values() if doomed(b))} doomed, {n_unc} unchecked)")
        if new or posted:
            pp.write_text(json.dumps(posted))
    except Exception as e:
        AP.log(f"BIND-DOOM skipped: {type(e).__name__}: {e}")


def main(argv):
    if len(argv) >= 4 and argv[0] == "sweep":
        ap_dir, hosts, hub = argv[1], [h for h in argv[2].split(",") if h], argv[3]
        ok, why = may_launch(ap_dir)
        lk = single_flight() if ok else None
        if lk is None:                                   # not the hub dir, under pytest, or another sweep runs: nothing to do
            try:
                Path(ap_dir, RUNFILE).unlink()
            except OSError:
                pass
            return 0
        try:
            st = sweep(ap_dir, hosts, hub)
            st["rt_seen"] = os.path.realpath(os.environ.get("OT_RT_CURRENT") or RT_DEFAULT)
            Path(ap_dir, STATE).write_text(json.dumps(st, indent=1))
        finally:
            try:
                Path(ap_dir, RUNFILE).unlink()
            except OSError:
                pass
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

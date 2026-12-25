#!/usr/bin/env python3
"""form_replay: the blocking replay of a composed die-plan FORM (GATE-SPEEDUP, OWNER 11-29), in place of the per-form shell chains.

  preflight   (seconds) inputs, rt tools, yosys, the hold-pad cell stub: a missing tool stops here, not after the bind
  side by side, the first blocking failure stops the others:
      G0      check.py (die rules)
      PRE     plan_gate_pre.py check --tier block (generation / netlist / latency checks only)
      BIND    bind.py all --strict --all-gaps (whole die: the sealed output feeds the kits)
  LAT         lane_asbuilt_latency.py --pricing as-bound: every lane, no failure, nothing unobserved
  BOUND PRE   the checks that read the bound RTL (ROWSINK, MODULES, MACROGHOST, SEATMATCH, GENDRY ...), on this bind
  TOPOLOGY    only with --topology-types (publish_gate runs kit topology on every bound type)
  REPORT      the report-only PRE classes run beside and are never waited for by the verdict (REPLAY.json gets them later)

  python3 -I <rt>/tools/die_plan/form_replay.py --tree SEALED --rt RT --plan REL --asbuilt REL --base REL --out DIR
        [--remap-base REL] [--die-ctree V] [--native-reset-receipt F] [--topology-types T ...] [--bind-mem GB] [--jobs N]
DIR must be empty (a fresh dir per run).
Run it under ot-run with the bind's lease; the die env (OT_*) comes from the caller.  DIR/REPLAY.json verdict PASS | FAIL;
DIR/bind is the bind output to seal.  REPLAY.json records
the plan / as-built / base sha256, the tree manifest, the rt and the OT_* env it ran with; it says RUNNING until the verdict.  Sealing, replication, publish_gate and apply stay the lane's next steps."""
import argparse
import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


class Steps:
    """run steps as process groups; the first blocking failure kills the rest"""

    def __init__(self, out, cwd, env):
        self.out, self.cwd, self.env = Path(out), str(cwd), env
        self.procs, self.rec, self.lock = {}, {}, threading.Lock()
        self.aborted = None

    def run(self, name, cmd, ok=lambda rc: rc == 0, blocking=True):
        t0 = time.time()
        with open(self.out / f"{name}.log", "w") as lg:
            with self.lock:
                if self.aborted and blocking:
                    self.rec[name] = dict(verdict="SKIPPED", why=f"{self.aborted} failed first", seconds=0.0)
                    return False
                p = self.procs[name] = subprocess.Popen(cmd, cwd=self.cwd, env=self.env, stdout=lg, stderr=subprocess.STDOUT,
                                                        start_new_session=True)
            rc = p.wait()
        good = ok(rc)
        with self.lock:
            killed = self.aborted and blocking and not good
            self.rec[name] = dict(verdict="PASS" if good else "SKIPPED" if killed else "FAIL", rc=rc, seconds=round(time.time() - t0, 1),
                                  log=str(self.out / f"{name}.log"))
            self.procs.pop(name, None)
            if not good and blocking and not self.aborted:
                self.abort(name)
        return good

    def abort(self, why):
        """caller holds the lock: stop this replay's own running blocking steps (their process groups)"""
        self.aborted = why
        for n, p in self.procs.items():
            if n != "report" and p.poll() is None:
                try:
                    os.killpg(p.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass


def preflight(a, tree, env):
    """cheap checks before the long steps -> findings"""
    out = []
    stale = [n for n in ("REPLAY.json", "launch", "bind") if os.path.exists(os.path.join(a.out, n))]
    if stale:
        return [f"--out {a.out} already holds {', '.join(stale)}: use a fresh dir (an old tree copy or verdict is never reused)"]
    for rel in [a.plan, a.asbuilt, a.base] + ([a.remap_base] if a.remap_base else []):
        if not (tree / rel).is_file():
            out.append(f"input missing: {tree / rel}")
    dp = Path(a.rt) / "tools" / "die_plan"
    for f in ("check.py", "plan_gate_pre.py", "bind.py", "lane_asbuilt_latency.py", "kit_topology_dry.py"):
        if not (dp / f).is_file():
            out.append(f"rt tool missing: {dp / f}")
    y = env.get("OT_BIND_YOSYS")
    if y and not shutil.which(y, path=env.get("PATH")):
        out.append(f"OT_BIND_YOSYS {y} is not executable")
    elif not y and not shutil.which("yosys", path=env.get("PATH")) and not shutil.which("docker", path=env.get("PATH")):
        out.append("no yosys and no docker on this host")
    if not out:
        plan = json.loads((tree / a.plan).read_text())
        pads = '"hold_hb4"' in json.dumps(plan) or '"latch_except_hb4"' in json.dumps(plan)
        bv = dp / "bind_verify.py"
        if pads and bv.is_file() and "HB4xp67" not in bv.read_text(errors="replace"):
            out.append(f"the plan places HB4 hold pads and {bv} has no HB4xp67 stub: `bind.py all` verify would fail after the bind")
    return out


def replay(a, launcher=None):
    t_all = time.time()
    tree, out, rt = Path(a.tree).resolve(), Path(a.out).resolve(), Path(a.rt).resolve()
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    R = dict(schema="form-replay.v1", tree=str(tree), rt=str(rt), plan=a.plan, base=a.base, steps={}, why=[])

    def write():
        tmp = out / "REPLAY.json.tmp"
        tmp.write_text(json.dumps(R, indent=1) + "\n")
        os.replace(tmp, out / "REPLAY.json")

    def finish(S=None):
        if S:
            R["steps"].update(S.rec)
        R["verdict"] = "FAIL" if R["why"] else "PASS"
        R["seconds"] = round(time.time() - t_all, 1)
        write()
        print(f"FORM-REPLAY {R['verdict']} {R['seconds']} s {'; '.join(R['why'])[:600]} -> {out / 'REPLAY.json'}", flush=True)
        return R

    pf = preflight(a, tree, env)
    if pf:
        R["why"] += ["preflight: " + x for x in pf]
        if (out / "REPLAY.json").exists():                # never overwrite an earlier run's record
            R.update(verdict="FAIL", seconds=0.0)
            print(f"FORM-REPLAY FAIL {'; '.join(R['why'])}", flush=True)
            return R
        return finish()
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    man = tree / ".src-manifest.sha256"
    R.update(verdict="RUNNING", sha256={k: sha(tree / v) for k, v in (("plan", a.plan), ("asbuilt", a.asbuilt), ("base", a.base))},
             tree_manifest=man.read_text().strip() if man.is_file() else None,
             env={k: v for k, v in sorted(env.items()) if k.startswith("OT_")})
    write()
    L = out / "launch"
    launch = launcher or (lambda: subprocess.run(["bash", str(rt / "tools/autopilot/rt_launch_tree.sh"), str(tree), str(rt), str(L)]).returncode)
    if launch():
        R["why"].append("rt_launch_tree failed")
        return finish()
    env.update(OT_REPO_ROOT=str(L), OT_PLAN_ROOT=str((L / a.plan).parent), OT_RT_CURRENT=str(rt), OT_TOOLSTALE_RT=str(rt),
               OT_PLAN_GATE_BASELINE=str(L / a.base))
    env.setdefault("OT_PLAN_GATE_PRE", "off")            # PRE is its own step here
    drop = Path(str(tree / a.plan) + ".drop_list")
    if drop.is_file():
        env.setdefault("OT_COMPOSE_DROP_LIST", str(drop))
    S = Steps(out, L, env)
    T = "tools/die_plan/"
    py = [sys.executable, "-I", "-B"]
    plan, ab, base = str(L / a.plan), str(L / a.asbuilt), str(L / a.base)
    bind = out / "bind"
    import gate_policy as GP
    import plan_gate_pre as G

    pre = py + [T + "plan_gate_pre.py", "check", "--tree", str(L), "--plan", plan, "--asbuilt", ab, "--baseline-plan", base,
                "--tier", "block", "--json", str(out / "pre.json")]
    if a.remap_base:
        pre += ["--remap-base", str(L / a.remap_base)]
    report = py + [T + "plan_gate_pre.py", "check", "--tree", str(L), "--plan", plan, "--asbuilt", ab, "--baseline-plan", base,
                   "--tier", "report", "--json", str(out / "pre_report.json")]
    for c in G.CLASSES:
        if c not in GP.REPORT_ONLY:
            report += ["--skip", c]
    g0 = py + [T + "check.py", plan, "--quiet", "--out", str(out / "g0"), "--repo-root", str(L), "--band-base", base]
    if a.die_ctree:
        g0 += ["--die-ctree", a.die_ctree]
    if a.native_reset_receipt:
        g0 += ["--native-reset-receipt", a.native_reset_receipt]
    bcmd = py + [T + "bind.py", "all", plan, "--asbuilt", ab, "--out", str(bind), "--strict", "--all-gaps", "--mem", str(a.bind_mem)]
    rep = threading.Thread(target=S.run, args=("report", report), kwargs=dict(blocking=False), daemon=False)
    ths = [threading.Thread(target=S.run, args=(n, c)) for n, c in (("g0", g0), ("pre", pre), ("bind", bcmd))]
    rep.start()
    for t in ths:
        t.start()
    for t in ths:
        t.join()
    def passed(*names):                                  # a step with no record never ran: that is not a pass
        bad = [f"{n} {(S.rec.get(n) or {}).get('verdict', 'NOT-RUN')} ({(S.rec.get(n) or {}).get('log', '-')})"
               for n in names if (S.rec.get(n) or {}).get("verdict") != "PASS"]
        R["why"] += [x for x in bad if "SKIPPED" not in x] or bad
        return not bad

    if passed("g0", "pre", "bind"):
        lat = out / "latency.json"
        S.run("latency", py + [T + "lane_asbuilt_latency.py", str(bind), plan, "--asbuilt", ab, "--pricing", "as-bound", "--json", str(lat)])
        try:
            sm = json.loads(lat.read_text())["summary"]
        except (OSError, ValueError, KeyError):
            sm = {}
        R["latency"] = sm
        if os.environ.get("OT_LATENCY_STRICT") == "1" and not (sm.get("verdict") == "PASS" and sm.get("failed") == 0 and sm.get("unobserved") == 0 and (sm.get("passed") or 0) > 0):
            R["why"].append(f"latency check: {sm.get('verdict')} passed {sm.get('passed')} failed {sm.get('failed')} unobserved {sm.get('unobserved')}")
        passed("latency")
        import row_gate as RG
        S.run("bound_pre", [sys.executable, *RG.gendry_pre_cmd(L, str(L / a.plan), base, ab, bind, out / "bound_pre.json")[1:]]
              + ["--baseline-plan", base])
        passed("bound_pre")
    if not R["why"] and a.topology_types:
        top = py + [T + "kit_topology_dry.py", "run", "--plan", plan, "--bind-out", str(bind), "--asbuilt", ab, "--tree", str(tree),
                    "--work", str(out / "topology"), "--out", str(out / "topology.json"), "--jobs", str(a.jobs), "--types", *a.topology_types]
        S.run("topology", top)
        passed("topology")
        try:
            tj = json.loads((out / "topology.json").read_text())
            R["topology"] = {k: tj.get(k) for k in ("verdict", "n_types", "n_pass", "seconds")}
        except (OSError, ValueError):
            pass
    finish(S)                                            # the verdict is on disk before the report run is waited for
    rep.join()
    return finish(S)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tree", required=True)
    ap.add_argument("--rt", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--asbuilt", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--die-ctree")
    ap.add_argument("--native-reset-receipt")
    ap.add_argument("--topology-types", nargs="*")
    ap.add_argument("--remap-base")
    ap.add_argument("--out", required=True)
    ap.add_argument("--bind-mem", type=int, default=520)
    ap.add_argument("--jobs", type=int, default=min(32, os.cpu_count() or 8))
    return 0 if replay(ap.parse_args(argv))["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())

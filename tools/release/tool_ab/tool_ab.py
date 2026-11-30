#!/usr/bin/env python3
"""tool_ab: automatic tool on / off comparison, run BEFORE a flow-tool default is turned on (TOOL-AB, OWNER approved 11-29).

WHAT IT GATES.  Only a DEFAULT CHANGE that turns a tool on (checked by tools/release/probes/default_flip.py in the rt release
qualification).  It never gates a die plan, a kit, a row or a sign-off, and an opt-in knob needs nothing.

THE BAR is "no measured harm", NOT a win.  This agrees with the owner's ruling that a routed-win A/B is not required for a tool
with tests (COORD hub 506f8ff, OWNER 11-29 07:20): a tool that measures the same as off may be the default.  It runs EARLY STAGES
ONLY (post-place, CTS, GRT where reached); nothing is routed and no result here is a sign-off.

HOW.  suite.json fixes a small set of representative types per die (with the families a default has harmed) and the knobs.  For
each type there is one arm per distinct knob env (the base arm = current defaults is shared by all knobs): a kit_wave
private-spec probe kit (--goal grt, --probe-only, OT_PROBE_THROUGH=1 so a setup stop does not cut the measurement), same --rt,
same host.  measure re-reads both arms' databases with ONE measurement basis (measure.sh).  verdict compares at the LATEST stage
both arms reached (earlier stages are reported as notes); an arm that stops earlier than the other is harm.

VERDICT per knob: HARM (some metric on some type worse than the tolerances in suite.json, or the on arm fails where off does not),
INCOMPLETE (an arm missing / still running / infrastructure failure / arms ran different tool shas with different tool files, or
the knob changed no kit of any type), else NO-HARM.  Tolerances are chosen figures, not measured noise (suite.json noise.note).

USE (on a build host, from a checkout or an rt tree):
  tool_ab.py plan    [--knobs a,b] [--types x]                     the arm matrix, nothing run
  tool_ab.py launch  --run DIR --rt SHA [--knobs ..] [--types ..]   private-spec + detached run-item per arm (rerun = only missing)
  tool_ab.py status  --run DIR
  tool_ab.py measure --run DIR                                      measure every finished, unmeasured arm (ot-run on the kit host)
  tool_ab.py verdict --run DIR [--knobs ..] [--record]              --record writes verdicts/<knob>-<MMDD>.json (commit it and cite
                                                                    it as "tool_ab" in tools/release/flips/<id>.json)
A NEW tool is added to suite.json knobs with "on": {"OT_X": "1"}, "off": {} (base = off today) and its types.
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
SUITE = HERE / "suite.json"
VERDICTS = HERE / "verdicts"
RT_BASE = "/srv/opentallas-scratch2/claude/rt"
STAGES = ("place", "cts", "grt")
INFRA_RE = re.compile(r"NOT[- _]RUN|NOT COMPLETED|No space left|Connection (refused|timed out)|ssh:|MemoryError|oom-kill|DRAINING|KW_PLACE_LOST")


def load_suite(path=SUITE):
    return json.loads(Path(path).read_text())


def applies(knob, t, name=None):
    """a knob with "types" runs on those only; a type with "only" serves those knobs only (a fix knob's affected types)"""
    if t.get("only") and name not in t["only"]:
        return False
    return (not knob.get("dies") or t["die"] in knob["dies"]) and (not knob.get("types") or t["id"] in knob["types"])


def arm_name(env, owner):
    return "base" if not env else owner


def arms(suite, knobs=None, types=None):
    """-> ({arm_id: {type, die, item, host, env}}, {knob: [(type_id, on_arm, off_arm)]}); equal envs of one type share an arm"""
    names = list(knobs or suite["knobs"])
    bad = [k for k in names if k not in suite["knobs"]]
    if bad:
        raise SystemExit(f"unknown knob(s) {bad}; suite has {sorted(suite['knobs'])}")
    out, pairs = {}, {k: [] for k in names}
    for t in suite["types"]:
        if types and t["id"] not in types:
            continue
        seen = {}
        for k in names:
            kn = suite["knobs"][k]
            if not applies(kn, t, k):
                continue
            ids = []
            for side in ("on", "off"):
                env = kn.get(side) or {}
                key = json.dumps(env, sort_keys=True)
                if key not in seen:
                    seen[key] = f"{t['id']}__{arm_name(env, k if side == 'off' else k + '_on')}"
                    out[seen[key]] = dict(type=t["id"], die=t["die"], item=t["item"], host=t["host"], env=env, goal=kn.get("goal"), pin=bool(kn.get("pin")), spec_args=t.get("spec_args") or [])
                ids.append(seen[key])
            pairs[k].append((t["id"], ids[0], ids[1]))
    return out, pairs


# ---------------------------------------------------------------- launch / status

def read_json(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def spec_argv(rt_dir, a, aid, rt, goal, out):
    ab = ["--ab", "OT_PROBE_THROUGH=1"]
    for k, v in sorted(a["env"].items()):
        ab += ["--ab", f"{k}={v}"]
    return ["python3", "-I", f"{rt_dir}/tools/autopilot/kit_wave.py", "private-spec", a["die"], a["item"], *ab,
            "--why", f"TOOL-AB default comparison arm {aid} (measurement probe, early stages only)", "--lane", "TOOL-AB",
            "--rt", rt, *(a.get("spec_args") or []), *(["--pin-flow-refresh"] if a.get("pin") else []), "--goal", a.get("goal") or goal, "--probe-only", "--host", a["host"], "--out", str(out)]


def alive(pid):
    if not pid:
        return False
    try:
        return b"run-item" in Path(f"/proc/{int(pid)}/cmdline").read_bytes()
    except OSError:
        return False


def launch(run, suite, rt, knobs, types, rt_base=RT_BASE, dry=False, redo=False):
    """one launcher per run dir at a time (arms.json is rewritten whole: two launchers would drop each other's arms)"""
    if dry:
        return _launch(run, suite, rt, knobs, types, rt_base, dry, redo)
    run.mkdir(parents=True, exist_ok=True)
    with open(run / ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _launch(run, suite, rt, knobs, types, rt_base, dry, redo)


def _launch(run, suite, rt, knobs, types, rt_base, dry, redo):
    amap, _ = arms(suite, knobs, types)
    run.mkdir(parents=True, exist_ok=True)
    state = read_json(run / "arms.json") or {"rt": rt, "goal": suite.get("goal", "grt"), "arms": {}}
    if state["rt"] != rt:
        raise SystemExit(f"{run} holds arms of rt {state['rt']}; arms of one run use one rt (new --run for rt {rt})")
    rt_dir = f"{rt_base}/{rt[:12]}"
    env = {k: v for k, v in os.environ.items() if not k.startswith("OT_")}
    env.update(OT_LANE="TOOL-AB", OT_KPG_FULL="1", KW_RUNITEM_NO_UNIT="1")
    for aid, a in sorted(amap.items()):
        rec = state["arms"].get(aid) or {}
        if redo and rec and not alive(rec.get("pid")):      # --redo with --types / --knobs: dead arms start over, the old dir is kept
            if (run / aid).exists():
                (run / aid).rename(run / f"{aid}.redo-{int(time.time())}")
            (run / "metrics" / f"{aid}.json").unlink(missing_ok=True)
            state["arms"].pop(aid, None)
            rec = {}
        if alive(rec.get("pid")) or rec.get("pid") and (run / aid / "result.json").exists() and not rec.get("relaunch"):
            continue
        d = run / aid
        argv = spec_argv(rt_dir, a, aid, rt, state["goal"], d)
        if dry:
            print(aid, " ".join(shlex.quote(x) for x in argv))
            continue
        d.mkdir(exist_ok=True)
        if not (d / "spec.json").exists():
            time.sleep(1.1)                    # private-spec names the work dir by the second: two arms of one item never share it
            p = subprocess.run(argv, cwd="/", env=env, capture_output=True, text=True, timeout=900)
            (d / "private_spec.log").write_text(p.stdout + p.stderr)
            if not (d / "spec.json").exists():
                print(f"{aid}: private-spec FAILED rc {p.returncode}: {(p.stderr or p.stdout).strip().splitlines()[-1:]}")
                state["arms"][aid] = dict(a, error=f"private-spec rc {p.returncode}")
                continue
        with open(d / "run.log", "ab") as log:
            # a pinned arm (knob "pin": place goal only) is driven by its own rt: a knob newer than rt/current is judged by code that knows it
            driver = rt_dir if a.get("pin") else f"{rt_base}/current"
            q = subprocess.Popen(["python3", "-I", f"{driver}/tools/autopilot/kit_wave.py", "run-item", str(d / "spec.json")],
                                 cwd="/", env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        state["arms"][aid] = dict(a, pid=q.pid, launched=time.strftime("%m-%d %H:%M"))
        (run / "arms.json").write_text(json.dumps(state, indent=1))
        print(f"{aid}: run-item pid {q.pid} on {a['host']}")
    if not dry:
        (run / "arms.json").write_text(json.dumps(state, indent=1))
    return state


def kit_of(run, aid):
    """-> (host, kit dir) of an arm, from result.json "kit" else the spec"""
    res, sp = read_json(run / aid / "result.json") or {}, read_json(run / aid / "spec.json") or {}
    k = str(res.get("kit") or "")
    if ":" in k:
        return tuple(k.split(":", 1))
    if k.startswith("/"):
        return sp.get("gen_host"), k
    if not sp.get("work"):
        return None, None
    return res.get("ran_on") or sp.get("gen_host"), f"{sp['work']}/gen/{sp['item']}"


def arm_state(run, aid, rec):
    res = read_json(run / aid / "result.json") or {}
    if rec.get("error"):
        return "ERROR", rec["error"]
    if alive(rec.get("pid")):
        return "RUNNING", str(res.get("stage"))
    if not res or res.get("verdict") == "RUNNING":
        return "DEAD", f"run-item gone at stage {res.get('stage')}"
    return "DONE", f"{res.get('stage')} {res.get('verdict')} {str(res.get('tail') or '')[:160]}"


# ---------------------------------------------------------------- measure

def ssh(host, script, timeout=600, inp=None):
    argv = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20"]
    if host == "epyc13":
        argv += ["-o", f"UserKnownHostsFile={os.path.expanduser('~/.ssh/known_hosts.epyc13')}"]
    return subprocess.run(argv + [host, script], input=inp, capture_output=True, timeout=timeout)


def measure_one(run, aid, ot_run, mem=48, threads=4):
    host, kit = kit_of(run, aid)
    if not kit:
        return {"arm": aid, "error": "no kit"}
    q = shlex.quote
    if ssh(host, f"test -d {q(kit)}").returncode != 0:
        return {"arm": aid, "error": f"kit {host}:{kit} not there"}
    ssh(host, f"mkdir -p {q(kit)}/tool_ab")
    for f in ("measure.sh", "hops.py"):
        p = ssh(host, f"cat > {q(kit)}/tool_ab/{f}", inp=(HERE / f).read_bytes())
        if p.returncode:
            return {"arm": aid, "error": f"copy {f} to {host} failed"}
    p = subprocess.run([ot_run, "--mem", str(mem), "--threads", str(threads), "--hosts", host, "--dir", kit, "--", "bash", f"{kit}/tool_ab/measure.sh", kit],
                       capture_output=True, text=True)
    if p.returncode:
        return {"arm": aid, "error": f"measure rc {p.returncode}: {p.stderr.strip()[-300:]}"}
    p = ssh(host, f"python3 -I - {q(kit)}", inp=(HERE / "collect.py").read_bytes(), timeout=900)
    if p.returncode:
        return {"arm": aid, "error": f"collect rc {p.returncode}: {p.stderr.decode(errors='replace')[-300:]}"}
    return dict(json.loads(p.stdout), arm=aid, kit=f"{host}:{kit}")


def measure(run, ot_run):
    state = read_json(run / "arms.json") or {"arms": {}}
    (run / "metrics").mkdir(exist_ok=True)
    for aid, rec in sorted(state["arms"].items()):
        out = run / "metrics" / f"{aid}.json"
        st, why = arm_state(run, aid, rec)
        if out.exists() or st in ("RUNNING", "ERROR"):
            continue
        m = measure_one(run, aid, ot_run)
        res = read_json(run / aid / "result.json") or {}
        sp = read_json(run / aid / "spec.json") or {}
        m.update(env=rec.get("env"), run_state=st, run_tail=why, result_class=res.get("cls"), tools_sha=sp.get("tools_sha"))
        if m.get("error"):
            print(f"{aid}: {m['error']}")
            continue
        out.write_text(json.dumps(m, indent=1))
        print(f"{aid}: measured stages {sorted(m.get('stages') or {})}")


# ---------------------------------------------------------------- verdict

def worse(metric, on, off, noise):
    """-> how much worse (positive) the on value is when beyond tolerance, else None"""
    n = noise[metric]
    if metric.endswith(("wns_ps", "tns_ps")):          # slack: larger is better, anything above 0 counts as 0
        d = min(off, 0.0) - min(on, 0.0)
        ref = abs(min(off, 0.0))
    else:                                               # length / count: smaller is better
        d = on - off
        ref = abs(off)
    return d if d > max(n["abs"], n["rel"] * ref) else None


def compare_arms(on, off, noise, judge_stages=None):
    """one type: -> (status, [harm lines], [note lines])"""
    for m, side in ((on, "on"), (off, "off")):
        if m is None:
            return "INCOMPLETE", [], [f"{side} arm not measured"]
        if m.get("run_state") == "DEAD" or INFRA_RE.search(str(m.get("run_tail") or "")):
            return "INCOMPLETE", [], [f"{side} arm infrastructure: {m.get('run_state')} {m.get('run_tail')}"]
    if on.get("tool_files") and off.get("tool_files") and on.get("flow_shas") != off.get("flow_shas"):
        # confounded only when a file the stage flow refresh replaced (in either arm) ends up different
        names = set(on.get("refreshed") or []) | set(off.get("refreshed") or [])
        diff = sorted(f for f in names if on["tool_files"].get(f) != off["tool_files"].get(f))
        if diff:
            return "INCOMPLETE", [], [f"arms refreshed from different tool shas ({on.get('flow_shas')} / {off.get('flow_shas')}) and tool files differ: {diff[:6]}"]
    if on.get("kit_sig") and on.get("kit_sig") == off.get("kit_sig"):
        return "NO-EFFECT", [], ["the knob changed nothing in this kit"]
    so, sf = on.get("stages") or {}, off.get("stages") or {}
    common = [s for s in STAGES if s in so and s in sf]
    if so and not sf:                                    # the off arm builds nothing (a fix knob: the failure is the off side's)
        return "NO-HARM", [], [f"off arm reaches no stage ({off.get('run_tail')}), on arm reaches {sorted(so)}"]
    if not common:
        return "INCOMPLETE", [], [f"no common stage (on {sorted(so)}, off {sorted(sf)})"]
    reach = lambda m: max([STAGES.index(s) for s in m] or [-1])
    harm, notes = [], []
    if reach(so) < reach(sf):
        harm.append(f"on arm stops after {STAGES[reach(so)]}, off arm reaches {STAGES[reach(sf)]} ({on.get('run_tail')})")
    elif reach(so) > reach(sf):
        notes.append(f"off arm stops after {STAGES[reach(sf)]}, on arm reaches {STAGES[reach(so)]}")
    allowed = [s for s in common if not judge_stages or s in judge_stages]
    if not allowed:
        if harm:
            return "HARM", harm, notes
        return "INCOMPLETE", [], notes + [f"judged stage(s) {judge_stages} not reached by both arms"]
    judged = allowed[-1]
    compared = 0
    for s in common:
        for k in sorted(set(so[s]) & set(sf[s]) & set(noise)):
            a, b = so[s][k], sf[s][k]
            if a is None or b is None:
                continue
            compared += s == judged
            d = worse(k, a, b, noise)
            line = f"{s} {k}: on {a:g} off {b:g}"
            if s == judged:
                if d is not None:
                    harm.append(f"{line} (worse by {d:g})")
                elif worse(k, b, a, noise) is not None:
                    notes.append(line + " (better)")
            elif d is not None:
                notes.append(line + " (worse at an earlier stage, not judged)")
        # a metric the off arm has and the on arm lost at the judged stage is a failed measurement, not a pass
        lost = sorted(k for k in set(sf[s]) & set(noise) if sf[s][k] is not None and so[s].get(k) is None) if s == judged else []
        if lost:
            notes.append(f"{s}: on arm has no {lost}")
            if not harm:
                return "INCOMPLETE", [], notes
    if harm:
        return "HARM", harm, notes
    if not compared:
        return "INCOMPLETE", [], notes + ["no comparable metric at the judged stage"]
    return "NO-HARM", [], notes


def verdict(run, suite, knobs=None, types=None):
    state = read_json(run / "arms.json") or {"arms": {}}
    names = list(knobs or suite["knobs"])
    _, pairs = arms(suite, names, types)
    metrics = {p.stem: read_json(p) for p in (run / "metrics").glob("*.json")}
    out = {}
    for k in names:
        rows = {}
        for tid, on, off in pairs[k]:
            st, harm, notes = compare_arms(metrics.get(on), metrics.get(off), suite["noise"], suite["knobs"][k].get("judge_stages"))
            rows[tid] = {"status": st, "harm": harm, "notes": notes, "on_arm": on, "off_arm": off,
                         "kits": [(metrics.get(x) or {}).get("kit") for x in (on, off)]}
        got = {r["status"] for r in rows.values()}
        full = {t["id"] for t in suite["types"] if applies(suite["knobs"][k], t, k)}
        if "HARM" in got:
            status = "HARM"
        elif "INCOMPLETE" in got or set(rows) != full or "NO-HARM" not in got:
            status = "INCOMPLETE"
        else:
            status = "NO-HARM"
        out[k] = {"schema": "opentallas.tool_ab_verdict.v1", "knob": suite["knobs"][k]["default_env"], "suite_knob": k, "status": status,
                  "on": suite["knobs"][k].get("on"), "off": suite["knobs"][k].get("off"), "rt": state.get("rt"), "run": str(run),
                  "suite_sha256": hashlib.sha256(json.dumps(suite, sort_keys=True).encode()).hexdigest()[:16],
                  "noise": suite["noise"], "types": rows}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("plan", "launch", "status", "measure", "verdict"))
    ap.add_argument("--run", type=Path)
    ap.add_argument("--rt", help="rt sha12 both arms run on")
    ap.add_argument("--knobs")
    ap.add_argument("--types")
    ap.add_argument("--suite", type=Path, default=SUITE)
    ap.add_argument("--rt-base", default=RT_BASE)
    ap.add_argument("--ot-run", default=os.path.expanduser("~/.local/bin/ot-run"))
    ap.add_argument("--record", action="store_true")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--redo", action="store_true", help="launch: restart the finished / failed arms of --types / --knobs")
    a = ap.parse_args(argv)
    suite = load_suite(a.suite)
    knobs = a.knobs.split(",") if a.knobs else None
    types = a.types.split(",") if a.types else None
    if a.cmd == "plan":
        amap, pairs = arms(suite, knobs, types)
        for aid, r in sorted(amap.items()):
            print(f"{aid:40s} {r['die']:13s} {r['item']:45s} {r['host']:7s} {r['env']}")
        print(f"{len(amap)} arms, {len(pairs)} knobs")
        return 0
    if not a.run:
        ap.error("--run is required")
    if a.cmd == "launch":
        if not a.rt:
            ap.error("--rt is required")
        launch(a.run, suite, a.rt, knobs, types, a.rt_base, a.dry, a.redo)
    elif a.cmd == "status":
        for aid, rec in sorted((read_json(a.run / "arms.json") or {"arms": {}})["arms"].items()):
            print(aid, *arm_state(a.run, aid, rec), "measured" if (a.run / "metrics" / f"{aid}.json").exists() else "")
    elif a.cmd == "measure":
        measure(a.run, a.ot_run)
    else:
        v = verdict(a.run, suite, knobs, types)
        for k, r in v.items():
            print(f"{r['status']:10s} {k} ({r['knob']})")
            for t, row in r["types"].items():
                print(f"   {row['status']:10s} {t}: {'; '.join(row['harm'] or row['notes'])[:400]}")
        (a.run / "verdict.json").write_text(json.dumps(v, indent=1))
        if a.record:
            VERDICTS.mkdir(exist_ok=True)
            for k, r in v.items():
                f = VERDICTS / f"{k}-{time.strftime('%m%d')}.json"
                f.write_text(json.dumps(r, indent=1) + "\n")
                print("wrote", f)
    return 0


if __name__ == "__main__":
    sys.exit(main())

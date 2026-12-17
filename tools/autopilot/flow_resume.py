#!/usr/bin/env python3
"""flow_resume (FLOW-RESUME 12-06): resume a dead kit flow from its last good stage instead of building it again.

OWNER 12-06: "bind false failures, a missing signoff_profile.py, cached failure replays, frozen tool copies and sparse worktrees - these sign
off flows should be resumed from the failure point, rather than doing again from scratch".

The pieces already in the tree do the physical work; this module is the one place that decides and records:
  flow_fail.classify          did the tool / the fleet fail (resume) or the design (no resume)
  kit_resume.checkpoint       which build steps of K/run are complete and passed (synth floorplan place cts grt)
  kit_resume.route_checkpoint is the detail route complete (5_2_route.odb): then it is reused, never routed again
  kit_resume auto             run_kit.sh's own in-place restart from the newest valid step (K/.resume_from caps it: --resume-from)
  signoff_chain --signoff-only  a new sign-off record + gates + routed LEC on the existing final database, no runner

  inspect KIT                       the state of a kit: last good stage, the stage a resume starts from, sign-off records, FAIL marks
  classify [--rc N] [LOG ...]       tool / infra / design of a log (stdin when no file)
  plan KIT [--goal G] [--rc N] [--log F ...] [--from STAGE]
                                    what a controller does now: resume (from which stage, with which fix, which mode) or nothing, and why
  prepare KIT [--goal G] [--rc N] [--log F ...] [--from STAGE] [--why TEXT]
                                    apply the plan to the kit, WITHOUT starting anything: heal the tool bundle, move the FAIL_* marks of the dead
                                    attempt to K/fail_prev/<time>/ (kept, never deleted), write K/.resume_from, add one line to K/flow_resume.jsonl
                                    (the ledger).  Exit 0 = ready to launch (prints the runner / chain command), 3 = no resume (design verdict,
                                    cancel, unknown cause, or the retry budget of this cause is spent), 15 = a tool is missing and cannot be healed.
  ledger KIT                        the kit's resume ledger

Stages, in order: synth floorplan place cts grt route finish signoff.  Nothing here deletes a stage database, a log, a FAIL mark or a sign-off
record, and nothing here starts a heavy job: the caller launches the printed command through ot-run.  Stdlib only; runs on the hub (import) and on
a fleet host (python3 -I flow_resume.py ...) next to kit_resume.py and flow_fail.py."""
import argparse
import glob
import json
import os
import re
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flow_fail as FF  # noqa: E402
import kit_resume as KR  # noqa: E402

STAGES = ("synth", "floorplan", "place", "cts", "grt", "route", "finish", "signoff")
SIDX = {s: i for i, s in enumerate(STAGES)}
LEDGER = "flow_resume.jsonl"
FAIL_PREV = "fail_prev"
MAX_AUTO = 2                 # automatic resumes of ONE cause (class + start stage) per kit; then a person / a lane looks
MAX_AUTO_KIT = 6             # automatic resumes per kit over all causes
MEM_GROW = 1.5               # a kill (rc 137 / make Error 247) resumes with this much more memory, capped by the caller
SIGNOFF_GOALS = ("route", "finish", "auto")
KILL_CLASSES = ("mem-kill", "rc-kill", "stopped", "rc-term", "infra-cancel")
DRT_NONCONV_ITER, DRT_NONCONV_VIOL = 8, 500     # a detail route killed at or after this iteration with this many violations left was not converging
DRT_ITER_RE = re.compile(r"\[INFO DRT-0195\] Start (\d+)(?:st|nd|rd|th) optimization iteration")
DRT_VIOL_RE = re.compile(r"Completing \d+% with (\d+) violations")


def route_progress(K, base=None):
    """where a detail route that did not finish stood: {iter, violations} from the newest route log (5_2_route.log, else run_route.log /
    run_finish.log), or {} when no route ran.  FLOW-RESUME 12-06 (epyc9 LEAF-FTSTRIP A2R t60: FAIL_route 'make exit 137', DRT iteration 18 with
    12,273 violations: the kill was the stop of a route that did not converge, not a memory kill): a kill of such a route is not resumed
    automatically, the route would only be run into the same state again."""
    cands = glob.glob(os.path.join(K, "run", "logs", "asap7", "*", "base", "5_2_route*.log")) + [os.path.join(K, n) for n in ("run_route.log", "run_finish.log")]
    cands = [p for p in cands if os.path.isfile(p)]
    for p in sorted(cands, key=os.path.getmtime, reverse=True):
        try:
            with open(p, "rb") as f:
                f.seek(max(0, os.path.getsize(p) - 400000))
                txt = f.read().decode("utf-8", "replace")
        except OSError:
            continue
        it, vi = DRT_ITER_RE.findall(txt), DRT_VIOL_RE.findall(txt)
        if it or vi:
            return {"iter": int(it[-1]) if it else None, "violations": int(vi[-1]) if vi else None, "log": p}
    return {}


def _first_line(p, n=300):
    try:
        with open(p, errors="replace") as f:
            return f.readline().strip()[:n]
    except OSError:
        return ""


def kit_state(K):
    """-> {exists, base, built: last good build step, routed, final, last_good, next, signoff: [{path, verdict, t}], fail_marks: {name: first line},
    steps: {step: why not complete}}.  last_good / next use STAGES; next is the stage a resume starts from ('' when the kit is signed off)"""
    K = os.path.abspath(K)
    out = {"kit": K, "exists": os.path.isfile(os.path.join(K, "config.mk")), "base": None, "built": None, "routed": False, "final": False,
           "last_good": None, "next": "synth", "signoff": [], "fail_marks": {}, "steps": {}}
    if not out["exists"]:
        return out
    ck = KR.checkpoint(K)
    out["base"], out["built"] = ck.get("base"), ck.get("upto")
    out["steps"] = {s: v.get("why") for s, v in (ck.get("steps") or {}).items() if v.get("why")}
    if ck.get("why"):
        out["steps"]["run"] = ck["why"]
    rt = KR.route_checkpoint(K, ck)
    out["routed"] = bool(rt.get("ok"))
    if not out["routed"] and rt.get("why") and out["built"] == "grt":
        out["steps"]["route"] = rt["why"]
    if ck.get("base"):
        B = os.path.join(K, ck["base"])
        fo, fs = os.path.join(B, "6_final.odb"), os.path.join(B, "6_final.spef")
        try:
            ok = os.path.getsize(fo) > 0 and os.path.getsize(fs) > 0
            # a final database older than the route it should hold is a leftover of an earlier route
            ro = os.path.join(B, KR.ROUTE_OUT)
            if ok and os.path.isfile(ro) and os.path.getmtime(fo) + 1 < os.path.getmtime(ro):
                ok = False
                out["steps"]["finish"] = "6_final.odb is older than 5_2_route.odb"
            out["final"] = ok
        except OSError:
            out["final"] = False
    if out["built"] == "grt" and not out["routed"]:
        out["drt"] = route_progress(K)
    for p in sorted(glob.glob(os.path.join(K, "signoff*", "signoff.json")), key=os.path.getmtime):
        try:
            with open(p) as f:
                v = json.load(f).get("verdict")
        except (OSError, ValueError):
            v = "UNREADABLE"
        out["signoff"].append({"path": p, "verdict": v, "t": os.path.getmtime(p)})
    for p in sorted(glob.glob(os.path.join(K, "FAIL_*"))):
        if os.path.isfile(p):
            out["fail_marks"][os.path.basename(p)] = _first_line(p)
    signed = bool(out["signoff"]) and out["signoff"][-1]["verdict"] == "SIGNED"
    if out["final"]:
        out["last_good"], out["next"] = "finish", ("" if signed else "signoff")
    elif out["routed"]:
        out["last_good"], out["next"] = "route", "finish"
    elif out["built"]:
        out["last_good"] = out["built"]
        out["next"] = STAGES[SIDX[out["built"]] + 1]
    return out


def ledger(K):
    out = []
    try:
        with open(os.path.join(K, LEDGER)) as f:
            for ln in f:
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    pass
    except OSError:
        pass
    return out


def budget(K, cls, start):
    """(used for this cause, used for the kit) automatic resumes recorded in the ledger"""
    led = [r for r in ledger(K) if r.get("action") == "resume" and r.get("auto")]
    return sum(1 for r in led if r.get("cls") == cls and r.get("from") == start), len(led)


def plan(K, goal="route", text="", rc=None, start=None, auto=True, mem=None):
    """the decision for a dead attempt of kit K.  text = its log tail / reason (the kit's FAIL marks are added); rc its exit code.
    start = an explicit --resume-from stage (a person's or a lane's order: it overrides the design / unknown refusal, not the budget of an
    automatic controller).  -> {action: resume|none, why, origin, cls, fix, from, mode: runner|signoff-only, reuse: [...], mem_gb?, state}"""
    st = kit_state(K)
    marks = "\n".join(f"{k} {v}" for k, v in st["fail_marks"].items())
    v = FF.classify((text or "") + ("\n" + marks if marks else ""), rc)
    d = {"action": "none", "origin": v.origin, "cls": v.cls, "fix": v.fix, "line": v.line, "from": None, "mode": None, "reuse": [], "state": st,
         "goal": goal, "auto": bool(auto)}
    if not st["exists"]:
        d["why"] = "no kit (config.mk missing)"
        return d
    if start is None and not v.resume:
        d["why"] = {"design": "the attempt ended on a design verdict: a resume would repeat it (fix the design, then --resume-from STAGE)",
                    "cancel": "the attempt was stopped on purpose", "unknown": "the cause is not classified: look at the log, then --resume-from STAGE"}[v.origin]
        return d
    if start is None and auto and not v.auto:
        d["why"] = f"{v.cls}: the fix ({v.fix}) needs a person or a lane first; then --resume-from STAGE (every stage database is kept)"
        return d
    nxt = st["next"]
    if nxt == "":
        d["why"] = "the kit is signed off"
        return d
    drt = st.get("drt") or {}
    if (start is None and auto and v.cls in KILL_CLASSES and nxt == "route" and (drt.get("iter") or 0) >= DRT_NONCONV_ITER
            and (drt.get("violations") or 0) >= DRT_NONCONV_VIOL):
        d["why"] = (f"{v.cls} in the detail route at iteration {drt['iter']} with {drt['violations']} violations: the route was not converging, so the kill "
                    "is read as its stop (a design result), not as a fleet failure; no automatic resume (--resume-from route routes again on the kept GRT database)")
        d["origin"] = "design"
        return d
    signoff_goal = goal in SIGNOFF_GOALS
    if start in ("signoff", "finish") and SIDX[start] > SIDX[nxt]:
        d["why"] = f"--resume-from {start}: the kit only reaches {st['last_good'] or 'nothing'} ({'; '.join(f'{k}: {w}' for k, w in st['steps'].items())[:300]})"
        return d
    if start and start in SIDX and SIDX[start] < SIDX[nxt]:
        nxt = start                                   # redo from an earlier stage than the newest valid one
    if not signoff_goal and SIDX[nxt] > SIDX.get(goal, 0):
        d["why"] = f"goal {goal} is already reached (last good stage {st['last_good']})"
        return d
    if auto and start is None:
        used, used_kit = budget(K, v.cls, nxt)
        if used >= MAX_AUTO or used_kit >= MAX_AUTO_KIT:
            d["why"] = (f"automatic resume budget spent ({used} of {MAX_AUTO} for {v.cls} from {nxt}, {used_kit} of {MAX_AUTO_KIT} for the kit): "
                        "the same cause keeps coming back; a lane looks, then --resume-from STAGE")
            return d
    d.update(action="resume", mode="signoff-only" if nxt == "signoff" else "runner")
    d["from"] = nxt
    d["reuse"] = [s for s in STAGES[:SIDX[nxt]] if s not in ("signoff",)]
    if v.fix == "grow-mem" and mem:
        d["mem_gb"] = int(round(float(mem) * MEM_GROW))
    d["why"] = (f"{v.origin} failure ({v.cls}{': ' + v.line[:160] if v.line else ''}): resume from {nxt}, reusing {', '.join(d['reuse']) or 'nothing'}"
                if start is None else f"--resume-from {start}: start at {nxt}, reusing {', '.join(d['reuse']) or 'nothing'}")
    return d


def archive_marks(K, now=None):
    """move the FAIL_* marks of the dead attempt to K/fail_prev/<time>/ (the next run writes its own; the old ones stay readable) -> [names]"""
    names = sorted(os.path.basename(p) for p in glob.glob(os.path.join(K, "FAIL_*")) if os.path.isfile(p))
    if not names:
        return []
    d = os.path.join(K, FAIL_PREV, time.strftime("%Y%m%d_%H%M%S", time.gmtime(now or time.time())))
    os.makedirs(d, exist_ok=True)
    for n in names:
        os.replace(os.path.join(K, n), os.path.join(d, n))
    return names


def refresh_kit_resume(K):
    """the kit's own kit_resume.py is the one run_kit.sh calls: give it this runtime's copy when it cannot reuse a route / cap the start yet"""
    src = os.path.join(os.path.dirname(os.path.abspath(KR.__file__)), "kit_resume.py")
    dst = os.path.join(K, "kit_resume.py")
    try:
        new = open(src, "rb").read()
        old = open(dst, "rb").read() if os.path.isfile(dst) else b""
        if old == new or b"ROUTE_DONE_STEP" in old and b'"toolcheck"' in old:
            return False
        tmp = dst + f".{os.getpid()}"
        with open(tmp, "wb") as f:
            f.write(new)
        os.replace(tmp, dst)
        return True
    except OSError:
        return False


def rebind_runtime(K, now=None):
    """a run is bound to the rt snapshot of its first stage (K/.rt_pin_run.json, RUN-BIND): every later stage refreshes the kit's flow files from
    THAT snapshot.  A resume after a TOOL failure must run the repaired tools (real kit 12-06: the chain put the bound rt 4fb72326cb01's
    kit_resume.py back over the current one), so the stamp is re-pointed at rt/current (the old one is kept as .rt_pin_run.json.prev_<time>).  An infra failure keeps the run's snapshot.  -> the sha12 the run was bound to, or None"""
    p = os.path.join(K, KR.RUN_BIND_FILE)
    try:
        with open(p) as f:
            b = json.load(f)
        old = str(b.get("sha12") or "?")
    except (OSError, ValueError, AttributeError):
        return None
    root = os.environ.get("OT_RT_ROOT") or KR.RT_ROOT
    cur = os.path.basename(os.path.realpath(os.path.join(root, "current")))
    if not re.fullmatch(r"[0-9a-f]{12}", cur) or cur == old or not os.path.isdir(os.path.join(root, cur, "tools", "die_plan")):
        return None                                   # no visible current snapshot (a sealed job), or already bound to it
    stamp = time.strftime("%Y%m%d_%H%M%S", time.gmtime(now or time.time()))
    try:
        shutil.copyfile(p, p + ".prev_" + stamp)
        b.update(sha12=cur, sha=cur, rt="rt/" + cur, dir=os.path.join(root, cur), rebound_from=old, rebound_by="flow_resume " + stamp)
        tmp = p + f".{os.getpid()}"
        with open(tmp, "w") as f:
            json.dump(b, f, indent=1)
        os.replace(tmp, p)
    except OSError:
        return None
    return old


def prepare(K, goal="route", text="", rc=None, start=None, auto=True, mem=None, why="", now=None, *, expected_from=None):
    """plan + apply to the kit (no launch).  -> (rc, record): 0 ready, 3 no resume, 15 a tool is missing"""
    K = os.path.abspath(K)
    d = plan(K, goal, text, rc, start, auto, mem)
    # Check the fresh plan before any kit write. A checkpoint can disappear during the scheduler hold lookup.
    if expected_from is not None and d.get("from") != expected_from:
        return 3, dict(d, action="none", why=f"resume stage changed from {expected_from} to {d.get('from')}, recheck the kit")
    rec = {"t": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime(now or time.time())), "action": d["action"], "origin": d["origin"], "cls": d["cls"],
           "fix": d["fix"], "from": d["from"], "mode": d["mode"], "reuse": d["reuse"], "goal": goal, "auto": bool(auto and start is None), "rc": rc,
           "line": d["line"][:200], "why": (why + "; " if why else "") + d.get("why", ""), "host": os.uname().nodename}
    if d["action"] != "resume":
        _append(K, rec)
        return 3, dict(d, record=rec)
    tc = KR.toolcheck(K)
    rec["healed"] = [n for n, _ in tc["healed"]]
    if tc["missing"]:
        rec.update(action="none", why=rec["why"] + f"; {KR.TOOLS_MISSING} {' '.join(tc['missing'])} (not in the run's rt snapshot)")
        _append(K, rec)
        return 15, dict(d, action="none", record=rec)
    if d["origin"] == "tool" or start:
        rec["rt_rebind_from"] = rebind_runtime(K, now)
    rec["kit_resume_refreshed"] = refresh_kit_resume(K)
    rec["marks_archived"] = archive_marks(K, now)
    cap = os.path.join(K, KR.RESUME_FROM_FILE)
    if d["from"] in KR.IDX and d["from"] != "synth" and (start or d["from"] == "route" and not d["state"]["routed"]):
        with open(cap, "w") as f:
            f.write(d["from"] + "\n")
        rec["resume_from_file"] = d["from"]
    elif os.path.exists(cap):
        os.replace(cap, cap + ".used")                # an old order is not a standing order
    if d.get("mem_gb"):
        rec["mem_gb"] = d["mem_gb"]
    _append(K, rec)
    return 0, dict(d, record=rec)


def _append(K, rec):
    try:
        with open(os.path.join(K, LEDGER), "a") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
    except OSError:
        pass


def command(K, d, runner=None, mem=48, threads=8):
    """the command a controller launches through ot-run for a prepared plan"""
    K = os.path.abspath(K)
    if runner is None:
        # FLOW-RESUME crash (epyc13 S81-SVC-DSDV-LANE/widen1_rs__t3, 2026-12-14): a hand-built / lane kit carries its own
        # run_kit.sh inside the kit dir itself; os.path.dirname(K) is the LANE dir one level up and has none there, so
        # bash was pointed at a script that was never generated ("No such file or directory").  Prefer the kit's own
        # runner; fall back to the parent dir only for the kit-wave / private-spec layout (gen_phys.py --out W/gen
        # writes ONE shared W/gen/run_kit.sh beside several W/gen/<type> kit dirs: kit.parent, not the kit itself).
        runner = os.path.join(K, "run_kit.sh")
        if not os.path.isfile(runner):
            parent_runner = os.path.join(os.path.dirname(K), "run_kit.sh")
            if os.path.isfile(parent_runner):
                runner = parent_runner
    goal = d["goal"] if d["goal"] != "auto" else "route"
    mem = d.get("mem_gb") or mem
    if d["mode"] == "signoff-only":
        chain = os.path.join(os.path.dirname(os.path.abspath(__file__)), "signoff_chain.py")
        return ["python3", "-I", chain, "--signoff-only", runner, K, goal, str(mem), str(threads)]
    return ["bash", runner, K, goal, str(mem), str(threads)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("inspect").add_argument("kit")
    c = sub.add_parser("classify")
    c.add_argument("--rc", type=int)
    c.add_argument("log", nargs="*")
    for name in ("plan", "prepare"):
        p = sub.add_parser(name)
        p.add_argument("kit")
        p.add_argument("--goal", default="route")
        p.add_argument("--rc", type=int)
        p.add_argument("--log", action="append", default=[])
        p.add_argument("--from", dest="start", choices=STAGES[1:] + ("auto",), help="resume from this stage whatever the cause (auto = the newest valid one)")
        p.add_argument("--manual", action="store_true", help="a person / lane decided: no automatic-retry budget, non-auto fixes are done")
        p.add_argument("--mem", type=int)
        p.add_argument("--threads", type=int, default=8)
        p.add_argument("--runner")
        p.add_argument("--why", default="")
    sub.add_parser("ledger").add_argument("kit")
    a = ap.parse_args(argv)
    if a.cmd == "inspect":
        print("FLOW_RESUME_STATE " + json.dumps(kit_state(a.kit)))
        return 0
    if a.cmd == "classify":
        txt = "".join(open(f, errors="replace").read()[-400000:] for f in a.log) if a.log else sys.stdin.read()
        v = FF.classify(txt, a.rc)
        print("FLOW_FAIL " + json.dumps(dict(v._asdict(), stage=FF.stage_of(v.line or txt))))
        return 0
    if a.cmd == "ledger":
        for r in ledger(a.kit):
            print(json.dumps(r, sort_keys=True))
        return 0
    txt = ""
    for f in a.log:
        try:
            txt += open(f, errors="replace").read()[-400000:] + "\n"
        except OSError:
            pass
    start = None if a.start in (None, "auto") else a.start
    auto = not (a.manual or a.start)
    if a.cmd == "plan":
        d = plan(a.kit, a.goal, txt, a.rc, start, auto, a.mem)
        if a.start == "auto" and d["action"] != "resume" and d["state"]["exists"] and d["state"]["next"]:
            d = plan(a.kit, a.goal, txt, a.rc, d["state"]["next"], False, a.mem)
        print("FLOW_RESUME_PLAN " + json.dumps(d))
        return 0 if d["action"] == "resume" else 3
    if a.start == "auto":
        start = kit_state(a.kit)["next"] or None
    rc, d = prepare(a.kit, a.goal, txt, a.rc, start, auto, a.mem, a.why)
    print("FLOW_RESUME_PREPARED " + json.dumps({k: v for k, v in d.items() if k != "state"}))
    if rc == 0:
        print("FLOW_RESUME_CMD " + json.dumps(command(a.kit, d, a.runner, a.mem or 48, a.threads)))
    return rc


if __name__ == "__main__":
    sys.exit(main())

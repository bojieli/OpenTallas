#!/usr/bin/env python3
"""drc_abort.py -- PHYSLOOP adapter for class DRC-ROUTER-ABORT (detailed router error, no DRC verdict).

  apply --request phys_request.json --out DIR [--rung auto|control|router|keepout|generator] [--db DB] [--clip-um N] [--run]
      writes DIR/phys_response.json (and with --run executes the arm on a copy of the GRT DB; call it under ot-run).
  outcome --log LOG [--drc drc.rpt]       one JSON line: ABORT (code, net, box) | CLEAN | RESIDUAL | MASS | RUNNING
  ladder  --state DIR/state.json --log LOG    next rung after an outcome (re-classify loop)

Ladder (INTERFACE.md): 1 keepout  = local, add-only routing blockage on the abort layer around the routeBox (private DB copy)
                       2 router   = lane TOOL-DRT0255's patch 80 (image asap7lock-ot6, OT_DRT_TOP_WRONGWAY=1)
                       3 generator= the cause is a plan/view rule (the owner lane's rows): REFUSED NEEDS-PLAN-ROW
'control' re-runs the unchanged DB.  --clip-um N uses a hard clip of N um around the routeBox (minutes instead of hours);
a clip result is a pre-screen only, the full-DB arm is the verdict.  Every result is a report, nothing is gated or counted.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))

IMAGE = {"control": "openroad/orfs:asap7lock", "keepout": "openroad/orfs:asap7lock", "router": "openroad/orfs:asap7lock-ot6"}
ENV = {"router": {"OT_DRT_TOP_WRONGWAY": "1"}}
RUNGS = ("keepout", "router", "generator")
RESIDUAL_MAX, MASS_MIN = 50, 1000
ABORT_RX = re.compile(r"\[ERROR (DRT-\d+)\]\s*(.*)")
NET_RX = re.compile(r"of net (\S+) in worker")
BOX_RX = re.compile(r"routeBox \(\s*(-?\d+)\s+(-?\d+)\s*\)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)")
APS_RX = re.compile(r"\(\s*\d+\s+\d+\s+(\d+)\s*\) \(Idx\) / \(\s*(-?\d+)\s+(-?\d+)\s*\) \(coords\)")
COUNT_RX = re.compile(r"(?:Completing \d+% with|DRT-0199\]\s+Number of violations =|^\[INFO DRT-0199\]  Number of violations =)\s*(\d+)")


def parse_abort(text):
    """Last DRT error of a drt log -> dict(code, net, box_dbu, src_ap) or None."""
    last = None
    for m in ABORT_RX.finditer(text):
        last = m
    if last is None:
        return None
    res = {"code": last.group(1), "message": last.group(2).strip()[:300], "net": "", "box_dbu": [], "src_ap": []}
    n = NET_RX.search(res["message"])
    b = BOX_RX.search(res["message"])
    if n:
        res["net"] = n.group(1)
    if b:
        res["box_dbu"] = [int(v) for v in b.groups()]
    ap = APS_RX.findall(text[: last.start()])
    if ap:
        res["src_ap"] = [int(v) for v in ap[-1]]  # maze z index (0 = lowest routing layer: 7 = M8 on asap7), x, y
    return res


def outcome(text, drc_text=None):
    a = parse_abort(text)
    if a:
        return dict(a, outcome="ABORT")
    done = re.search(r"DRCABORT \d+s DRT violations (\d+)", text) or re.search(r"DRT-0198\].*", text)
    counts = [int(x) for x in COUNT_RX.findall(text)]
    if not done:
        return {"outcome": "RUNNING", "violations": counts[-1] if counts else None}
    if done.re.groups:
        n = int(done.group(1))
    elif drc_text is not None:
        n = len(re.findall(r"^\s*violation type:", drc_text, re.M))
    else:
        n = counts[-1] if counts else None
    if n is None:
        return {"outcome": "UNKNOWN", "violations": None}
    kind = "CLEAN" if n == 0 else "RESIDUAL" if n <= RESIDUAL_MAX else "MASS" if n >= MASS_MIN else "MARKERS"
    return {"outcome": kind, "violations": n}


def next_step(state, res):
    """Re-classify loop: state = {"tried": [rungs], "aborts": [[net, box]]}; returns (action, why)."""
    if res["outcome"] == "RUNNING":
        return "wait", "route still running"
    if res["outcome"] == "CLEAN":
        return "done", "DRC 0: post DB + shas + timing for the owner lane"
    if res["outcome"] == "RESIDUAL":
        return "handoff:DRC-RESIDUAL", "%d markers: DB goes to the residual adapter" % res["violations"]
    if res["outcome"] in ("MASS", "MARKERS"):
        return "handoff:DRC-MASS", "%s markers: re-classify as congestion on the GRT map" % res["violations"]
    left = [r for r in RUNGS if r not in state.get("tried", [])]
    if not left:
        return "stuck", "ladder exhausted; last abort net %s box %s" % (res.get("net"), res.get("box_dbu"))
    same = [res.get("net"), res.get("box_dbu")] in state.get("aborts", [])
    return "apply:" + left[0], "%s abort (%s)" % ("same" if same else "new", res.get("net"))


def keepout_spec(box, margin_um=10.0, layer="M8", dbu=1000):
    x0, y0, x1, y1 = box
    m = int(margin_um * dbu)
    return "%s %d %d %d %d" % (layer, x0 - m, y0 - m, x1 + m, y1 + m)


def arm_command(rung, db, outdir, box, clip_um=0, keepout="", threads=8, mem=64, end_iter=64, dbu=1000, or_bin=""):
    """docker command of one arm; db is mounted read-only (the session never writes its input)."""
    os.makedirs(outdir, exist_ok=True)
    env = {"DA_ODB": "/db.odb", "DA_OUT": "/out", "DA_BOX": " ".join(map(str, box)), "DA_CLIP_HALF": str(int(clip_um * dbu)),
           "DA_THREADS": str(threads), "DA_END_ITER": str(end_iter), "DA_KEEPOUT": keepout}
    env.update(ENV.get(rung, {}))
    cmd = ["docker", "run", "--rm", "--name", "drcabort-%s-%d" % (rung, os.getpid()), "--cpus=%d" % threads,
           "--memory=%dg" % mem, "--memory-swap=%dg" % mem, "-u", "%d:%d" % (os.getuid(), os.getgid()), "-e", "HOME=/tmp",
           "-v", "%s:/db.odb:ro" % os.path.abspath(db), "-v", "%s:/out" % os.path.abspath(outdir),
           "-v", "%s:/da:ro" % HERE]
    for k, v in sorted(env.items()):
        cmd += ["-e", "%s=%s" % (k, v)]
    image = IMAGE[rung]
    if rung == "router" and or_bin:  # host without the patched image: mount the patched binary on the stock image
        cmd += ["-v", "%s:/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad:ro" % os.path.abspath(or_bin)]
        image = IMAGE["control"]
    return cmd + [image, "bash", "-lc", "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; "
                  "openroad -no_init -exit /da/drc_abort_session.tcl"]


def run_arm(cmd, outdir):
    with open(os.path.join(outdir, "route.log"), "w") as f:
        f.write("CMD %s\n" % json.dumps(cmd))
        f.flush()
        rc = subprocess.call(cmd, stdout=f, stderr=subprocess.STDOUT)
    log = open(os.path.join(outdir, "route.log"), errors="replace").read().split("\n", 1)[1]
    res = dict(outcome(log), rc=rc)
    if res["outcome"] == "RUNNING":
        res["outcome"] = "FAILED-NO-VERDICT"
    json.dump(res, open(os.path.join(outdir, "outcome.json"), "w"), indent=1)
    print("DRCABORT_OUTCOME " + json.dumps(res))
    return res


def walk(run, state, outdir):
    """Re-classify loop: run(rung) -> outcome dict; walks the ladder until DRC 0, a handoff, or the ladder is exhausted.
    state.json keeps rungs tried and aborts seen, so a restart resumes at the next rung.  'generator' is never run here
    (owner-lane rows), so reaching it ends as stuck:NEEDS-PLAN-ROW."""
    path = os.path.join(outdir, "state.json")
    state.setdefault("tried", [])
    state.setdefault("aborts", [])
    rung = next((r for r in RUNGS if r not in state["tried"]), "generator")
    while rung != "generator":
        res = run(rung)
        state["tried"].append(rung)
        act, why = next_step(state, res) if res["outcome"] != "FAILED-NO-VERDICT" else ("stuck", "arm gave no verdict")
        if res["outcome"] == "ABORT":
            state["aborts"].append([res.get("net"), res.get("box_dbu")])
        state.update(action=act, why=why, last=res)
        os.makedirs(outdir, exist_ok=True)
        json.dump(state, open(path, "w"), indent=1)
        print("DRCABORT_NEXT %s (%s)" % (act, why), flush=True)
        if not act.startswith("apply:"):
            return act
        rung = act.split(":", 1)[1]
    state.update(action="stuck:NEEDS-PLAN-ROW", why="router-side rungs exhausted")
    os.makedirs(outdir, exist_ok=True)
    json.dump(state, open(path, "w"), indent=1)
    return state["action"]


def apply(a):
    import physio as P
    req = P.load_request(a.request)
    resp = P.new_response(req)
    kit = req["kit"]
    db = a.db or kit.get("db", "")
    for q in req["requests"]:
        if q["class"] != "DRC-ROUTER-ABORT":
            P.add_result(resp, q["id"], "REFUSED", reason="NOT-MY-CLASS")
            continue
        rung = "keepout" if a.rung == "auto" else a.rung
        if a.rung == "auto" and a.run and len(box) == 4 and os.path.isfile(db):
            qdir = os.path.join(a.out, q["id"] + ("_clip%d" % a.clip_um if a.clip_um else ""))
            state = json.load(open(os.path.join(qdir, "state.json"))) if os.path.isfile(os.path.join(qdir, "state.json")) else {}

            def run(r, box=box, qdir=qdir):
                keep = keepout_spec(box, a.margin_um) if r == "keepout" else ""
                out = os.path.join(qdir, r)
                return run_arm(arm_command(r, db, out, box, a.clip_um, keep, a.threads, a.mem, or_bin=a.or_bin), out)

            end = walk(run, state, qdir)
            if end.startswith("stuck"):
                P.add_result(resp, q["id"], "REFUSED", reason="NEEDS-PLAN-ROW")
            else:
                done = state["tried"][-1] if state.get("tried") else rung
                P.add_result(resp, q["id"], "APPLIED", tool={"path": "tools/physloop/actions/drc_abort.py",
                             "args": ["--rung", done]}, abs={"rungs_tried": state["tried"], "next": end,
                             "outcome": state.get("last", {})}, checked=True)
                odb = os.path.join(qdir, done, "routed.odb")
                if os.path.isfile(odb):
                    P.add_output(resp, odb, kit.get("db_sha", ""))
            continue
        if rung == "generator":
            P.add_result(resp, q["id"], "REFUSED", reason="NEEDS-PLAN-ROW")
            continue
        net = (q["evidence"].get("top_nets") or [""])[0]
        box = [int(round(v * 1000)) for v in q["region"]["bbox_um"]]
        if len(box) != 4 or not os.path.isfile(db):
            P.add_result(resp, q["id"], "REFUSED", reason="NO-TOOL")
            continue
        keep = keepout_spec(box, a.margin_um) if rung == "keepout" else ""
        out = os.path.join(a.out, "%s_%s%s" % (q["id"], rung, "_clip%d" % a.clip_um if a.clip_um else ""))
        cmd = arm_command(rung, db, out, box, a.clip_um, keep, a.threads, a.mem, or_bin=a.or_bin)
        P.add_result(resp, q["id"], "APPLIED", tool={"path": "tools/physloop/actions/drc_abort.py",
                                                     "args": ["--rung", rung, "--clip-um", str(a.clip_um)]},
                     abs={"image": IMAGE[rung], "or_bin": a.or_bin, "env": ENV.get(rung, {}), "keepout": keep}, checked=True)
        P.set_verify(resp, "eco_drc", "python3 %s apply --request %s --out %s --rung %s --db %s --clip-um %d --run"
                     % (os.path.abspath(__file__), os.path.abspath(a.request), os.path.abspath(a.out), rung, db, a.clip_um))
        if a.run:
            res = run_arm(cmd, out)
            resp["results"][-1]["abs"]["outcome"] = res
            if os.path.isfile(os.path.join(out, "routed.odb")):
                P.add_output(resp, os.path.join(out, "routed.odb"), kit.get("db_sha", ""))
            print("DRCABORT_NEXT %s (%s)" % next_step({"tried": [rung], "aborts": [[net, box]]}, res))
    P.write_response(resp, a.out)
    return P.exit_code(resp)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("apply")
    p.add_argument("--request", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--rung", default="auto", choices=("auto", "control") + RUNGS)
    p.add_argument("--db", default="")
    p.add_argument("--clip-um", type=int, default=0)
    p.add_argument("--margin-um", type=float, default=10.0)
    p.add_argument("--threads", type=int, default=8)
    p.add_argument("--mem", type=int, default=64)
    p.add_argument("--or-bin", default="", help="patched openroad binary for the router rung on a host without the image")
    p.add_argument("--run", action="store_true")
    p = sub.add_parser("outcome")
    p.add_argument("--log", required=True)
    p.add_argument("--drc", default="")
    p = sub.add_parser("ladder")
    p.add_argument("--state", required=True)
    p.add_argument("--log", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "apply":
        return apply(a)
    text = open(a.log, errors="replace").read()
    if a.cmd == "outcome":
        print(json.dumps(outcome(text, open(a.drc).read() if a.drc else None)))
        return 0
    state = json.load(open(a.state)) if os.path.isfile(a.state) else {"tried": [], "aborts": []}
    res = outcome(text)
    print("%s\t%s" % next_step(state, res))
    return 0


if __name__ == "__main__":
    sys.exit(main())

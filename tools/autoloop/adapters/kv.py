#!/usr/bin/env python3
"""AUTOLOOP family adapter for the KV die (qwen_kvsys).  Contract: tools/autoloop/INTERFACE (cutreq.py).

  kv.py probe --type T [--plan P]
  kv.py apply --request cut_request.json --out DIR [--plan P] [--lag-table F]

Applies only what a KV generator does exactly today, through the opt-in plan row tools/die_plan/rows_kv_autoloop.py
(never a layout ECO, never a changed default):
  RESEAT  ask.reseat.sites {flop key: [x, y]}        plan partition_types.T.relay_sites           0 cycles
  latch   bundle starting at a delay -> delay hop     plan budgets.r_dly_lockup.<base>.no_latch[T]  0 cycles
          latch u_fl_*_i / _sg<j> (reseat, or a stage ask WIDENED: a stage cannot fix the half-cycle leg).  Latch names:
          request x_latches (every failing latch of the bundle), else the one in the bundle.  Out latches u_fl_*_o: refused.
Everything that needs a new cycle is REFUSED NO-CONSUMER: KV lanes run on a static token schedule (no handshake); the die
latency table (plan latency.lanes, checked by lane_asbuilt_latency.py) would follow a lane stage, the KV calendar /
token schedule is not regenerated from it.  No request is applied partially.
"""
import argparse
import hashlib
import json
import os
import re
import shlex
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(REPO / "tools/die_plan"))
import cutreq as C                 # noqa: E402
import rows_kv_autoloop as ROW     # noqa: E402

ROW_TOOL = "tools/die_plan/rows_kv_autoloop.py"
TYPE_RE = r"(kv\d+_.*|sys_c)"
KIT_WAVE = "~/coord/autopilot/kit_wave.json"
NO_STAGE = ("NO-CONSUMER: a new KV cycle needs the KV calendar / static token schedule regenerated from the die latency "
            "table; plan latency.lanes alone is not a consumer of the schedule")


def default_plan():
    p = os.environ.get("OT_AUTOLOOP_KV_PLAN")
    if p:
        return Path(p)
    kw = Path(os.path.expanduser(KIT_WAVE))
    if kw.exists():
        return Path(json.loads(kw.read_text())["dies"]["qwen_kvsys"]["plan"])
    return None


def sha12(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]


def latch_names(q):
    """the hop latch instances the failing bundle starts at: x_latches (request / evidence / bundle), else the one named"""
    xs = q.get("x_latches") or q["evidence"].get("x_latches") or q["bundle"].get("x_latches")
    if xs:
        return [re.sub(r"^.*?(u_fl_\w+).*$", r"\1", x) for x in xs]
    n = latch_name(q)
    return [n] if n else []


def latch_name(q):
    """the hop latch instance the failing bundle starts at, or None"""
    b = q["bundle"]
    for s in [b["from"]["inst"], b["rtl_hint"], b["name"]] + list(q["evidence"]["worst_path"][:1]):
        m = re.search(r"(u_fl_[A-Za-z0-9_]+)", s or "")
        if m:
            return m.group(1)
    return None


def decide(q, tn, plan):
    """-> (op or None, status, reason)"""
    ask = q["ask"]
    if q["construct"] == "reseat" and (ask.get("reseat") or {}).get("sites"):
        return dict(op="relay_sites", type=tn, sites=ask["reseat"]["sites"]), "APPLIED", "flop seats added to the plan; 0 cycles"
    names = latch_names(q)
    if names and q["construct"] in ("reseat", "stage"):
        if any(not ROW.LATCH_RE.fullmatch(n) for n in names):
            return None, "REFUSED", ("NO-GENERATOR-KNOB: hop latch in front of a hard core (u_fl_*_o): wiring it through loses the "
                                     "half-cycle hold margin at the macro pin; no measured exact form")
        st = "WIDENED" if q["construct"] == "stage" else "APPLIED"
        return (dict(op="dly_no_latch", type=tn, latches=names), st,
                "delay -> delay hop lockup latch wired through: the leg is full cycle again; 0 cycles"
                + (" (a stage cannot fix a half-cycle leg)" if st == "WIDENED" else ""))
    if q["construct"] == "reseat":
        return None, "REFUSED", "NO-GENERATOR-KNOB: reseat needs ask.reseat.sites (or a bundle that starts at a hop latch)"
    if q["construct"] in ("stage", "reset"):
        return None, "REFUSED", NO_STAGE
    return None, "REFUSED", "NO-GENERATOR-KNOB: KV has no generator knob for construct " + q["construct"]


def answer(q, tn, plan):
    """first request, then each alternative (the first that applies wins)"""
    first = None
    for ch in [q] + [dict(q, construct=a["construct"], ask=a["ask"]) for a in q["alternatives"]]:
        op, st, why = decide(ch, tn, plan)
        if op:
            return op, st, why
        first = first or (None, st, why)
    return first


def probe(tn, plan):
    t = (plan or {}).get("partition_types", {}).get(tn)
    no = {"support": "NO", "why": NO_STAGE}
    return {"schema": "autoloop.probe.v1", "die": "KV", "type": tn, "in_plan": bool(t),
            "hop_latch_form": bool(t) and bool(((plan.get("budgets") or {}).get("r_dly_lockup") or {})) and any(
                tn.startswith(k) for k in plan["budgets"]["r_dly_lockup"]),
            "x_tile_face": {"support": "NO", "why": "NO-GENERATOR-KNOB: tile face port stage count (kv3_hgcol) is not in the generator yet"},
            "families": {"FF": no, "PORT": no, "MACRO": no,
                         "LOOP": {"support": "NO", "why": "NO-GENERATOR-KNOB: no KV rate / phase knob"},
                         "RESET": no,
                         "RESEAT": {"support": "PARTIAL" if t else "NO",
                                    "why": "plan relay_sites; delay->delay hop latch wired through (kv3_pv only); 0 cycles; needs named sites / latches" if t
                                    else "not a die partition type (hard-core kit): no knob"}}}


def default_bound(tn):
    """the live bind's RTL of type tn (kit_wave.json kit_rtl.bind_out), or None"""
    kw = Path(os.path.expanduser(KIT_WAVE))
    if not kw.exists():
        return None
    d = Path(json.loads(kw.read_text())["dies"]["qwen_kvsys"]["kit_rtl"]["bind_out"]) / "rtl"
    return next((p for p in (d / f"{tn}_part.sv", d / f"{tn}.sv") if p.exists()), None)


def apply(req, out, plan_path, lag_table=None, bound_rtl=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    C.validate(req, C.REQUEST_SCHEMA)
    tn = req["type"]
    results, ops = [], []
    plan_text = Path(plan_path).read_bytes() if plan_path else None
    plan = json.loads(plan_text) if plan_text else None
    for q in req["requests"]:
        if req["die"] != "KV" or not re.fullmatch(TYPE_RE, tn):
            op, st, why = None, "REFUSED", "NOT-MY-FAMILY: not a KV type"
        elif plan is None or tn not in plan["partition_types"]:
            op, st, why = None, "REFUSED", "NO-GENERATOR-KNOB: no KV die plan partition type of this name"
        elif req["plan"] and not hashlib.sha256(plan_text).hexdigest().startswith(req["plan"]):
            op, st, why = None, "REFUSED", "NO-GENERATOR-KNOB: request plan sha does not match the plan given (bind the exact plan)"
        else:
            op, st, why = answer(q, tn, plan)
        if op and op["op"] == "dly_no_latch":      # never applied without the RTL proof on the type's bound netlist
            br = bound_rtl or default_bound(tn)
            try:
                trial_plan = ROW.apply(plan, {"schema": ROW.SPEC_SCHEMA, "ops": ops + [op]})[0]
                bad = ROW.rtl_check(trial_plan, tn, Path(br).read_text()) if br else ["no bound RTL of the type (--bound-rtl)"]
            except (ROW.RowError, ValueError, OSError) as e:
                bad = [str(e)]
            if bad:
                results.append({"id": q["id"], "status": "REFUSED", "reason": "NO-GENERATOR-KNOB: " + "; ".join(bad)[:300]})
                continue
        if op:
            trial = {"schema": ROW.SPEC_SCHEMA, "ops": ops + [op]}
            try:
                new, _ = ROW.apply(plan, trial)
            except ROW.RowError as e:
                results.append({"id": q["id"], "status": "REFUSED", "reason": f"NO-GENERATOR-KNOB: {e}"})
                continue
            before = ROW.apply(plan, {"schema": ROW.SPEC_SCHEMA, "ops": ops})[0]
            if new == before:
                st, why = "ALREADY", "the plan already carries this construct"
            ops.append(op)
            results.append({"id": q["id"], "status": st, "reason": why,
                            "generator": {"tool": ROW_TOOL, "args": ["{in}", "{out}", "{report}", str(out / "kv_row_spec.json")]},
                            "cut": {"bundles": [{"name": q["bundle"]["name"], "bits": q["bundle"]["bits"]}],
                                    "instances": "all instances of the type"},
                            "lag": [{"scope": f"{tn}|{q['bundle']['name']}", "delta_cycles": 0, "rate": 1, "access_cycles": 1}],
                            "price": {"tok_s_pct": 0.0, "basis": "DERIVED"}})
        else:
            results.append({"id": q["id"], "status": st, "reason": why})
    resp = {"schema": C.RESPONSE_SCHEMA, "die": req["die"], "type": tn, "iter": req["iter"], "request_sha": C.request_sha(req),
            "results": results, "outputs": [], "new_plan": "", "exact": {}, "rebuild": {}}
    if ops:
        spec = {"schema": ROW.SPEC_SCHEMA, "ops": ops}
        sp, pn = out / "kv_row_spec.json", out / "plan_autoloop.json"
        C.write_json(spec, str(sp))
        new, _ = ROW.apply(plan, spec)
        pn.write_text(json.dumps(new, indent=1) + "\n")
        # mutation: the same plan with one lane one cycle longer, which a 0-cycle check must refuse
        mut = json.loads(json.dumps(new))
        lid = sorted(mut["latency"]["lanes"])[0]
        mut["latency"]["lanes"][lid]["cycles"] += 1
        mp = out / "plan_mutant_lane_plus1.json"
        mp.write_text(json.dumps(mut, indent=1) + "\n")
        lt = Path(lag_table) if lag_table else Path(C.lag_path(str(REPO), "KV"))
        table, changed = C.merge_lag(C.load_lag(str(lt), "KV"), C.response_lag_entries(req, resp), plan=sha12(pn))
        if changed or not lt.exists():
            C.dump(table, str(lt))
        if not lag_table:
            C.record_lock(str(REPO), req, resp)      # DIECOMP lockfile of the die
        chk = ["python3", ROW_TOOL, "check", str(plan_path)]
        resp["outputs"] = [{"path": str(pn), "sha_before": sha12(plan_path), "sha_after": sha12(pn)}]
        resp["new_plan"] = str(pn)
        resp["exact"] = {"bench_off": chk + [str(plan_path), str(out / "kv_row_spec_empty.json")],
                         "bench_on": chk + [str(pn), str(sp)],
                         "mutations": [{"name": "lane_plus1", "argv": chk + [str(mp), str(sp)], "expect": "FAIL"}],
                         "lag_table": str(lt)}
        C.write_json({"schema": ROW.SPEC_SCHEMA, "ops": []}, str(out / "kv_row_spec_empty.json"))
        if any(o["op"] == "dly_no_latch" for o in ops):
            br = bound_rtl or default_bound(tn)
            rc = ["python3", ROW_TOOL, "rtl-check", str(pn), tn, str(br)]
            resp["exact"]["x_rtl_check"] = rc
            resp["exact"]["bench_on"] = ["sh", "-c", " ".join(shlex.quote(a) for a in resp["exact"]["bench_on"]) + " && " + " ".join(shlex.quote(a) for a in rc)]
            resp["exact"]["mutations"].append({"name": "delay_stage_plus1", "argv": rc + ["--mutate"], "expect": "FAIL"})
        resp["rebuild"] = {"types": [tn], "spec": f"row script:{ROW_TOOL}::{{in}} {{out}} {{report}} {sp}"}
    C.dump(resp, str(out / "cut_response.json"))
    return resp


def main(argv):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("probe")
    p.add_argument("--type", required=True)
    p.add_argument("--plan")
    a = sub.add_parser("apply")
    a.add_argument("--request", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--plan")
    a.add_argument("--lag-table")
    a.add_argument("--bound-rtl")
    x = ap.parse_args(argv)
    path = Path(x.plan) if x.plan else default_plan()
    if x.cmd == "probe":
        plan = json.loads(path.read_text()) if path and path.exists() else None
        print(json.dumps(probe(x.type, plan), indent=1))
        return 0
    resp = apply(C.load_request(x.request), x.out, path, x.lag_table, x.bound_rtl)
    return 3 if any(r["status"] == "REFUSED" for r in resp["results"]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

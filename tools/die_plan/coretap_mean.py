#!/usr/bin/env python3
"""coretap_mean.py -- CORETAPMEAN (C-CORE-TAP-MEAN-STALE, S81-INT-R3-BITORDER 11-29): an early core tap whose plan insertion no longer
equals the signed mean of the view its core lib points to.

Why: the generator (gen_phys.core_latency_files, mean_contract) refuses, at kit gen, a tap row whose insertion_ps differs from the selected
signed TT boundary-register mean by more than 0.01 ps ("planned early core tap does not match selected TT mean; regenerate from means").
S81 c085 / D3: the tap row clock.taps[u_c.u_xf.u_f.clk] still said 356.92 ps (view xfin_signed_1104) after hard_cores[u_c.u_xf.u_f].lib moved to
xfin_signed_1126sgn (354.73 ps): 16 dsdv_slice types failed gen one hour into a probe.  This check reads the same two numbers statically.

    python3 -I coretap_mean.py check PLAN [TREE]        findings (FAIL CORETAPMEAN ...), exit 1 on any FAIL
    python3 -I coretap_mean.py ops PLAN TREE OUT.json   apply_ops.py JSON-pointer replaces that re-base every stale tap on its current view
                                                         (insertion_ps / insertion_ff_ps / budget_owner), old-value checked

Only types whose gen runs the mean contract (gen_phys.core_mean_contract_options) are judged; a core view that has no measured mean (CC.load
raises) is listed as LIST CORETAPMEAN not judged, never a pass.  FF mismatch is a WARN (the generator compares TT only).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
TOL = 0.01
_VIEWS_SEP = chr(47) + "views" + chr(47)      # "/views/": lifted out of the f-string below, which nested it three deep


def _setup(plan, tree):
    import schema
    import gen_phys as G
    import core_clock_contract as CC
    raw = json.loads(Path(plan).read_text())
    P = schema.Plan(schema.load(str(plan)))
    root = str(Path(tree).absolute()) if tree else str(Path(plan).absolute().parents[3])
    return raw, P, G, CC, root


def stale_rows(plan, tree=None, types=None):
    """-> (stale, notjudged): stale = [dict(type, index, name, inst, pin, plan_tt, view_tt, plan_ff, view_ff, lib)]; notjudged = {lib: reason}"""
    raw, P, G, CC, root = _setup(plan, tree)
    cache, notjudged, stale = {}, {}, []
    for tn, t in sorted(P.types.items()):
        if types and tn not in types:
            continue
        if not t.get("hard_cores") or not G.core_mean_contract_options(P, tn).get("mean_contract"):
            continue
        cores = {}
        for c in t["hard_cores"]:
            phys = G.content_physical_identity(c)[0] if ("physical_inst" in c or "physical_master" in c) else c["inst"]
            cores[phys] = c
        rows = ((raw["partition_types"][tn].get("clock") or {}).get("taps")) or []
        for _n, inst, pin, _e, ins in G.core_tap_rows(P, tn, pending=[]):
            c = cores.get(inst)
            if not c or "lib" not in c:
                continue
            key = (c["lib"], c.get("module"))
            if key not in cache:
                try:
                    cache[key] = CC.load(c, root, False, plan_type=t)
                except Exception as e:  # noqa: BLE001 - no measured mean: not judged
                    cache[key] = None
                    notjudged[c["lib"]] = str(e)[-120:]
            con = cache[key]
            if not con:
                continue
            for pp in ([pin] if pin != "*" else sorted(con)):
                v = con.get(pp)
                if not v:
                    continue
                tt = v["corners"]["tt"]["mean_ps"]
                if abs(tt - ins) <= TOL:
                    continue
                idx = next((i for i, r in enumerate(rows) if isinstance(r, dict) and r.get("kind") == "core"
                            and r.get("name") in (f"{inst}.{pp}", inst, f"{inst}.{pin}")), None)
                row = rows[idx] if idx is not None else {}
                ff = (v["corners"].get("ff") or {}).get("mean_ps")
                stale.append(dict(type=tn, index=idx, name=row.get("name", f"{inst}.{pp}"), inst=inst, pin=pp, plan_tt=ins, view_tt=tt,
                                  plan_ff=row.get("insertion_ff_ps"), view_ff=ff, lib=c["lib"], owner=row.get("budget_owner")))
    return stale, notjudged


def findings(plan, tree=None, max_list=6):
    stale, nj = stale_rows(plan, tree)
    out = []
    by = {}
    for s in stale:
        by.setdefault(s["type"], []).append(s)
    for tn, ss in sorted(by.items()):
        s = ss[0]
        out.append(f"FAIL CORETAPMEAN {tn}: {len(ss)} early core tap(s) differ from the signed TT mean of their core view "
                   f"(first {s['name']}: plan {s['plan_tt']:g} ps != view {s['view_tt']:g} ps, lib {s['lib'].split('/views/')[-1]}); "
                   f"gen refuses it (planned early core tap does not match selected TT mean); re-base: coretap_mean.py ops PLAN TREE OUT")
        for x in ss:
            if x["plan_ff"] is not None and x["view_ff"] is not None and abs(x["plan_ff"] - x["view_ff"]) > TOL:
                out.append(f"WARN CORETAPMEAN {tn}: {x['name']} FF plan {x['plan_ff']:g} != view {x['view_ff']:g} ps")
    if nj:
        out.append(f"LIST CORETAPMEAN {len(nj)} core view(s) of mean-contract types carry no measured mean, not judged "
                   f"(first: {'; '.join(f'{k.split(_VIEWS_SEP)[-1]}: {v}' for k, v in list(nj.items())[:2])})")
    return out


def ops(plan, tree, out):
    stale, _ = stale_rows(plan, tree)
    o, seen = [], set()
    for s in stale:
        if s["index"] is None or (s["type"], s["index"]) in seen:
            continue
        seen.add((s["type"], s["index"]))
        b = f"/partition_types/{s['type']}/clock/taps/{s['index']}"
        o.append({"op": "replace", "path": b + "/insertion_ps", "old": s["plan_tt"], "value": round(s["view_tt"], 2)})
        if s["view_ff"] is not None and s["plan_ff"] is not None:
            o.append({"op": "replace", "path": b + "/insertion_ff_ps", "old": s["plan_ff"], "value": round(s["view_ff"], 2)})
        if s["owner"]:
            ins = s["lib"].rsplit("/", 1)[0] + "/insertion.json"
            o.append({"op": "replace", "path": b + "/budget_owner", "old": s["owner"], "value": "parent_budget pin_register_mean " + ins})
    Path(out).write_text(json.dumps({"ops": o, "note": "C-CORE-TAP-MEAN-STALE: re-base early core taps on the signed means of their current core views"}, indent=1) + "\n")
    return len(seen), len(o)


def main(argv):
    if len(argv) >= 3 and argv[1] == "check":
        f = findings(argv[2], argv[3] if len(argv) > 3 else None)
        print("\n".join(f) if f else "CORETAPMEAN PASS")
        return 1 if any(x.startswith("FAIL") for x in f) else 0
    if len(argv) >= 5 and argv[1] == "ops":
        n, k = ops(argv[2], argv[3], argv[4])
        print(f"CORETAPMEAN ops: {n} tap row(s), {k} ops -> {argv[4]}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""AUTOLOOP/CONS-KV: the KV register stage on a die lane, applied only when the KV calendar reads every lane of the word.
Opt-in from kv.py (--consumer CONF.json); without it kv.py behaves as before (a new cycle is REFUSED NO-CONSUMER).

CONF = {"schema":"autoloop.kv_consumer.v1",
        "tree":  compile tree (sealed source + compiler overlay that made the calendar of record),
        "bind":  bind directory (bus_groups.json) of the BOUND die plan,
        "regen": a tools/diecomp/pair_regen.py OUT of that bind with the lag already in the table (img/compile.env, prep),
        "nc32":  the nc32 face copy for the token gate}
Construct: +n register stages on EVERY lane into <bus> of EVERY instance of the type (tools/die_plan/rows_autoloop_lane.py
--die KV, lane min_cycles; the bind's lane pad realises it).  Consumer: tools/diecomp/pair_regen.py on the REBOUND die
(KV die ages, programme, boot image, pair image, compute include, KV calendar ROM profile, compute command calendar).
Before applying, every lane is shifted ALONE in a derived bus_groups and the calendar's own prep is run: a lane that
changes nothing there is not observed by the calendar -> the whole request is REFUSED NO-CONSUMER."""
import copy
import hashlib
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
for p in (HERE, HERE.parent, REPO / "tools/die_plan", REPO / "tools/diecomp"):
    sys.path.insert(0, str(p))
import cutreq as C                     # noqa: E402
import kv_lag as L                     # noqa: E402
import rows_autoloop_lane as LANE      # noqa: E402

PERIOD_RECORD = 293439
LAYERS = 36
ROW_TOOL = "tools/die_plan/rows_autoloop_lane.py"


def load_conf(path):
    c = json.loads(Path(path).read_text())
    if c.get("schema") != "autoloop.kv_consumer.v1":
        raise SystemExit("kv consumer config: schema must be autoloop.kv_consumer.v1")
    return c


def shifted(bg, lane, n):
    out = copy.deepcopy(bg)
    for g in out["landing"]:
        for m in g["members"]:
            if m["lane"] == lane:
                m["bound_stages"] += n
                m["landed_stages"] += n
    return out


def observed_lanes(conf, lanes, n, probe=None):
    """{lane: True when the calendar's prep changes (or refuses) with that lane alone n cycles deeper} (DERIVED bus_groups)"""
    bgf = L.bus_groups_file(conf["bind"])
    bg = L.load_json(bgf)
    out = {}
    with tempfile.TemporaryDirectory() as td:
        run = probe or (lambda p, d: L.prep_of(conf["tree"], p, conf["regen"], d))
        base = run(bgf, td + "/base")
        if "refused" in base:
            raise SystemExit("kv consumer: the calendar prep refuses the bound die itself: " + base["refused"])
        for lane in lanes:
            if not any(m["lane"] == lane for g in bg["landing"] for m in g["members"]):
                out[lane] = False
                continue
            p = L.with_bind_side(shifted(bg, lane, n), bgf, td + "/" + lane)
            out[lane] = run(p, td + "/" + lane + "/prep") != base
    return out


def decide(raw, tn, q, conf, probe=None):
    """-> ((bus, after, stages, lanes), None) or (None, refusal reason)"""
    import dieplan as D
    if q["construct"] != "stage":
        return None, "NO-GENERATOR-KNOB: the KV consumer takes register stages only (asked %s)" % q["construct"]
    if q["family"] == "LOOP" or q["evidence"].get("loop_true") is True or q["ask"].get("x_outside_loop"):
        return None, "LOOP-NEEDS-RATE: no KV rate / phase knob"
    pad = D.find_pad(q)
    if pad is None:
        return None, ("NO-CONSUMER: not an input lane pad bundle (u_lpad_<bus> / u_bin_<bus>); a stage inside the type or on "
                      "a tile face has no KV generator knob and no depth in the calendar's input (bus_groups)")
    bus, after = pad
    ids = LANE.dst_lanes(raw, tn, bus)
    if not ids:
        return None, "NO-GENERATOR-KNOB: no lane lands on %s.%s" % (tn, bus)
    n = q["ask"]["stages"]
    seen = observed_lanes(conf, ids, n, probe)
    blind = sorted(i for i, v in seen.items() if not v)
    if blind:
        return None, ("NO-CONSUMER: the KV calendar does not read lane(s) %s of %s.%s (a +%d there changes none of its die "
                      "ages): %d of %d lanes unobserved" % (",".join(blind[:8]), tn, bus, n, len(blind), len(ids)))
    return (bus, after, n, ids), None


def kst_changes(conf, ids, n):
    """does the lag move the bind values the pair image is built from (kst.py)?"""
    import subprocess
    bgf = L.bus_groups_file(conf["bind"])
    bg = L.load_json(bgf)
    for i in ids:
        bg = shifted(bg, i, n)
    kst = Path(conf["tree"]) / "physical/die_plan/qwen_kvsys/boot_v36/kst.py"
    with tempfile.TemporaryDirectory() as td:
        new = L.with_bind_side(bg, bgf, td)
        for flag in ([], ["--host-rt"], ["--emb-rt"]):
            a, b = (subprocess.run([sys.executable, str(kst), *flag, str(p)], capture_output=True, text=True).stdout
                    for p in (bgf, new))
            if a != b:
                return True
    return False


def response(req, raw, plan_path, out, lane_results, conf, lag_table, image_changes):
    """lane_results: [(q, (bus, after, n, ids))] -> (results, outputs, new_plan, exact, rebuild)"""
    tn = req["type"]
    out = Path(out).resolve()
    results, done = [], {}
    for q, (bus, after, n, ids) in lane_results:
        if bus in done:
            results.append({"id": q["id"], "status": "ALREADY", "reason": "bus %s is staged by request %s" % (bus, done[bus])})
            continue
        done[bus] = q["id"]
        args = ["--die", "KV"] + (["--after", str(after)] if after is not None else [])
        results.append({"id": q["id"], "status": "WIDENED",
                        "reason": "whole bus %s on all %d lane(s) into the type; every lane read by the KV calendar" % (bus, len(ids)),
                        "generator": {"tool": ROW_TOOL, "args": args},
                        "cut": {"bundles": [{"name": "%s.%s" % (tn, bus), "bits": max(LANE.lane_width(raw, i) for i in ids)}],
                                "instances": "%d lanes, every instance of the type" % len(ids)},
                        "lag": [{"scope": "lane:%s:%s" % (tn, bus), "delta_cycles": n, "rate": 1, "access_cycles": 1}],
                        # upper bound: every layer waits once per layer for this lane; the regenerated frame T is the measure
                        "price": {"tok_s_pct": round(-100.0 * n * LAYERS / PERIOD_RECORD, 4), "basis": "DERIVED"},
                        "x_lanes": ids})
    resp = {"results": results}
    entries = C.response_lag_entries(req, resp)
    new = copy.deepcopy(raw)
    LANE.apply(new, entries)
    after_lanes = {x["id"]: x for x in new["lanes"]}
    for r in results:
        if "x_lanes" in r:
            r["x_abs"] = {"lane_min_cycles": {i: after_lanes[i]["min_cycles"] for i in r["x_lanes"]}}
    pn = out / "plan_autoloop.json"
    pn.write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n")
    local = out / "lag.json"
    C.write_json(C.merge_lag(C.empty_lag("KV"), entries, req.get("plan"))[0], str(local))
    lt = Path(lag_table) if lag_table else Path(C.lag_path(str(REPO), "KV"))
    table, changed = C.merge_lag(C.load_lag(str(lt), "KV"), entries, req.get("plan") or None)
    if changed or not lt.exists():
        C.dump(table, str(lt))

    base = str(L.bus_groups_file(conf["bind"]))
    regen = ["python3", "tools/diecomp/pair_regen.py", "--tree", conf["tree"], "--nc32", conf["nc32"], "--gates", "full"]
    chk = ["python3", "tools/diecomp/kv_lag.py", "check", "--tree", conf["tree"], "--base-bus-groups", base]
    empty = out / "lag_empty.json"
    C.write_json(C.empty_lag("KV"), str(empty))
    lagged = ["--plan", str(Path(plan_path).resolve()), "--lag", str(local)]
    on_bg = "{out}/on/rebind/bind"
    bench_on = chk + lagged + ["--regen", "{out}/on", "--bus-groups", on_bg]
    stale = chk + lagged + ["--regen", "{out}/off", "--bus-groups", on_bg]
    lanes = sorted({i for r in results for i in r.get("x_lanes", [])})
    muts = [{"name": "stale-calendar", "argv": stale, "expect": "FAIL"}]
    muts += [{"name": "lane-not-shifted:%s" % i, "argv": bench_on + ["--revert-lane", i], "expect": "FAIL"} for i in lanes]
    if image_changes:
        prof = json.loads((REPO / "tools/diecomp/pair_profile.json").read_text())
        name = prof["profile_name"]
        xd = ["python3", "tools/qwen_static_schedule/xdie_period_check.py", "--record", "{out}/on/record"]
        muts.append({"name": "stale-compute-include", "expect": "FAIL", "argv": xd + [
            "--compute-image", prof["include"], "--kv-profile", "{out}/on/profiles/%s/kv_dcal.profile.json" % name]})
        muts.append({"name": "stale-kv-calendar-profile", "expect": "FAIL", "argv": xd + [
            "--compute-image", "{out}/on/include/%s" % Path(prof["include"]).name, "--kv-profile",
            "%s/%s/kv_dcal.profile.json" % (prof["profiles_dir"], name)]})
    exact = {"x_prepare": [regen + ["--lag", str(empty), "--bind", conf["bind"], "--out", "{out}/off"],
                           regen + lagged + ["--base-bind", conf["bind"], "--rebind", "--out", "{out}/on",
                                             "--old-target1", "{out}/off/img/cmp_mu833/target1.hex"]],
             "bench_off": chk + ["--regen", "{out}/off", "--bus-groups", base],
             "bench_on": bench_on, "mutations": muts, "lag_table": str(local),
             "x_consumers": [{"scope": __import__("re").escape("lane:%s:%s" % (tn, b)), "type": "argv", "argv": bench_on,
                              "mutation": stale} for b in done]}
    rebuild = {"types": [tn], "spec": "row script:%s::{in} {out} {report} --die KV --lag %s" % (ROW_TOOL, local)}
    outputs = [{"path": str(pn), "sha_before": hashlib.sha256(Path(plan_path).read_bytes()).hexdigest()[:12],
                "sha_after": hashlib.sha256(pn.read_bytes()).hexdigest()[:12]}]
    return results, outputs, str(pn), exact, rebuild

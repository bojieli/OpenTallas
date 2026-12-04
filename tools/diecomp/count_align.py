#!/usr/bin/env python3
"""DIECOMP count-align pass: count-aligned cycles / K per crossing from MEASURED die-clock tap arrivals.

    count_align.py carry --plan PLAN --sidecar SIDECAR --lock LOCK --out DIR     (no measurement: lock -> compose)
    count_align.py solve --plan PLAN --sidecar SIDECAR --regions REGIONS --run PROOF --out DIR [--mode full|scoped]
                         [--base-sidecar W14A_SIDECAR] [--lock LOCK] [--ca-ring SPEC] [--plan-extra "..."]

ORDER: run after tools/diecomp/start_pass.py, from ONE set of arrivals of the clock actually built: K, the START tree,
the START stages and the parent straps are one solution (K depends on the START tree); never mix tables of two solves.
Measured state 2026-12-03 (HEAD W14a, R23 routed arrivals): the lock carries through compose 427/427, but a FRESH solve
holds only 418/427 of the plan's cycles (nine crossings need +1: see `plus`).

    count_align.py plus --plan PLAN --sidecar SIDECAR --report REPORT --out DIR  (die_lock entries for a solve's rises)

No solver here: tools/s81_head/head_current_ca.py (record START-TREE-1 form: count_align_plan.py + count_align_bind.py)
is run unchanged.  This pass only
  1. holds the LOCKED count-aligned cycles as latency floors (the planner's own --seam-pad-rules with --pad-capacity 0 on
     a floor copy of the plan; declared face-register cycles, which head_current_ca re-adds, are taken out of the floor),
  2. compares the solve with the lock (any rise is a lane latency change and is reported, never absorbed),
  3. writes the generated lock (absolute values, tool sha, arrival sha) and applies the cycles to a copy of the plan.
     No lock is written when a locked cycle count does not hold (scoped + --baseline-report: when it does not hold on a
     changed crossing or did hold before the change).
mode full:   every crossing takes the solve's cycles / K / depth.
mode scoped: only crossings whose endpoints or K differ from --base-sidecar are replaced, by the relay identity of
             count_align_bind.bind_parts (K_new = K_base - delta(relay stages dst) + delta(relay stages src)); every other
             entry keeps the base sidecar value.  The solve is then the feasibility check of the locked cycles (its K is in
             its own start-tree frame and is NOT mixed into the scoped table).
"""
import argparse
import copy
import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
RECORD_EXTRA = ["--start-native-clocks", "--start-partition-origins", "--start-leaf-origins"]


def load(p):
    p = Path(p)
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_text())


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def locked_cycles(plan, lock):
    want = dict(plan["clock"]["landing_network"]["count_aligned_cycles"])
    if lock and {k: int(v) for k, v in lock["sched_lat"].items()} != {k: int(v) for k, v in want.items()}:
        raise SystemExit("count_align: lock sched_lat differs from the plan's count_aligned_cycles (stale lock)")
    return {k: int(v) for k, v in want.items()}


LOCK_PLUS_SCHEMA = "diecomp.lock.v0"


def lane_ends(plan):
    """-> ({port: lane id}, {lane id: "lane:<dst type>:<dst bus>"})"""
    ports = {p["id"]: p for p in plan["ports"]}
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    of, scope = {}, {}
    for ln in plan["lanes"]:
        for pid in ln["ports"]:
            of[pid] = ln["id"]
        d = ports[ln["ports"][-1]]["dst"]
        scope[ln["id"]] = f"lane:{ptype.get(d['part'], d['part'])}:{d.get('bus', '')}"
    return of, scope


def plus_entries(plan, report, report_sha):
    """die_lock entries (INPUT-SCHEMA die_lock.json v0) for the cycle rises of a solve: one per crossing, plus the lag
    delta per lane.  Generated from the report; nothing is typed in."""
    cycles = plan["clock"]["landing_network"]["count_aligned_cycles"]
    of, scope = lane_ends(plan)
    rises = report["compare"]["rises"]
    ports = {p["id"]: p for p in plan["ports"]}
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    entries, lanes = {}, {}
    for p, (old, new) in sorted(rises.items()):
        if int(cycles[p]) != old:
            raise SystemExit(f"count_align: {p}: report was made against {old} cycles, the plan has {cycles[p]}")
        lane = of[p]
        row = lanes.setdefault(lane, dict(lag_scope=scope[lane], delta_cycles=0, crossings=[]))
        row["delta_cycles"] += new - old
        row["crossings"].append(p)
        entries[f"count_align|{p}"] = dict(
            scope="edge", type=ptype.get(ports[p]["dst"]["part"]), bundle=p, lag_scope=scope[lane], lane=lane,
            dataflow=None, min_stages=0, access_cycles=1, rate=1, reset_stages=0, reseat=None,
            count_aligned_cycles={"from": old, "to": new},
            src=ports[p]["src"]["part"], dst=ports[p]["dst"]["part"],
            generator=dict(tool="tools/diecomp/count_align.py", args=["plus"]),
            sources=[dict(request_key=hashlib.sha256(f"{p}|{old}|{new}|{report_sha}".encode()).hexdigest()[:16],
                          iter=0, request_sha=report_sha, delta={"count_aligned_cycles": new - old})])
    return dict(schema=LOCK_PLUS_SCHEMA, die="HEAD", input_sha=None, entries=entries, lag_delta_per_lane=lanes)


def apply_plus(cycles, plus):
    """locked cycles with the die_lock entries applied; refuses an entry made against another value"""
    out = dict(cycles)
    for key, e in plus["entries"].items():
        c = e.get("count_aligned_cycles")
        if not c:
            continue
        p = e["bundle"]
        if out.get(p) != c["from"]:
            raise SystemExit(f"count_align: {key}: entry is from {c['from']} cycles, locked value is {out.get(p)}")
        out[p] = c["to"]
    return out


def region_map(plan, side):
    """{partition: clock region} from the sidecar's region boxes (centre in box, as diecomp/landing.migrate)"""
    out = {}
    for q in plan["partitions"]:
        t = plan["partition_types"][q["type"]]
        cx, cy = (q["origin_um"][i] + t["outline_um"][i] / 2 for i in (0, 1))
        tags = [r["tag"] for r in side["regions"]
                if r["box_um"][0] <= cx < r["box_um"][2] and r["box_um"][1] <= cy < r["box_um"][3]]
        if len(tags) != 1:
            raise SystemExit(f"count_align: {q['name']}: no unique clock region in the sidecar")
        out[q["name"]] = tags[0]
    return out


def relay_stages(ca, part):
    p = ca["parts"].get(part)
    return int(p["stages"]) if p and p["role"] == "relay" else 0


def changed_crossings(base, side):
    a, b = base["count_aligned"]["ports"], side["count_aligned"]["ports"]
    ra = {r["port"]: (r["src"], r["dst"]) for r in base["ports"]}
    rb = {r["port"]: (r["src"], r["dst"]) for r in side["ports"]}
    if set(a) != set(b):
        raise SystemExit(f"count_align: crossing sets differ: {sorted(set(a) ^ set(b))[:8]}")
    return sorted(p for p in a if a[p] != b[p] or ra[p] != rb[p]), ra, rb


def scoped_table(base, side):
    """-> (ports, report rows): base entries, changed ones by the relay identity, checked against the sidecar's K"""
    ch, ra, rb = changed_crossings(base, side)
    old, new = base["count_aligned"], side["count_aligned"]
    ports, rows = copy.deepcopy(old["ports"]), []
    for p in ch:
        (s0, d0), (s1, d1) = ra[p], rb[p]
        dsrc = relay_stages(new, s1) - relay_stages(old, s0)
        ddst = relay_stages(new, d1) - relay_stages(old, d0)
        k = int(old["ports"][p]["K"]) - (ddst - dsrc)
        if k != int(new["ports"][p]["K"]) or old["ports"][p]["sched_lat"] != new["ports"][p]["sched_lat"]:
            raise SystemExit(f"count_align: {p}: relay identity K {k} vs sidecar {new['ports'][p]}")
        ports[p] = dict(ports[p], K=k)
        rows.append(dict(port=p, src_old=s0, dst_old=d0, src=s1, dst=d1, K_old=old["ports"][p]["K"], K_new=k,
                         sched_lat=old["ports"][p]["sched_lat"]))
    return ports, rows


def carry(plan, side, lock):
    """the compiler's own landing pass (diecomp/landing.network -> clock_landing_plan.compose) fed with `lock`:
    does the generated lock come back out of the compose as the plan's count-aligned cycles?"""
    for d in ("die_plan", "diecomp"):
        sys.path.insert(0, str(TOOLS / d))
    sys.path.insert(0, str(TOOLS))
    from diecomp import landing as L
    intent, seed = L.migrate(plan, side, "sidecar")
    use = dict(seed, **{k: lock[k] for k in ("sched_lat", "parts")}) if lock else seed
    got, info = L.network(plan, intent, use)
    have = plan["clock"]["landing_network"]["count_aligned_cycles"]
    new = got["count_aligned_cycles"]
    return dict(compose=info, cycles=len(new), equal=sum(new.get(p) == n for p, n in have.items()), locked=len(have),
                differ=sorted(p for p in set(new) | set(have) if new.get(p) != have.get(p))[:20])


def lock_parts(plan, side, parts):
    """`parts` in the compiler lock's form (relays and their origins), by the compiler's own filter (landing.migrate)"""
    for d in ("die_plan", "diecomp"):
        sys.path.insert(0, str(TOOLS / d))
    sys.path.insert(0, str(TOOLS))
    from diecomp import landing as L
    return L.migrate(plan, dict(side, count_aligned=dict(side["count_aligned"], parts=parts)), "sidecar")[1]["parts"]


def run_solver(a, floor_plan, extra):
    """head_current_ca.main() unchanged; only the planner command line gets the floor and the record-form options"""
    sys.path.insert(0, str(TOOLS / "s81_head"))
    import head_current_ca as H
    real = subprocess.call

    class Shim:
        STDOUT = subprocess.STDOUT

        @staticmethod
        def call(argv, **kw):
            if any(str(x).endswith("count_align_plan.py") for x in argv):
                argv = list(argv) + ["--seam-pad-rules", str(floor_plan), "--pad-capacity", "0"] + extra
                print("count_align: planner argv +", " ".join(argv[-4 - len(extra):]), flush=True)
            return real(argv, **kw)

    H.subprocess = Shim
    argv = ["head_current_ca", "--plan", a.plan, "--regions", a.regions, "--run", a.run, "--out", str(Path(a.out) / "ca"),
            "--ca-ring", a.ca_ring, "--core-tt", str(a.core_tt), "--core-ff", str(a.core_ff), "--clock-cell", a.clock_cell,
            "--freg-from", a.sidecar]
    sys.argv, err = argv, None
    try:
        H.main()
    except (SystemExit, AssertionError) as ex:
        err = f"{type(ex).__name__}: {str(ex)[:600]}"
    return err


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("solve", "scoped-table", "carry", "plus"))
    ap.add_argument("--plan", required=True)
    ap.add_argument("--sidecar", required=True, help="count-align sidecar of THIS plan (freg flags; scoped: its K)")
    ap.add_argument("--base-sidecar", help="sidecar the change is measured against (scoped mode)")
    ap.add_argument("--lock")
    ap.add_argument("--lock-plus", help="die_lock entries (output of `plus`): raise these crossings' locked cycles first")
    ap.add_argument("--report", help="plus: report.json of the solve whose rises become entries")
    ap.add_argument("--regions")
    ap.add_argument("--run", help="PROOF dir: clk/tree.json, out_{TT,FF}/arr_{TT,FF}.txt")
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", choices=("full", "scoped"), default="full")
    ap.add_argument("--ca-ring")
    ap.add_argument("--core-tt", type=float, default=450)
    ap.add_argument("--core-ff", type=float, default=380)
    ap.add_argument("--clock-cell", default="inv")
    ap.add_argument("--baseline-report", help="report.json of the same solve form on the unchanged die: scoped mode then "
                    "refuses only rises that are on a changed crossing or are not already in the baseline")
    ap.add_argument("--reuse-solve", action="store_true", help="do not run the solver; read --out/ca (arrival shas checked)")
    ap.add_argument("--plan-extra", default=" ".join(RECORD_EXTRA))
    a = ap.parse_args(argv)
    if a.mode == "scoped" and not a.base_sidecar:
        ap.error("--mode scoped needs --base-sidecar")
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    plan, side = load(a.plan), load(a.sidecar)
    lock = load(a.lock) if a.lock else None
    cycles = locked_cycles(plan, lock)
    if a.cmd == "plus":
        doc = plus_entries(plan, load(a.report), sha(a.report))
        (out / "plus.lock.json").write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
        print(json.dumps(doc["lag_delta_per_lane"]))
        return 0
    planned = dict(cycles)
    if a.lock_plus:
        cycles = apply_plus(cycles, load(a.lock_plus))
    base = load(a.base_sidecar) if a.base_sidecar else None
    scoped = scoped_table(base, side) if base else None
    if a.cmd == "carry":
        res = carry(plan, side, lock)
        (out / "carry.json").write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps(res))
        return 0 if res["equal"] == res["locked"] == res["cycles"] else 1
    if a.cmd == "scoped-table":
        (out / "scoped.json").write_text(json.dumps(dict(changed=scoped[1]), indent=1) + "\n")
        print(json.dumps(scoped[1]))
        return 0
    freg = {p: int(c.get("freg", 0)) for p, c in side["count_aligned"]["ports"].items()}
    floor = dict(plan, clock=dict(plan["clock"], landing_network=dict(
        plan["clock"]["landing_network"], count_aligned_cycles={p: n - freg.get(p, 0) for p, n in cycles.items()})))
    (out / "floor_plan.json").write_text(json.dumps(floor))
    for k in ("plan", "sidecar"):          # head_current_ca and the planner read plain JSON
        if getattr(a, k).endswith(".gz"):
            (out / (k + ".json")).write_text(json.dumps(plan if k == "plan" else side))
            setattr(a, k, str(out / (k + ".json")))
    if not a.regions:
        a.regions = str(out / "regions.json")
        Path(a.regions).write_text(json.dumps(dict(part_region=region_map(plan, side))))
    run = Path(a.run)
    shas = {c: sha(run / f"out_{c}" / f"arr_{c}.txt") for c in ("TT", "FF")}
    if a.reuse_solve:
        old = load(out / "report.json")
        if old["provenance"]["arrivals"] != shas or old["provenance"]["plan_sha256"] != sha(a.plan):
            raise SystemExit("count_align: --reuse-solve: the solve in --out was made from other arrivals / another plan")
        err = old.get("solver_error")
    else:
        err = run_solver(a, out / "floor_plan.json", a.plan_extra.split())
    prov = dict(tool="tools/diecomp/count_align.py", tool_sha256=sha(__file__), mode=a.mode,
                solver_sha256={n: sha(TOOLS / n) for n in ("die_plan/count_align_plan.py", "die_plan/count_align_bind.py",
                                                           "s81_head/head_current_ca.py", "s81_head/landed_phase_ocv.py")},
                plan_sha256=sha(a.plan), sidecar_sha256=sha(a.sidecar), regions_sha256=sha(a.regions),
                lock_plus_sha256=sha(a.lock_plus) if a.lock_plus else None, planner_extra=a.plan_extra,
                arrivals=shas,
                clock_tree_sha256=sha(run / "clk" / "tree.json"), core_latency_ps={"TT": a.core_tt, "FF": a.core_ff})
    summary = None
    if (out / "ca" / "plan.json").is_file():
        summary = load(out / "ca" / "plan.json")["summary"]
    rep = dict(provenance=prov, locked_crossings=len(cycles), solver_error=err)
    if summary:
        rep["planner"] = {k: summary.get(k) for k in ("crossings", "fail", "below_100ps", "worst_margin_lo_ps",
                                                     "worst_margin_lo_port", "worst_margin_hi_ps", "worst_margin_hi_port")}
        sp = summary.get("seam_pad_rules") or {}
        rep["floor"] = dict(floor_ports=sp.get("floor_ports"), raised=sp.get("raised"), no_depth=sp.get("no_depth"),
                            skipped_tree=sp.get("skipped_tree"))
    bind = load(out / "ca" / "bind.json") if (out / "ca" / "bind.json").is_file() else None
    if bind:
        got = {p: int(c["sched_lat"]) for p, c in bind["ports"].items()}
        rep["compare"] = dict(solved=len(got), equal=sum(got.get(p) == n for p, n in cycles.items()),
                              rises={p: [n, got[p]] for p, n in cycles.items() if p in got and got[p] > n},
                              drops={p: [n, got[p]] for p, n in cycles.items() if p in got and got[p] < n},
                              missing=sorted(set(cycles) - set(got)), extra=sorted(set(got) - set(cycles)))
        rep["provenance"]["bind_sha256"] = sha(out / "ca" / "bind.json")
        if scoped:
            rep["changed"] = [dict(r, solved={k: bind["ports"][r["port"]].get(k) for k in
                                              ("K", "depth", "sched_lat", "d_lo_ps", "d_hi_ps", "margin_lo_ps",
                                               "margin_hi_ps")}) for r in scoped[1]]
        c = rep["compare"]
        bad = set(c["rises"])
        if a.mode == "scoped" and a.baseline_report:
            was = load(a.baseline_report)["compare"]["rises"]
            ch = {r["port"] for r in scoped[1]}
            bad = {p for p, v in c["rises"].items() if p in ch or was.get(p) != v}
            c["rises_in_baseline"] = sorted(set(c["rises"]) - bad)
            rep["provenance"]["baseline_report_sha256"] = sha(a.baseline_report)
        c["rises_blocking"] = sorted(bad)
        consistent = not (bad or c["missing"] or c["extra"])
        rep["lane_latency_consistent"] = not (c["rises"] or c["missing"] or c["extra"])
        rep["lock_written"] = consistent
        rep["compare"]["rise_endpoints"] = {p: [bind["ports"][p].get("src_part"), bind["ports"][p].get("dst_part")]
                                            for p in c["rises"]}
        if consistent:
            if a.mode == "full":
                ports = {p: {k: bind["ports"][p][k] for k in ("K", "depth", "sched_lat", "freg")} for p in sorted(got)}
                parts = lock_parts(plan, side, bind["parts"])
                tree = dict(root=bind["root"], regions={v["region"]: bind["regions"].get(v["region"], {})
                                                        for v in parts.values()})
            else:
                ports, parts, tree = scoped[0], lock_parts(plan, side, side["count_aligned"]["parts"]), {}
            newlock = dict(lock or {}, sched_lat={p: int(ports[p]["sched_lat"]) for p in sorted(ports)},
                           K={p: int(ports[p]["K"]) for p in sorted(ports)},
                           depth={p: int(ports[p]["depth"]) for p in sorted(ports)}, parts=parts, generated=prov, **tree)
            newlock.setdefault("schema", "diecomp.lock.count_align.v0")
            (out / "count_align.lock.json").write_text(json.dumps(newlock, indent=0, sort_keys=True) + "\n")
            applied = copy.deepcopy(load(a.plan))
            applied["clock"]["landing_network"]["count_aligned_cycles"] = {p: newlock["sched_lat"][p] for p in cycles}
            same = applied["clock"]["landing_network"]["count_aligned_cycles"] == planned
            rep["applied_plan"] = dict(cycles_changed=sum(newlock["sched_lat"][p] != n for p, n in planned.items()))
            if not same:
                (out / "plan_count_align.json").write_text(json.dumps(applied))
    (out / "report.json").write_text(json.dumps(rep, indent=1) + "\n")
    short = {k: v for k, v in rep.items() if k != "provenance"}
    if "compare" in short:
        short["compare"] = {k: (len(v) if isinstance(v, (dict, list)) else v) for k, v in short["compare"].items()}
    print(json.dumps(short)[:4000])
    return 0 if bind and rep.get("lock_written") and not err else 1


if __name__ == "__main__":
    sys.exit(main())

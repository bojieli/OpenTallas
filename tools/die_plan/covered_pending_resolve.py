#!/usr/bin/env python3
"""covered_pending_resolve.py -- resolve the PENDING-COVERED record of a --defer-covered hard-core move (DEFER-COVERED 12-22,
KV-PV-REBUILD / COORD GO; OWNER 11-28 "build/extend tooling instead of hand-seating").

apply_hard_core_move_override.py --defer-covered writes a moved plan whose new footprints still cover explicit fixed points (taps,
landing reader / writer START stages, internal-station sites) and marks it with a top-level pending_covered record; plan_gate_pre
FAILs PENDING-COVERED on it.  This tool is the only step that removes that record, and only after it has verified the repair.

    covered_pending_resolve.py run    PLAN --before BEFORE.json --out OUT.json [--station-ops OPS.json] [--work DIR] [--tree T]
    covered_pending_resolve.py verify PLAN --before BEFORE.json [--out OUT.json] [--tree T]

BEFORE is the plan the move started from (its sha256 must equal pending_covered.before_sha256).

run: the repair chain, in this order, each step only when an item of its class is pending, each a subprocess of the tool beside
this file, every intermediate plan in --work (default PLAN's folder, named <OUT name>.<k>_<class>.json):
  1 taps         added_tap_recentre.py PLAN --out W1 --types T --covered-from BEFORE (COVERED-TAP-1129: re-site the covered
                 taps from the sinks they served on BEFORE); rc != 0 stops the chain;
  2 start stages kv_start_corridor_event.py start W1 W2 REPORT --types T (re-derive landing_reader_start / writer_start on the
                 MOVED macros);
  3 stations     station_move.py W2 W3 --ops OPS.json (--station-ops: the caller states where each covered station goes; a
                 pending station with no --station-ops refuses -- a station target is a design choice, not derived here).
  then verify on the chain's last plan.
verify (also run's last step): the plan's pending_covered record is intact (its id = sha256 of the record body), BEFORE is the
plan it names, and against BEFORE, for type T:
  CORES   every moved core sits at its recorded new_rect_um (BEFORE: old_rect_um): no further core edit slipped in;
  HALO    no point of the type record (every [x, y] apply_hard_core_move_override.pairs scans, hard_cores excluded) lies inside a
          moved core's new footprint grown by halo_um, except a point that rode with its core (a BEFORE point strictly inside
          the core's old footprint, shifted by the core offset) -- the same verify the override applies without --defer-covered;
  TAPS    tap binding equal: schema.tap_grid names identical (same names, same order), and each tap bound to the same sink set.
          Binding = taps.assign (the Python mirror of the kit's clock_taps.tcl sink -> tap split that G0 / review use) of
          taps.sink_sites (the type's planned / binned data + control sinks), with the type's tap_max_sinks / tap_radius_um as
          added_tap_recentre.tap_sinks calls it; a sink is identified by its index in sink_sites (its record position), so a
          sink that moved with a station keeps its identity, and the sink count must be equal;
  DEPTH   reset tree depth equal (reset_tree.for_type(...)["depth"], the field reset_tree.summary reports);
  RELAYS  reset relay count equal (len(reset_tree.for_type(...)["relays"]), reset_tree.summary "relays"; P18c 735 -> 734).
Pass: OUT = the plan without pending_covered (never clobbers), plus OUT + ".resolve.json" (receipt: pending id, BEFORE / PLAN /
OUT sha256, every item resolved, invariants before / after, the chain steps).  Any failure: refuse, write no OUT, keep the
pending record, exit 1 (usage / unreadable input: 2).  An invariant that cannot be computed on either plan refuses."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # -I drops the script dir
import apply_hard_core_move_override as HC  # noqa: E402

SCHEMA = "opentallas.covered_pending_resolve.v1"
CHAIN = (("tap", "added_tap_recentre.py"), ("start_stage", "kv_start_corridor_event.py"), ("station", "station_move.py"))
EPS = 1e-6


def sha256_file(p):
    return HC.sha256_file(p)


def _clear_caches():
    """taps / reset_tree memoise per type name: drop them so BEFORE and the resolved plan are each solved on their own"""
    for mod, attr in (("taps", "_CACHE"), ("reset_tree", "_TAPS")):
        m = sys.modules.get(mod)
        if m is not None and isinstance(getattr(m, attr, None), dict):
            getattr(m, attr).clear()


def tap_binding(raw, plan_path, tn):
    """-> dict(taps=[names in port order], binding={name: [sink indices]}, sinks=n): taps.assign of taps.sink_sites onto
    schema.tap_grid, cap / radius as added_tap_recentre.tap_sinks"""
    import schema as S
    import taps as TP
    P = S.Plan(raw, plan_path)
    grid = S.tap_grid(P, tn)
    sinks = TP.sink_sites(P, tn)
    ck = P.types[tn].get("clock", {}) or {}
    cap = int(ck.get("tap_max_sinks", 1500))
    radius = float(ck.get("tap_radius_um", 200.))
    names = [str(n) for n, _x, _y in grid]
    _load, _far, asg = TP.assign([(n, float(x), float(y)) for n, x, y in grid], sinks, cap, radius, max_distance_um=radius)
    binding = {n: [] for n in names}
    for i, j in enumerate(asg):
        binding[names[j]].append(i)
    return {"taps": names, "binding": binding, "sinks": len(sinks)}


def reset_shape(raw, plan_path, tn):
    """-> dict(reset_depth, relays) of the type's solved reset tree (reset_tree.for_type, the fields reset_tree.summary reports)"""
    import schema as S
    import reset_tree as RT
    T = RT.for_type(S.Plan(raw, plan_path), tn)
    return {"reset_depth": T["depth"], "relays": len(T["relays"])}


def invariants(raw, plan_path, tn):
    _clear_caches()
    out = tap_binding(raw, plan_path, tn)
    _clear_caches()
    out.update(reset_shape(raw, plan_path, tn))
    return out


def invariant_problems(b, a):
    """the TAPS / DEPTH / RELAYS lines of BEFORE invariants b vs resolved invariants a"""
    out = []
    if a["taps"] != b["taps"]:
        gone, new = sorted(set(b["taps"]) - set(a["taps"])), sorted(set(a["taps"]) - set(b["taps"]))
        out.append(f"TAPS tap names differ from BEFORE: removed {gone[:8]}, added {new[:8]}"
                   + ("" if gone or new else " (same names, other order)"))
    if a["sinks"] != b["sinks"]:
        out.append(f"TAPS sink count {b['sinks']} -> {a['sinks']}: the binding cannot be compared sink by sink")
    else:
        moved = sorted(n for n in set(b["binding"]) & set(a["binding"]) if sorted(b["binding"][n]) != sorted(a["binding"][n]))
        if moved:
            out.append(f"TAPS {len(moved)} tap(s) bound to another sink set than on BEFORE: "
                       + ", ".join(f"{n} ({len(b['binding'][n])} -> {len(a['binding'][n])} sinks)" for n in moved[:8]))
    if a["reset_depth"] != b["reset_depth"]:
        out.append(f"DEPTH reset tree depth {b['reset_depth']} -> {a['reset_depth']}")
    if a["relays"] != b["relays"]:
        out.append(f"RELAYS reset relay count {b['relays']} -> {a['relays']}")
    return out


def _type_points(raw, tn):
    return HC.pairs({k: v for k, v in raw["partition_types"][tn].items() if k != "hard_cores"})


def _key(xy):
    return (round(float(xy[0]), 3), round(float(xy[1]), 3))


def halo_problems(before, raw, pc):
    """HALO: points of the resolved type inside a moved core's new footprint (+halo) that did not ride with it"""
    tn, halo = pc["type"], float(pc["halo_um"])
    rode = {}
    for m in pc["moves"]:
        old, (dx, dy) = tuple(m["old_rect_um"]), m["offset_um"]
        rode[m["inst"]] = {_key((xy[0] + dx, xy[1] + dy)) for _p, xy, _r, _i in _type_points(before, tn) if HC.inside(xy, old, 0.0)}
    out = []
    for p, xy, _r, _i in _type_points(raw, tn):
        for m in pc["moves"]:
            if HC.inside(xy, tuple(m["new_rect_um"]), halo) and _key(xy) not in rode[m["inst"]]:
                out.append(f"HALO {p} = {list(xy)} ({HC.defer_class(p) or 'other'}) lies inside the new footprint of {m['inst']} "
                           f"(+{halo} um halo)")
    return out


def core_problems(before, raw, pc):
    """CORES: every moved core at its recorded new rect in the resolved plan, at its old rect in BEFORE"""
    tn = pc["type"]
    out = []
    for side, plan, want in (("BEFORE", before, "old_rect_um"), ("PLAN", raw, "new_rect_um")):
        cores = {h["inst"]: h for h in (plan["partition_types"].get(tn) or {}).get("hard_cores") or []}
        for m in pc["moves"]:
            h = cores.get(m["inst"])
            r = HC.rect(h) if h else None
            if r is None or any(abs(u - v) > EPS for u, v in zip(r, m[want])):
                out.append(f"CORES {side}: {tn} core {m['inst']} is at {list(r) if r else None}, the record says {want} {m[want]}")
    return out


def _at(raw, tn, path):
    """the [x, y] at a pairs() path of the type, or None when the path no longer exists"""
    for p, xy, _r, _i in _type_points(raw, tn):
        if p == path:
            return list(xy)
    return None


def verify(before, before_path, raw, plan_path, before_sha=None, inv=invariants):
    """-> (problems, report).  raw: the plan carrying pending_covered (not changed).  inv(raw, plan_path, tn) is the invariant
    solver (tests inject one)."""
    pc = raw.get("pending_covered")
    if not isinstance(pc, dict):
        return ["RECORD the plan carries no pending_covered record (nothing to resolve)"], {}
    probs = []
    if pc.get("id") != HC.pending_id(pc):
        return [f"RECORD pending_covered id {str(pc.get('id'))[:12]} does not match its body (record altered)"], {}
    if before_sha is not None and before_sha != pc.get("before_sha256"):
        probs.append(f"RECORD --before sha256 {before_sha[:12]} is not the plan the move started from "
                     f"({str(pc.get('before_sha256'))[:12]})")
    tn = pc.get("type")
    if tn not in (raw.get("partition_types") or {}) or tn not in (before.get("partition_types") or {}):
        return probs + [f"RECORD type {tn} is not in both plans"], {}
    probs += core_problems(before, raw, pc)
    probs += halo_problems(before, raw, pc)
    clean = {k: v for k, v in raw.items() if k != "pending_covered"}
    rep = {"type": tn, "pending_id": pc.get("id"), "items": []}
    for d in pc.get("items") or []:
        now = _at(clean, tn, d["path"])
        rep["items"].append(dict(d, now_xy_um=now, state="resolved"))
    try:
        b = inv(before, before_path, tn)
    except Exception as e:  # noqa: BLE001 - an invariant that cannot be computed refuses, never passes
        return probs + [f"INVARIANT BEFORE could not be computed: {type(e).__name__}: {str(e)[:200]}"], rep
    try:
        a = inv(clean, plan_path, tn)
    except Exception as e:  # noqa: BLE001
        return probs + [f"INVARIANT PLAN could not be computed (a covered point still breaks the tap / reset rules?): "
                        f"{type(e).__name__}: {str(e)[:200]}"], rep
    rep["invariants"] = {"before": {k: v for k, v in b.items() if k != "binding"},
                         "after": {k: v for k, v in a.items() if k != "binding"},
                         "binding_sha256": [hashlib.sha256(json.dumps(x["binding"], sort_keys=True).encode()).hexdigest()
                                            for x in (b, a)]}
    probs += invariant_problems(b, a)
    if probs:
        for it in rep["items"]:
            it["state"] = "pending"
    return probs, rep


# ------------------------------------------------------------------------------------------------------------------------ chain
def chain_steps(pc, plan, before, work, station_ops=None, stem="resolved"):
    """-> [(class, argv, out plan)] in CHAIN order, only for the classes with a pending item; the plans are work/<stem>.<k>_<class>.json
    (work defaults to PLAN's folder, so plan-relative inputs resolve as for PLAN).  ValueError: a pending station without
    --station-ops."""
    tn = pc["type"]
    classes = {d["class"] for d in pc.get("items") or []}
    steps, cur = [], str(plan)
    for k, (cls, tool) in enumerate(CHAIN, 1):
        if cls not in classes:
            continue
        nxt = str(Path(work) / f"{stem}.{k}_{cls}.json")
        rep = str(Path(work) / f"{stem}.{k}_{cls}.report.json")
        exe = [sys.executable, "-I", str(HERE / tool)]
        if cls == "tap":
            argv = exe + [cur, "--out", nxt, "--types", tn, "--covered-from", str(before), "--report", rep]
        elif cls == "start_stage":
            argv = exe + ["start", cur, nxt, rep, "--types", tn]
        else:
            if not station_ops:
                raise ValueError("a covered station is pending: give --station-ops OPS.json (station_move ops: where each "
                                 "covered station goes)")
            argv = exe + [cur, nxt, "--ops", str(station_ops), "--receipt", rep]
        steps.append((cls, argv, nxt))
        cur = nxt
    return steps


def run_chain(steps, runner=subprocess.run, env=None):
    """-> (last plan path or None, [step records]); stops at the first step with rc != 0 or no output plan"""
    recs, last = [], None
    for cls, argv, nxt in steps:
        r = runner(argv, capture_output=True, text=True, env=env)
        rec = {"class": cls, "argv": [str(x) for x in argv], "rc": r.returncode, "out": nxt,
               "stdout_tail": (r.stdout or "")[-600:], "stderr_tail": (r.stderr or "")[-600:]}
        if r.returncode == 0 and Path(nxt).is_file():
            rec["out_sha256"] = sha256_file(nxt)
            recs.append(rec)
            last = nxt
            continue
        recs.append(rec)
        return None, recs
    return last, recs


def _load(p):
    return json.loads(Path(p).read_text())


def resolve(plan_path, before_path, out, chain=(), inv=invariants):
    """verify plan_path against before_path; on a pass write OUT (pending_covered removed) and its receipt.  -> rc"""
    raw, before = _load(plan_path), _load(before_path)
    probs, rep = verify(before, before_path, raw, plan_path, before_sha=sha256_file(before_path), inv=inv)
    for x in probs:
        print(f"   {x}", file=sys.stderr)
    if probs:
        print(f"COVERED-PENDING-RESOLVE REFUSED: {len(probs)} problem(s); pending_covered kept, nothing written", file=sys.stderr)
        return 1
    if out is None:
        print(f"COVERED-PENDING-RESOLVE VERIFY OK type={rep['type']} items={len(rep['items'])} (no --out: nothing written)")
        return 0
    pc = raw.pop("pending_covered")
    Path(out).write_text(json.dumps(raw, indent=1) + "\n")
    receipt = {"schema": SCHEMA, "tool": "covered_pending_resolve.py", "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
               "pending_id": pc["id"], "pending_record": pc, "before": str(Path(before_path).resolve()),
               "before_sha256": sha256_file(before_path), "plan": str(Path(plan_path).resolve()),
               "plan_sha256": sha256_file(plan_path), "out": str(Path(out).resolve()), "out_sha256": sha256_file(out),
               "chain": list(chain), "report": rep}
    Path(str(out) + ".resolve.json").write_text(json.dumps(receipt, indent=1) + "\n")
    print(f"COVERED-PENDING-RESOLVE OK type={rep['type']} items={len(rep['items'])} id={pc['id'][:12]} out={out} "
          f"out_sha256={receipt['out_sha256'][:12]}")
    return 0


def main(argv=None, runner=subprocess.run, inv=invariants):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("run", "verify"))
    ap.add_argument("plan")
    ap.add_argument("--before", required=True)
    ap.add_argument("--out")
    ap.add_argument("--station-ops", help="run: station_move ops for the pending stations")
    ap.add_argument("--work", help="run: folder of the intermediate plans (default PLAN's folder: plan-relative inputs resolve "
                                   "as for PLAN); names OUT-name.<k>_<class>.json")
    ap.add_argument("--tree", help="repository tree plan-relative inputs resolve under (exported as $OT_REPO_ROOT)")
    a = ap.parse_args(argv)
    if a.cmd == "run" and not a.out:
        ap.error("run needs --out")
    if a.out and Path(a.out).exists():
        print(f"COVERED-PENDING-RESOLVE REFUSED: {a.out} exists (never clobbers)", file=sys.stderr)
        return 2
    if a.tree:
        os.environ["OT_REPO_ROOT"] = str(Path(a.tree).resolve())
    try:
        raw = _load(a.plan)
        _load(a.before)
    except (OSError, ValueError) as e:
        print(f"COVERED-PENDING-RESOLVE REFUSED: cannot read input: {e}", file=sys.stderr)
        return 2
    if a.cmd == "verify":
        return resolve(a.plan, a.before, a.out, inv=inv)
    pc = raw.get("pending_covered")
    if not isinstance(pc, dict):
        print("COVERED-PENDING-RESOLVE REFUSED: the plan carries no pending_covered record", file=sys.stderr)
        return 1
    work = Path(a.work) if a.work else Path(a.plan).resolve().parent
    work.mkdir(parents=True, exist_ok=True)
    try:
        steps = chain_steps(pc, a.plan, a.before, work, a.station_ops, stem=Path(a.out).name)
        clash = [n for _c, _a, n in steps if Path(n).exists()]
        if clash:
            raise ValueError(f"intermediate plan {clash[0]} exists (never clobbers)")
    except ValueError as e:
        print(f"COVERED-PENDING-RESOLVE REFUSED: {e}", file=sys.stderr)
        return 1
    last, recs = run_chain(steps, runner=runner)
    for r in recs:
        print(f"CHAIN {r['class']}: rc {r['rc']} -> {r['out']}")
    if steps and last is None:
        print(f"COVERED-PENDING-RESOLVE REFUSED: chain step {recs[-1]['class']} failed (rc {recs[-1]['rc']}):\n"
              f"{recs[-1]['stderr_tail']}", file=sys.stderr)
        return 1
    return resolve(last or a.plan, a.before, a.out, chain=recs, inv=inv)


if __name__ == "__main__":
    sys.exit(main())

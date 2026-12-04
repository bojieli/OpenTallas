"""Apply the die lock's measured extra stages in the die compile, and report what they do to latency.

The one lag authority stays Plan.lane_latency.  An entry with lag_scope "count_align|<port>" adds min_stages cycles to
that crossing's count-aligned cycles (clock.landing_network.count_aligned_cycles); the lane tables follow from it.
Entries come from a measurement report, never from hand edits:

    lock_stages.py from-calign REPORT.json PLAN.json --lock die_lock.json            # count-align `rises`
    lock_stages.py apply PLAN.json --lock die_lock.json --tools DIR --out DIR2        # plan, lag delta,
                                                                                     # EQUIVALENCE_PENDING.json
A crossing on a credit-loop lane whose round trip has no budget left is NOT applied: it is named and left open (the
other entries are applied).  Lock shape and writer: tools/autoloop/cutreq.py (diecomp.lock.v0)."""
import argparse
import contextlib
import copy
import hashlib
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "autoloop"))
KEY = "count_align|"


class LockStageError(ValueError):
    pass


def lane_of_ports(plan):
    return {p: ln["id"] for ln in plan["lanes"] for p in ln["ports"]}


def from_calign(report, plan, lock, report_sha):
    """merge `compare.rises` {port: [locked, needed]} into the lock; idempotent per (report sha, port)"""
    import cutreq as C
    ports = {p["id"]: p for p in plan["ports"]}
    types = {p["name"]: p["type"] for p in plan["partitions"]}
    lanes = lane_of_ports(plan)
    new = copy.deepcopy(lock)
    for port, (old, need) in sorted(report["compare"]["rises"].items()):
        if port not in ports or need <= old:
            raise LockStageError(f"{port}: not a rising crossing of this plan")
        scope = KEY + port
        type_id = types[ports[port]["src"]["part"]]
        key = f"{type_id}|{scope}"
        src = dict(request_key=f"calign:{port}", iter=0, request_sha=report_sha, delta=dict(stages=need - old),
                   x_predicted=True)
        entry = dict(scope="edge", type=type_id, bundle="", lag_scope=scope, dataflow=lanes[port], min_stages=need - old,
                     access_cycles=1, rate=1, reset_stages=0, reseat=None, x_predicted=True,
                     generator=dict(tool="tools/diecomp/count_align.py", args=[]), sources=[src])
        new["entries"][key] = entry
    errs = C.check_lock(new)
    if errs:
        raise LockStageError("; ".join(errs[:5]))
    return new


def entries(lock):
    return {e["lag_scope"][len(KEY):]: e for e in lock.get("entries", {}).values() if e["lag_scope"].startswith(KEY)}


def blocked_by_loops(plan, lock, loops_record):
    """-> {port: why}: crossings on a credit-loop lane that has no round-trip budget left"""
    if not loops_record:
        return {}
    lanes = lane_of_ports(plan)
    left = {str(k): v for k, v in loops_record["kcred"]["station_budget_cycles"].items()}
    out = {}
    for port, e in entries(lock).items():
        for loop in loops_record.get("loops", []):
            on = set(loop.get("forward_lanes", {})) | set(loop.get("return_lanes", {}))
            if lanes.get(port) in on and left.get(str(loop["lane"]), 0) < e["min_stages"]:
                out[port] = (f"lane {lanes[port]} is on credit loop {loop['lane']} ({loop.get('region')}): round trip "
                             f"{loop.get('rx_rtt')} leaves {left.get(str(loop['lane']), 0)} cycles")
    return out


def apply(plan, lock, blocked=()):
    """-> (new plan, [dict(port, lane, cycles)])"""
    new = copy.deepcopy(plan)
    cac = new["clock"]["landing_network"]["count_aligned_cycles"]
    lanes = lane_of_ports(new)
    done = []
    for port, e in sorted(entries(lock).items()):
        if port in blocked:
            continue
        if port not in cac:
            raise LockStageError(f"{port}: lock entry for a crossing the plan does not count-align (stale lock)")
        cac[port] += e["min_stages"]
        done.append(dict(port=port, lane=lanes[port], cycles=e["min_stages"]))
    return new, done


def pending(done, plan_sha, consumers_missing):
    return dict(equivalence="PENDING", lane="DIECOMP/E1", plan_sha=plan_sha, lag_consumers_missing=list(consumers_missing),
                changes=[dict(kind="stage", where=f"count_align {d['port']} (lane {d['lane']})", cycles=d["cycles"])
                         for d in done])


def latency(plan, path):
    import gen
    import schema as S
    with contextlib.redirect_stdout(io.StringIO()):
        return gen.latency_table(S.Plan(copy.deepcopy(plan), path))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=("from-calign", "apply"))
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--lock", required=True)
    ap.add_argument("--tools")
    ap.add_argument("--loops", help="head_loops.py derive record of the SAME plan (blocks zero-budget crossings)")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    import cutreq as C
    try:
        if a.cmd == "from-calign":
            report, plan_path = a.inputs
            blob = Path(report).read_bytes()
            lock = C.load_lock(a.lock, "HEAD")
            new = from_calign(json.loads(blob), json.loads(Path(plan_path).read_text()), lock,
                              hashlib.sha256(blob).hexdigest())
            Path(a.lock).write_text(C.lock_text(new))
            print(json.dumps(dict(entries=len(entries(new)))))
            return 0
        sys.path[:0] = [a.tools, str(Path(a.tools).parent)]
        plan_path = Path(a.inputs[0])
        blob = plan_path.read_bytes()
        plan = json.loads(blob)
        lock = C.load_lock(a.lock, "HEAD")
        record = json.loads(Path(a.loops).read_text()) if a.loops else None
        blocked = blocked_by_loops(plan, lock, record)
        before = latency(plan, plan_path)
        new, done = apply(plan, lock, blocked)
        after = latency(new, plan_path)
        new["latency"] = dict(lanes=after)
        delta = {k: [before[k]["cycles"], after[k]["cycles"]] for k in after if before[k]["cycles"] != after[k]["cycles"]}
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "plan_locked.json").write_text(json.dumps(new, indent=1) + "\n")
        (out / "lag_delta.json").write_text(json.dumps(dict(lanes=delta, applied=done, blocked=blocked,
                                                            loops_checked=bool(record)), indent=1) + "\n")
        (out / "EQUIVALENCE_PENDING.json").write_text(json.dumps(pending(done, hashlib.sha256(blob).hexdigest(), [
            "spine / host / mesh lane calendars (no consumer for these lanes)",
            "count-align K and straps (must come from one START + count-align solve)"]), indent=1) + "\n")
        print(json.dumps(dict(applied=len(done), blocked=blocked, lanes=delta)))
        return 0
    except (LockStageError, C.CutError) as exc:
        print("lock_stages FAIL:", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())

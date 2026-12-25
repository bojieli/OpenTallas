#!/usr/bin/env python3
"""KVT-PVRST 12-01 (KV-TIMING class E): reset spine landing stages for the KV PV east pieces (kv3_pve, kv3_pv_v*e, kv3_pv_v*ne).

Cause: every PV type carries the rsync-form reset_replicate row (KV-D23-REACH: one kept chain of relay stages per consumer
core, sited by tail_copy_anchor), but the stages come from asbuilt reset_spines[].sink_stages.  The D29 cut added the "e"
pieces after that list was written, so they kept S = 2, the row was a silent no-op and one synchroniser flop drove the
reset pins of all 10 hard cores in one hop (962 um; post-place -150..-170 ps).
Row: add the missing PV types to the sink_stages entry that already holds their sibling PV pieces (S = 6, copy_depth 4).
Both halves of a PV unit then release on the same edge; no new form, no constraint change, no data latency change.
Reset RELEASE of the listed types moves +4 clocks (assert: tail_clear sync, +4 clocks), which is the siblings' schedule.
The plan is not changed; the as-built file of the PRIVATE gate fork is rewritten (never the sealed source tree).

usage: rows_kv_pvrst_spine.py IN.json OUT.json REPORT.json [ASBUILT]      (run in the gate's launch tree)
"""
import json
import os
import re
import sys
from pathlib import Path

ASBUILT = "physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json"
SEALED = "/kv-int-r4/c2/gate_lockup_1130/tree_closegate_1130/"
PV = re.compile(r"kv3_pv(e|_v\w+)?")
SPINE = re.compile(r"u_rs_ri_pv_u_g")


class RowError(ValueError):
    pass


def spine_rows(t):
    return [r for r in t.get("reset_replicate") or [] if r.get("form") == "rsync"
            and SPINE.match(str(r.get("driver_re") or r.get("driver") or "").replace("\\d+", "0"))]


def stages(spine, tn):
    for row in spine.get("sink_stages") or []:
        if any(re.fullmatch(z, tn) for z in row["types"]):
            return row["sync_stages"]
    return int(spine.get("sync_stages", 2))


def apply(plan, ab):
    """mutates the as-built dict; returns the report.  Idempotent."""
    types = {tn: t for tn, t in plan["partition_types"].items() if PV.fullmatch(tn)}
    if not types:
        raise RowError("no PV type in the plan")
    bare = sorted(tn for tn, t in types.items() if not spine_rows(t))
    if bare:
        raise RowError(f"PV type(s) without an rsync reset_replicate row: {bare}")
    spines = [s for s in ab.get("reset_spines") or [] if s.get("sink_stages")]
    if len(spines) != 1:
        raise RowError(f"expected one reset spine with sink_stages, found {len(spines)}")
    spine = spines[0]
    staged = {tn: stages(spine, tn) for tn in types}
    depth = {n for n in staged.values() if n > 2}
    if len(depth) != 1:
        raise RowError(f"staged PV types do not share one release depth: {sorted(depth)}")
    s = depth.pop()
    need = {spine_rows(types[tn])[0].get("copy_depth", 1) for tn in types}
    if len(need) != 1 or s - need.copy().pop() != 2:
        raise RowError(f"copy_depth {sorted(need)} does not match S = {s} (2 synchroniser flops + copies)")
    row = [r for r in spine["sink_stages"] if r["sync_stages"] == s and any(re.fullmatch(z, tn) for z in r["types"] for tn in types)]
    if len(row) != 1:
        raise RowError(f"expected one PV sink_stages entry at S = {s}, found {len(row)}")
    added = sorted(tn for tn, n in staged.items() if n == 2)
    row[0]["types"] = sorted(set(row[0]["types"]) | set(added))
    if any(stages(spine, tn) != s for tn in types):
        raise RowError("a PV type is still not at the family release depth")
    return {"sync_stages": s, "copy_depth": s - 2, "types_added": added, "pv_types": len(types),
            "release_added_clocks": s - 2, "data_cycles_added": 0}


def main(argv):
    inp, out, report = map(Path, argv[1:4])
    path = Path(argv[4] if len(argv) > 4 else ASBUILT).resolve()
    if SEALED in str(path):
        raise RowError(f"refusing to write the sealed source as-built {path}")
    plan = json.loads(inp.read_text())
    ab = json.loads(path.read_text())
    result = apply(plan, ab)
    tmp = path.with_name(path.name + ".pvrst")
    tmp.write_text(json.dumps(ab, indent=1) + "\n")
    os.replace(tmp, path)
    out.write_text(inp.read_text())
    result["asbuilt"] = str(path)
    report.write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

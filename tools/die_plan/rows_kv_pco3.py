#!/usr/bin/env python3
"""KV row PC-OPC-STAGE (KVT-PC-HSL 12-01): one more register stage on the slg o_pc<q> -> core group buses of every kv3_pc type.

Measured (probe of row PC-HSL v2, r8afe1e027 / r8e7d31598): the single relay flop u_d1_slg_o_pc3 of the field-core bits sits between u_slg (landing
calendar, east of the middle band) and the kvpc3_f top-face pins: 930 um + 700 um around kvpc3 for ONE flop, -177 ps at 18 endpoints into kvpc3_f.
No existing stage can move (pc3 has D = 1 on every pc type; the d1..d8 alignment stages differ per PC and per type), so the row adds ONE stage
to ALL FOUR buses o_pc0..3 (the logical port i_grp[127:0] of kvpc<q>): the four cores keep their relative alignment, the group data reach
every core one cycle later (a relay_depth row per core, priced as an internal pipe like the other core-input relay_depth stages; the relay
seats are placed along the leg by relay_mid).

usage: rows_kv_pco3.py IN OUT REPORT [--only REGEX]   (run in a die tree / launch tree)
--only (KV-RTL 12-08, OWNER example-first): apply to the kv3_pc types whose name matches REGEX; absent = every type."""
import hashlib
import json
import re
import sys
from pathlib import Path

PORT, WIDTH = "i_grp", 128      # the LOGICAL core port (qkd_kvs_pc / qkd_kvs_pc_h i_grp[127:0]); i_grp_c / i_grp_f exist only in the physical split views


def apply(plan, plan_dir=None, tab_of=None, only=None):
    done = {}
    for tn, t in sorted(plan["partition_types"].items()):
        if not tn.startswith("kv3_pc") or (only and not re.search(only, tn)):
            continue
        cores = {h["inst"]: h for h in t.get("hard_cores") or []}
        rows = t.setdefault("relay_depth", [])
        have = {(r["inst"], r["port"]) for r in rows}
        add = []
        for q in range(4):
            inst = f"kvpc{q}"
            if inst not in cores:
                raise SystemExit(f"PC-OPC-STAGE {tn}: no hard core {inst}")
            if (inst, PORT) in have:
                raise SystemExit(f"PC-OPC-STAGE {tn}: relay_depth row for {inst}.{PORT} already present")
            add.append(dict(inst=inst, port=PORT, side="sink", bits=[0, WIDTH - 1], D=1, path_um=1000.0, stages_existing=0,
                            note="KVT-PC-OPC: o_pc<q> group bus + 1 stage (all four buses, alignment kept)"))
        rows.extend(add)
        done[tn] = len(add)
    if not done:
        raise SystemExit("PC-OPC-STAGE: no kv3_pc type")
    return done


def plan_dir_of(src):
    """the plan-of-record dir that holds the core pin tables (pins/...): the plan's own dir, or, for a stacked row whose input is the
    previous row's output in a work dir, the launch tree's plan_of_record"""
    d = Path(src).resolve().parent
    if (d / "pins").is_dir():
        return d
    alt = Path.cwd() / "physical" / "die_plan" / "qwen_kvsys" / "plan_of_record"
    if (alt / "pins").is_dir():
        return alt
    return d


def main(argv):
    src, dst, rep = argv[:3]
    rest = argv[3:]
    if rest and (len(rest) != 2 or rest[0] != "--only"):
        raise SystemExit("PC-OPC-STAGE: usage IN OUT REPORT [--only REGEX]")
    only = rest[1] if rest else None
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
    raw = open(src, "rb").read()
    plan = json.loads(raw)
    done = apply(plan, only=only)
    with open(dst, "w") as f:
        json.dump(plan, f, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")
    json.dump({"row": "PC-OPC-STAGE", "base_sha256": hashlib.sha256(raw).hexdigest(), "types": done, "cycles_added": 1, "intended_drops": []},
              open(rep, "w"), indent=1)
    print(f"PC-OPC-STAGE: {len(done)} types, {sum(done.values())} relay_depth rows (+1 stage on o_pc0..3, port {PORT})")


if __name__ == "__main__":
    main(sys.argv[1:])

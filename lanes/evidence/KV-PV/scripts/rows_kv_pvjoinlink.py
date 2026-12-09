#!/usr/bin/env python3
"""rows_kv_pvjoinlink.py PLAN_IN PLAN_OUT TYPE... : pair <-> join link pipe for the side-by-side PV form (KV-PV 12-08).
For each TYPE: drop its per-port relay_depth SINK rows on the join instances and add the type to clock.core_link_pipe.types, whose
module map already puts the SAME depth on every timed input of ot_qwen_tp8_pv_join_t (ts0..ts3, sf, join_go), so the join's inputs
stay aligned.  The added cycles are declared by bind in bind_core_input_pipe.json.  Types not named are untouched."""
import json, re, sys
JOIN = "ot_qwen_tp8_pv_join_t"
def apply(plan, types):
    c = plan["clock"]["core_link_pipe"]
    mod = c["modules"][JOIN]
    assert len(set(mod.values())) == 1 and set(mod) >= {"ts0", "ts1", "ts2", "ts3", "sf", "join_go"}, mod
    rep = {}
    for t in types:
        T = plan["partition_types"][t]
        rows = T.get("relay_depth") or []
        keep = [r for r in rows if not (r.get("side") == "sink" and re.fullmatch(r"pv_u_g\d_j", r["inst"]))]
        T["relay_depth"] = keep
        if c.get("all"):
            c["except"] = [x for x in c.get("except") or [] if x != t]
        elif t not in c["types"]:
            c["types"].append(t)
        rep[t] = {"join_sink_rows_removed": len(rows) - len(keep), "relay_depth_rows_left": len(keep), "D": next(iter(mod.values()))}
    return rep
if __name__ == "__main__":
    p = json.load(open(sys.argv[1]))
    print("PVJOINLINK", json.dumps(apply(p, sys.argv[3:])))
    json.dump(p, open(sys.argv[2], "w"))

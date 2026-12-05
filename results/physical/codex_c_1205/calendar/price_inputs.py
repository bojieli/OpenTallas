"""Counterfactual stage depths at the final bus-group sinks, from the complete R5f bind."""
import argparse
import hashlib
import json
from pathlib import Path

def apply(data, broadcast, ft6):
    changed = []
    for group in data["landing"]:
        for m in group["members"]:
            lane = m["lane"]
            delta = 0
            if lane in {"L408", "L411", "L472", "L475"}:
                assert group["sink"] in {f"hst_{s}_4_{h}_g" for s in ("WS","ES") for h in (2,3)}
                assert m["sink_port"] in {"e_a", "ti_a"}
                delta = broadcast
            if lane in {"L2114", "L2463"}:
                # WEST L2192 is the first leg to pv_S_1e. L2463 carries its continuation to this sink.
                side = "ES" if lane == "L2114" else "WS"
                assert group["sink"] == f"vport_{side}_2" and m["source"] == f"slg_{side}_4.rsp"
                assert m["sink_port"] in {"in0_d","in0_epoch","in0_t","in0_valid","in0_vflag"}
                delta = ft6
            if delta:
                prior = m["landed_stages"]
                m["landed_stages"] += delta
                m["bound_stages"] += delta
                changed.append(dict(lane=lane, sink=group["sink"], port=m["sink_port"], bits=m["sink_bits"],
                                    before=prior, after=m["landed_stages"]))
    assert len(changed) == (12 if broadcast else 0)+(10 if ft6 else 0)
    return changed

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("groups",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("--broadcast",type=int,choices=(0,4),default=0)
    p.add_argument("--ft6",type=int,choices=(0,3),default=0)
    args=p.parse_args()
    raw=args.groups.read_bytes()
    data=json.loads(raw)
    changed=apply(data,args.broadcast,args.ft6)
    args.out.mkdir()
    (args.out/"bus_groups.json").write_text(json.dumps(data))
    (args.out/"overlay.json").write_text(json.dumps(dict(source_sha256=hashlib.sha256(raw).hexdigest(),changed=changed),indent=2))

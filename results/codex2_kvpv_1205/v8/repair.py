"""Reconcile the nominal input landing with the existing physical v8e edge clock.

The source-forwarded net, its tap, all existing placed pins and reset logic are
unchanged. The generator snaps both declarations to the same track.
"""
import argparse
import json
from pathlib import Path

def repair(plan):
    clock = plan["partition_types"]["kv3_pv_v8e"]["clock"]
    name = "fclk_in_ft0_i"
    edge, = (p for p in clock["edge_clocks"] if p["port"] == name)
    pin, = (p for p in clock["landing_contract"]["pins"] if p["name"] == name)
    if pin["dir"] != "in" or pin["kind"] != "clock" or edge["tap_um"] != [1074.29, 422.304]:
        raise ValueError("unexpected v8e edge clock contract")
    if pin["xy_um"] not in ([1071.7333, 422.304], edge["tap_um"]):
        raise ValueError("unexpected v8e landing pin coordinate")
    pin["xy_um"] = edge["tap_um"].copy()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    data=json.loads(args.source.read_bytes())
    repair(data)
    args.out.write_text(json.dumps(data,separators=(",",":"))+"\n")

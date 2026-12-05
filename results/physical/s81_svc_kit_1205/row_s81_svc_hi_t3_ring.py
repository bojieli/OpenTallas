"""Add the south reserve used by the December 5 S81 service hi t3 placement."""
import argparse
import json
from pathlib import Path

TYPE = "svc_hi_dsdv_svc_rs__t3"
BUS = "attnh_i0"
BASE = [[384.48, 17.28, 495.72, 30.24], [479.412, 171.396, 543.24, 211.68]]
SOUTH = [518.4, 17.28, 781.92, 60.48]


def crosses(box):
    return (SOUTH[0] < box[2] and box[0] < SOUTH[2]
            and SOUTH[1] < box[3] and box[1] < SOUTH[3])


def expand(plan):
    typ = plan["partition_types"][TYPE]
    contract = typ["clock"]["landing_contract"]
    band = contract["bands"][BUS]
    sources = [s for s in contract["collector_local_sources"] if s["name"] == BUS]
    if len(sources) != 1 or sources[0]["band"] != band or band["ring_place"] != "ff":
        raise ValueError("collector source and FF ring contracts must match")
    if band["rects_um"] not in (BASE, [*BASE, SOUTH]):
        raise ValueError("unrecognized attnh_i0 reserve")
    if typ["outline_um"] != [1123.2, 2747.52]:
        raise ValueError("unrecognized service tile outline")
    for inst in typ["hard_cores"] + typ["contents"]:
        x, y = inst["origin_um"]
        w, h = inst["outline_um"]
        if crosses([x, y, x + w, y + h]):
            raise ValueError(f"south reserve overlaps {inst['inst']}")
    for name, other in contract["bands"].items():
        if name != BUS and any(crosses(r) for r in (other.get("rects_um") or [other["rect_um"]])):
            raise ValueError(f"south reserve overlaps {name}")
    px, py = sources[0]["pin_xy_um"]
    rects = [*BASE, SOUTH]
    max_hop = max(abs(x - px) + abs(y - py) for x0, y0, x1, y1 in rects
                  for x in (x0, x1) for y in (y0, y1))
    for record in (band, sources[0]["band"]):
        record["rects_um"] = rects
        record["max_pin_to_band_hop_um"] = round(max_hop, 3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    plan = json.loads(args.input.read_bytes())
    expand(plan)
    with args.output.open("x") as stream:
        json.dump(plan, stream, indent=1)
        stream.write("\n")


if __name__ == "__main__":
    main()

import argparse
import copy
import hashlib
import json
from pathlib import Path

TYPE = "dsdv_slice_c1x_C__t5"
PLAN_SHA = "1875caac14b77e2427c6a8048dca4dd97954d87b6952ee86c184f0fe41246aa4"
RESEATS = {
    "bus:leafdn_o1": {0: [483.84, 326.16]},
    "bus:leafdn_o2": [[483.84, 266.76], [348.84, 509.76], [330.48, 779.76],
                      [349.92, 1009.8], [640.44, 1080.0], [850.5, 1166.4]],
    "bus:leafdn_o4": [[500.04, 251.64], [357.48, 492.48], [339.66, 720.36],
                      [327.24, 940.68], [561.6, 1060.56], [751.14, 1100.52],
                      [989.28, 1189.62]],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base", type=Path)
    ap.add_argument("out", type=Path)
    args = ap.parse_args()
    original = args.base.read_bytes()
    if hashlib.sha256(original).hexdigest() != PLAN_SHA:
        ap.error("FormG2 plan bytes changed")
    plan = json.loads(original)
    typ = plan["partition_types"][TYPE]
    ops = []
    selected = []
    for index, row in enumerate(typ["internal_stations"]):
        sites = RESEATS.get(row["conn"])
        if sites is None:
            continue
        before = row["regs_um"]
        after = copy.deepcopy(before) if isinstance(sites, dict) else sites
        if isinstance(sites, dict):
            for stage, position in sites.items():
                after[stage] = position
        if len(before) != len(after):
            ap.error(f"{row['conn']} changes the station count")
        for old, (x, y) in zip(before, after):
            if old == [x, y]:
                continue
            if not 92.0 <= x <= typ["outline_um"][0] - 92.0 or not 2.0 <= y <= typ["outline_um"][1] - 2.0:
                ap.error(f"{row['conn']} bank crosses the partition boundary")
            for h in typ["hard_cores"]:
                (hx, hy), (w, hh) = h["origin_um"], h["outline_um"]
                margin = max(4.32, h.get("halo_um") or 0)
                if hx - margin < x + 90 and x - 90 < hx + w + margin and hy - margin < y < hy + hh + margin:
                    ap.error(f"{row['conn']} bank intersects {h['inst']} margin at {x},{y}")
            selected.append((row["conn"], x, y))
        ops.append({
            "op": "replace",
            "path": f"/partition_types/{TYPE}/internal_stations/{index}/regs_um",
            "old": before,
            "value": after,
        })
        row["regs_um"] = after
    if len(ops) != len(RESEATS):
        ap.error("missing a selected lane")
    for conn, x, y in selected:
        own = 0
        for row in typ["internal_stations"]:
            for rx, ry in row["regs_um"]:
                if row["conn"] == conn and (x, y) == (rx, ry):
                    own += 1
                    continue
                if abs(ry - y) < 2.16 and abs(rx - x) < 182.16:
                    ap.error(f"{conn} bank crowds {row['conn']} at {x},{y}")
        if own != 1:
            ap.error(f"bank identity is ambiguous at {x},{y}")
    args.out.mkdir(exist_ok=True)
    (args.out / "t5-xr-reseat.ops.json").write_text(json.dumps({"ops": ops}, indent=2) + "\n")
    (args.out / "t5-xr-reseat.plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

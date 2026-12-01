"""Widen v4e's 25.92 um congested join strip without moving the pins or outline."""
import json
from pathlib import Path
import sys

input_path, output_path, report_path = map(Path, sys.argv[1:4])
plan = json.loads(input_path.read_text())
type_plan = plan["partition_types"]["kv3_pv_v4e"]
if type_plan["outline_um"] != [1080.0, 1520.64]:
    raise ValueError("unexpected kv3_pv_v4e outline")

targets = {"pv__u_g1_j": 164.16, "pv__u_g3_j": 803.52}
changes = []
for macro in type_plan["hard_cores"]:
    expected_x = targets.get(macro["inst"])
    if expected_x is None:
        continue
    before = [expected_x, 604.8]
    if macro["origin_um"] != before or macro["outline_um"] != [172.8, 172.8]:
        raise ValueError(f"unexpected origin or dimensions for {macro['inst']}")
    after = [expected_x, 578.88]
    macro["origin_um"] = after
    changes.append({"instance": macro["inst"], "from_um": before, "to_um": after})

if {entry["instance"] for entry in changes} != targets.keys():
    raise ValueError("missing exact join macro")
# G0 (11-30 gate2): the lowered g1_j macro covers ft18 station stage 3; the station follows below the new macro bottom
# (-27.0 um = 100 rows). Same stage count and bits; hops 378 / 376 um (budget 405).
slot = next(s for s in type_plan["ft_slots"] if s["name"] == "ft18")
if [round(v, 3) for v in slot["regs_um"][3]] != [236.142, 603.45] or sorted(y for _x, y in slot["bit_sites_um"][2]) != [603.18, 603.45]:
    raise ValueError("unexpected ft18 stage 3")
slot["regs_um"][3] = [slot["regs_um"][3][0], round(slot["regs_um"][3][1] - 27.0, 3)]
slot["bit_sites_um"][2] = [[x, round(y - 27.0, 3)] for x, y in slot["bit_sites_um"][2]]
for a, b in zip(slot["regs_um"], slot["regs_um"][1:]):
    if abs(a[0] - b[0]) + abs(a[1] - b[1]) > 405:
        raise ValueError("ft18 hop over budget")
output_path.write_text(json.dumps(plan, separators=(",", ":")) + "\n")
report_path.write_text(json.dumps({
    "type": "kv3_pv_v4e",
    "changes": changes,
    "upper_corridor_um": {"before": 25.92, "after": 51.84},
    "lower_corridor_um": {"before": 77.76, "after": 51.84},
    "outline_delta_um": [0, 0],
    "added_cycles": 0,
}, indent=2) + "\n")

"""Check physical sender identity, coverage, receiver timing and six clock-pin measurements."""
import json
from pathlib import Path
import re

root=Path(__file__).resolve().parent
st=json.loads((root/"flat_control_stitch.json").read_text())
assert st["nets"] == st["merged_die_nets"] == 3272 and not st["skipped_multi_top"]
for corner in ("ff","tt"):
    rows=(root/f"pilot_clock_{corner}.tsv").read_text().splitlines()
    assert len(rows)==24
    groups={tuple(row.split("\t")[:4]) for row in rows if "(clock prop)" in row}
    assert len(groups)==24
    log=(root/f"old_flat_{corner}.log").read_text()
    assert "HIERARCHY_COMPLETE" in log and "SO PERIOD clk 833.000000" in log
    mode="min" if corner=="ff" else "max"
    for side,v in zip("ew",((55.574,56.158) if corner=="ff" else (441.125,469.134))):
        path=log.split(f"PHYSICAL_SEAM {side} {mode} DATA\n")[1].split("PHYSICAL_SEAM")[0]
        assert re.search(r"Startpoint: u_bound\.u_u_e13/", path),path
        assert float(re.search(r"([-\d.]+)\s+slack \(",path)[1])==v
    for side,v in zip("ew",((58.809,81.430) if corner=="ff" else (359.191,389.083))):
        log=(root/f"pilot_internal_{corner}_{side}.log").read_text().split("INTERNAL "+mode+"\n")[1]
        assert float(re.search(r"([-\d.]+)\s+slack \(",log)[1])==v
print("PASS: physical sender/control and armC internal paths using parent placement-RC clock arrivals")

pilot = json.loads((root / "pilot_stitch.json").read_text())
assert pilot["nets"] == pilot["merged_die_nets"] == 4247
assert not pilot["skipped_multi_top"]
for corner, mode, data, reset in (
    ("ff", "min", (11.270, 23.491), (120.963, 144.137)),
    ("tt", "max", (342.077, 319.562), (338.397, 329.667)),
):
    log = (root / f"pilot_hier_{corner}.log").read_text()
    assert "HIERARCHY_COMPLETE" in log
    assert "SO PARASITICS parent_placement_child_extracted" in log
    assert f"SO STD_NVIOL_{mode.upper()} 0" in log
    for index, side in enumerate("ew"):
        for path_type, margins in (("DATA", data), ("RESET", reset)):
            path = log.split(f"PHYSICAL_SEAM {side} {mode} {path_type}\n")[1]
            assert float(re.search(r"([-\d.]+)\s+slack \(", path)[1]) == margins[index]
print("PASS: parent placement RC and three routed children, 4247 interface nets")

from collections import Counter
route = json.loads((root / "flat_control_route.json").read_text())
assert route["detailedroute__route__drc_errors"] == 0
raw = (root / "flat_control_final_check.rpt").read_text()
rules = Counter(re.findall(r"^violation type: (.+)$", raw, re.M))
assert rules == {"Corner Spacing": 144, "Lef58EolKeepOut": 617, "Lef58SpacingEndOfLine": 118,
                 "Metal Spacing": 136, "Min Width": 30}
print("PASS: older flat control router 0 and fresh standalone 1045")

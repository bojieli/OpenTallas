"""Verify the timing table, physical DRC records and routed flat-parent control."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
for advance, expected in {
    0: (11.01, -309.50, 0, 777, 301.63, 43.27),
    290: (-251.36, -309.50, 608, 1321, 77.88, 43.27),
}.items():
    measured = []
    for corner, fields in [
        ("ff", ["SDC_WNS_MIN", "STD_WNS_MIN", "SDC_NVIOL_MIN", "STD_NVIOL_MIN"]),
        ("tt", ["SDC_WNS_MAX", "STD_WNS_MAX"]),
    ]:
        log = (root / corner / f"advance-{advance}.log").read_text()
        assert "SO PERIOD clk 833.000000" in log
        for field in fields:
            [value] = re.findall(rf"^SO {field} ([-.\d]+)$", log, re.M)
            measured.append(float(value))
    assert tuple(measured) == expected, measured
route = json.loads((root / "wing_route.json").read_text())
assert route["detailedroute__route__drc_errors"] == 0
assert (root / "wing_final_check.rpt").read_text().count("violation type:") == 21
merged = json.loads((root / "wing_merged.json").read_text())
assert merged["new_hardcore"] == 114 and merged["new_parent"] == 0
assert merged["gating_categories"] == {"M4.S.5": 112, "V4.S.1-2-3": 2}
for corner, values in [("ff", (36.432, 54.433)), ("tt", (469.134, 473.911))]:
    log = (root / corner / "flat_control.log").read_text()
    for side, value in zip("ew", values):
        lines = log.split(f"SEAM {side} selected 776 endpoints\n")[1]
        measured = re.findall(r"\s([-.\d]+)\s+slack \(MET\)", lines)
        assert float(measured[0 if corner == "ff" else 1]) == value
print("PASS: two wing hold views and TT setup, routed flat column controls, three DRC records")

"""Check that both macro power nets reach all physical supply shapes and the clock changes the intended seam."""
import json
import re
from pathlib import Path

d = Path(__file__).resolve().parent
before, after = [json.loads((d / name).read_text()) for name in ("pg_before.json","pg_after.json")]
assert (before["macros"],before["unconnected_pin_shapes"]) == (71,228)
assert (after["macros"],after["pin_shapes"],after["unconnected_pin_shapes"]) == (71,7508,0)
for net in ("VDD","VSS"):
    a,b=after["nets"][net],before["nets"][net]
    assert a["components"] == 1
    assert a["special_wires"]-b["special_wires"] == a["special_vias"]-b["special_vias"] == 114
for c, view, expected in [
    ("ff","stitched_native",(-3.948,21.690)),
    ("ff","matched_parent",(8.155,21.690)),
    ("tt","matched_parent",(395.341,366.313)),
]:
    s = (d.parent / c / (view+".log")).read_text()
    for side,x in zip("ew",expected):
        paths = s.split("SEAM "+side+" selected 776 endpoints\n")[1]
        values = re.findall(r"\s([-.\d]+)\s+slack \((?:MET|VIOLATED)\)", paths)
        assert float(values[0 if c=="ff" else 1]) == x
print("PASS: wing supply reconnection and parent propagated-clock placement-RC controls")

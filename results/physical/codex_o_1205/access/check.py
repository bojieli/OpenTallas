"""Verify GDS coverage, paired GRT results, and expanded timing before hold repair."""
from pathlib import Path
import json
import re

d=Path(__file__).resolve().parent
geometry=json.loads((d/"corridors.json").read_text())
assert geometry["exposed_real_metal_um2"] == geometry["opened_outside_mask"] == 0
assert len(geometry["pin_open_um2"]) == 6 and min(geometry["pin_open_um2"].values()) > 0
assert geometry["rectangles"] == len((d/"corridors.tsv").read_text().splitlines()) == 29
residual=json.loads((d/"residual/corridors.json").read_text())
assert residual["rectangles"] == len((d/"residual/corridors.tsv").read_text().splitlines()) == 58
assert residual["exposed_real_metal_um2"] == residual["opened_outside_mask"] == 0
assert residual["pin_open_um2"] == geometry["pin_open_um2"]
for job, overflow in (("grt_probe",3326),("grt_fixed",2056),("residual/grt_fixed2",1794)):
    text=(d/f"{job}.log").read_text()
    assert "GRT_PROBE_COMPLETE" in text and "Routed nets: 133451" in text
    totals=re.findall(r"^Total\s+\d+\s+\d+\s+[\d.]+%\s+\d+\s*/\s*\d+\s*/\s*(\d+)",text,re.M)
    assert int(totals[-1])==overflow
for corner,mode,expected in (("ff","min",(95.179,71.547)),("tt","max",(353.707,422.546))):
    log=(d/f"grt_{corner}.log").read_text()
    assert "SO PARASITICS parent_global_route_child_extracted" in log and "HIERARCHY_COMPLETE" in log
    for side,slack in zip("ew",expected):
        path=log.split(f"PHYSICAL_SEAM {side} {mode} DATA\n")[1]
        assert float(re.search(r"([-\d.]+)\s+slack \(",path)[1])==slack
print("PASS: material coverage, paired congestion and hierarchical GRT-RC timing")

for corner,mode,values in (("ff","min",(35.456,91.472,22.167,75.087)),("tt","max",(410.328,385.767,465.807,426.595))):
    s=(d/"balanced_grt"/f"{corner}.log").read_text()
    assert "SO PARASITICS parent_balanced_global_route_child_extracted" in s and "HIERARCHY_COMPLETE" in s
    measured=[]
    for side in "ew":
        for kind in ("DATA","RESET"):
            part=s.split(f"PHYSICAL_SEAM {side} {mode} {kind}\n")[1]
            measured.append(float(re.search(r"([-\d.]+)\s+slack \(",part)[1]))
    assert tuple(measured)==values
print("PASS: balanced GRT-RC column with extracted sender and two armC wings")

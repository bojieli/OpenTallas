"""Check declared-reference and rebound timing on the same extracted wing."""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
for shift, expected in [(0,(11.01,0,24.363)), (290,(-244.65,608,314.363))]:
    s=(root/f"advance-{shift}.log").read_text()
    assert "SO PERIOD clk 833.000000" in s and "mode bound_ff clock vclk latency_ps 202.5" in s
    wns, = re.findall(r"^SO STD_WNS_MIN (\S+)$",s,re.M)
    violations, = re.findall(r"^SO STD_NVIOL_MIN (\d+)$",s,re.M)
    port, = re.findall(r"([\d.]+) *slack \(MET\)",s.split("BOUNDARY_ONLY\n")[1].split("ALL_PATHS\n")[0])
    assert (float(wns),int(violations),float(port)) == expected
pilot=root.parent/"outer_io_pilot"
assert "SO STD_NVIOL_MIN 0\n" in (pilot/"ff.log").read_text()
assert "0.002   slack (MET)" in (pilot/"ff.log").read_text()
assert "SO STD_WNS_MAX 62.65\n" in (pilot/"tt.log").read_text()
print("PASS: declared FF wing timing and placement-RC whole-column pilot")

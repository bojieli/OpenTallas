"""Record a native full signal-phase overflow when GRT-0116 prevents guide export."""
import importlib.util
import json
import sys
from pathlib import Path
p=Path("/out/source/full_signal.py")
s=importlib.util.spec_from_file_location("full_signal",p)
m=importlib.util.module_from_spec(s)
s.loader.exec_module(m)
lines=Path(sys.argv[1]).read_text(errors="replace").splitlines()
phase=next((i for i,l in enumerate(lines) if m.PHASE.match(l)),None)
if phase is None or not any("GRT-0116" in l for l in lines[phase:]):
    raise SystemExit("No complete native negative signal-phase table")
clocks,signals,reserved=map(int,m.PHASE.match(lines[phase]).groups())
tables=[tuple(map(int,t.groups())) for l in lines[phase+1:] if (t:=m.TOTAL.match(l))]
if len(tables)!=1 or not all((clocks,signals,reserved,tables[0][1],tables[0][-1])):
    raise SystemExit("Not one unambiguous nonzero full signal-phase result")
print(json.dumps({"clock_nets":clocks,"signal_nets":signals,"reserved_clock_runs":reserved,"signal_demand":tables[0][1],"signal_overflow":tables[0][-1],"route_verdict":"GRT-0116","source_table":list(tables[0])},indent=2))

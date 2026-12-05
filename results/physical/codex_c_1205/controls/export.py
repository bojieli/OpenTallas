import json
from pathlib import Path
import schema as S
import gen_phys as G
plan=Path("/srv/opentallas-scratch2/claude/KV-DIEPLAN-D/gate_d1/plan.json")
p=S.Plan(json.loads(plan.read_text()))
t="kv3_hgi"
pins=G.type_pins(p,t)
print(type(pins),len(pins))
print("straps",G.strap_pin_sites(p,t),flush=True)
Path("d1_io.tcl").write_text(G.io_tcl(p,t,pins))
Path("constraint.sdc").write_text(G.sdc(p,t,pins))
Path("core_taps_ff.sdc").write_text(G.core_tap_ff_sdc(p,t)+G.edge_clock_latency_tcl(p,t,"ff"))
p.die["period_ps"] = 1666
Path("native1666.sdc").write_text(G.sdc(p,t,pins))
Path("native1666_ff.sdc").write_text(G.core_tap_ff_sdc(p,t)+G.edge_clock_latency_tcl(p,t,"ff"))
if (hold := G.io_hold_tcl(p,t)):
    Path("io_hold.tcl").write_text(hold)

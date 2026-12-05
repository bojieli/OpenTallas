"""Bring the west-strip controls to the relocated ft6 capture and D1 parent taps.

Data and column pins are retained. M4 strip control pins allow the parent to join
the M7 forwarded-clock/reset taps just outside this strip's x=112.32 boundary.
"""
import json
from pathlib import Path
import re
import sys

kit=Path(sys.argv[1])
pins=json.loads((kit/"pins.json").read_text())
io=(kit/"io.tcl").read_text()
around = {
    "fclk_in_ft6_i": 280.992, "cland_fstart_in_ft6_i": 289.632,
    "cland_tstart_in_w":324.0,
    # D1 explicitly declares these count strap inputs are tied at the parent.
    "strap_ca_k_ft6_i":295.0, "strap_ca_pad":302.0, "strap_ca_efall":303.0,
    "rel_i":275.424, "cland_up_ready_w":310.0, "cland_up_fault_w":311.0
}
for p in pins:
    bus=p["bus"]
    if bus in ("ft6_i_i","b_ft6_o"):continue
    if bus=="clk":
        x,y=60.024,258.504
        io=io.replace("40.0080 1330.0080", f"{x:.4f} {y:.4f}")
        p.update(x=x,y=y)
        continue
    assert bus in around,bus
    bit=p["bit"]
    y0=around[bus]+(0 if bit is None else bit*0.24)
    y=round(0.024+round((y0-0.024)/0.048)*0.048,3)
    p.update(x=112.32,y=y,face="E")
    name=bus if bit is None else f"{bus}[{bit}]"
    prefix=f"place_pin -pin_name {{{name}}} "
    io,n=re.subn("^"+re.escape(prefix)+".*$",prefix+
                 f"-layer M4 -location {{112.2240 {y:.4f}}} -pin_size {{0.1920 0.0240}}",io,flags=re.M)
    assert n==1,name
(kit/'pins.json').write_text(json.dumps(pins))
(kit/'io.tcl').write_text(io)

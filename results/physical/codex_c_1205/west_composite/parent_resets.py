"""Replace the pilot reset generator with four independent R5f cutpoints in a new kit."""
import json
import re
import sys
from pathlib import Path

kit=Path(sys.argv[1])
src=kit/"rtl/kv3_hgland_w.sv"
s=src.read_text()
s=s.replace("input  wire clk, rel_i,", "input  wire clk, rr_a, rr_t10, rst_rl_204, rst_n,")
s,n=re.subn(r"    // local reset roots.*?rst_n <= rr_t10; end\n","",s,flags=re.S)
assert n==1 and "rel_i" not in s
src.write_text(s)
sdc=kit/"constraint.sdc"
sdc.write_text(sdc.read_text().replace("{rel_i cland_tstart_in_w","{rr_a rr_t10 rst_rl_204 rst_n cland_tstart_in_w"))
pins=kit/"pins.json"
data=json.loads(pins.read_text())
old=next(p for p in data if p["bus"]=="rel_i")
data.remove(old)
names=["rr_a","rr_t10","rst_rl_204","rst_n"]
# Place these local parent cutpoints in the open M4 control band below the ft6 window.
new=[dict(old,bus=name,face="W",x=0,y=round(61.464+.192*i,3),layer="M4") for i,name in enumerate(names)]
assert not any(p["layer"]=="M4" and p["x"]==0 and 61.4<p["y"]<62.2 for p in data)
pins.write_text(json.dumps(data+new))
io=kit/"io.tcl"
s,n=re.subn(r"^place_pin -pin_name \{rel_i\}.*$", "\n".join(
    f"place_pin -pin_name {{{p['bus']}}} -layer M4 -location {{0.0960 {p['y']:.4f}}} -pin_size {{0.1920 0.0240}}" for p in new),io.read_text(),flags=re.M)
assert n==1
io.write_text(s)
config=kit/"config.mk"
s=config.read_text().replace("export PRE_GLOBAL_PLACE_TCL = /work/rank_place.tcl","export PRE_GLOBAL_PLACE_TCL =")
config.write_text(s)

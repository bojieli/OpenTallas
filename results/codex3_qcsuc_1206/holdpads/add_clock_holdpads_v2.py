import json
import math
import re
from pathlib import Path

clock = Path("kit_mount/clock")
netlist = (clock/"ctree.v").read_text()
layout = (clock/"ctree.tcl").read_text()
origin = json.loads(Path("base_region.json").read_text())["origin_um"]
cell_re = re.compile(r"^  (\S+) (\S+) \(\.A\((\S+)\), \.Y\((\S+)\)\);$", re.M)
cells = {name:(master,source,sink) for master,name,source,sink in cell_re.findall(netlist)}
sites = {m[1]:(float(m[2]),float(m[3])) for m in re.finditer(
    r"^place_inst -name (\S+) -location {(\d+\.\d+) (\d+\.\d+)}", layout,re.M)}
placement = {}
new_cells = []

def add_buffer(name, kind, src, out, x, y):
    if any(abs(x-a)<1.62 and abs(y-b)<0.269 for a,b in [*sites.values(),*placement.values()]):
        raise ValueError(f"Added clock cell {name} collides at {(x,y)}")
    placement[name] = (x,y)
    new_cells.extend([f"  wire {out};",f"  {kind}_ASAP7_75t_R {name} (.A({src}), .Y({out}));"])

pads = {"clk_t45":("b104",3),"clk_t42":("b96",2),"clk_t51":("b102",1),"clk_t52":("b137",1),"clk_t69":("b148",1)}
for tap, (driver, count) in pads.items():
    previous = cells[driver][2]
    port = f"t_sl_E0_su_l1__{tap}"
    marker = f"  assign {port} = {previous};"
    if netlist.count(marker)!=1:
        raise ValueError(f"Expected one connection for {port}")
    x,y = sites[driver]
    for k in range(count):
        name=f"qc_hp_{tap}_{k}"
        out=f"qc_hp_net_{tap}_{k}"
        add_buffer(name,"BUFx4",previous,out,x+2.16*(k+1),y)
        previous=out
    netlist=netlist.replace(marker,f"  assign {port} = {previous};")

# The extracted long rn120_0 branch produced the slew failure on b120/A.
# This seat is in the outer channel above the instantiated lane-7 macro.
x,y=origin[0]+240.03,origin[1]+1378.08
assert math.isclose(x/.054,round(x/.054),abs_tol=1e-6)
assert math.isclose(y/.270,round(y/.270),abs_tol=1e-6)
_, source, sink = cells["b120"]
assert source=="rn120_0"
add_buffer("qc_rp_b120","BUFx24",source,"qc_rp_net_b120",x,y)
netlist=netlist.replace("b120 (.A(rn120_0),", "b120 (.A(qc_rp_net_b120),")
netlist=netlist.replace("endmodule","\n".join(new_cells)+"\nendmodule")
rows="\n".join(f"place_inst -name {cell} -location {{{a:.3f} {b:.3f}}} -status PLACED"
               for cell,(a,b) in placement.items())
marker="set_wire_rc -signal"
assert netlist.count("b120 (.A(qc_rp_net_b120),")==1 and layout.count(marker)==1
layout=layout.replace(marker,rows+"\n"+marker)
(clock/"ctree.v").write_text(netlist)
(clock/"ctree.tcl").write_text(layout)
Path("clock_changes.json").write_text(json.dumps({
    "source":"same placed M6 clock tree without the measured losing bypass",
    "pads":{tap:count for tap,(_,count) in pads.items()},
    "slew_repeater": "BUFx24 on rn120_0 to b120/A above lane 7",
    "physical_pin_and_station_odb_changes":False},indent=2)+"\n")

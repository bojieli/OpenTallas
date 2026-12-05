"""Compose the two captured broadcasts and the registered ft6 path in the D1 west strip."""
import json
import re
import shutil
import sys
from pathlib import Path

west, cross, a_sites, out = (Path(s).resolve() for s in sys.argv[1:])
out.mkdir()
for source in west.iterdir():
    if source.is_file() and source.suffix in (".py", ".tcl", ".mk", ".txt", ".v", ".tsv"):
        shutil.copy2(source, out/source.name)
for name in ("rtl", "macros", "nomcap_libs"):
    shutil.copytree(west/name,out/name)
for source in (cross/"macros").glob("kv_cland*"):
    shutil.copy2(source,out/"macros"/source.name)
for filename in ("ot_dp_clk_landing.sv","ot_dp_clk_landing_ca.sv","ot_meso_fifo.sv","kv3_hgi_soft_landing.sv"):
    shutil.copy2(cross/"rtl"/filename,out/"rtl"/filename)

wp = out/"rtl/kv3_hgland_w.sv"
w = wp.read_text()
c = (cross/"rtl/kv3_hgland_e.sv").read_text()
header, body = c.split(");",1)
header = header.split("module kv3_hgland_e (",1)[1].strip()
header = header.replace("input wire clk, ", "input wire ").replace(", cland_start, ft6_reader_start_1,", ",")
body = body.split("endmodule")[0].replace(".D(4)",".D(1)").replace(".ft6_reader_start_1(ft6_reader_start_1)",".ft6_reader_start_1(cland_reader_start_ft6_i_1)")
w = w.replace("output wire cland_up_ready_w, cland_up_fault_w\n);",
              "output wire cland_up_ready_w, cland_up_fault_w,\n    "+header+"\n);")
wp.write_text(w.replace("endmodule",body+"\nendmodule"))
# Reuse the same primitive definitions as the narrow ring, and add the negedge reader from the ft6 pilot.
cells = out/"rtl/hgland_cells.sv"
keep = {"ot_dp_rrelay","ot_dp_landing_relay_neg","ot_dp_landing_relay_rep_neg"}
modules = re.findall(r"^module\s+(\w+)\b.*?^endmodule",cells.read_text(),re.S|re.M)
assert keep <= set(modules)
snippets = [m[0] for m in re.finditer(r"^module\s+(\w+)\b.*?^endmodule",cells.read_text(),re.S|re.M) if m[1] in keep]
cells.write_text((cross/"rtl/hgland_cells.sv").read_text()+"\n"+"\n".join(snippets)+"\n")
tmacro=(cross/"macro_place.tcl").read_text().split("set m [[ord::get_db] findMaster")[0]
with (out/"macro_place.tcl").open("a") as f:
    f.write("\n"+tmacro)
conf=out/"config.mk"
with conf.open("a") as f:
    f.write("""
override export DESIGN_NICKNAME = codex_kv3_west_composite
override export VERILOG_FILES = $(sort $(wildcard /work/rtl/*.sv))
override export ADDITIONAL_LEFS += /work/macros/kv_cland_w1560_ew_0433f.lef
override export ADDITIONAL_LIBS += /work/macros/kv_cland_w1560_ew_0433f_tt.lib
override export TC_LIB_FILES += /work/macros/kv_cland_w1560_ew_0433f_tt.lib
override export BC_LIB_FILES += /work/macros/kv_cland_w1560_ew_0433f_ff.lib
override export SYNTH_BLACKBOXES += kv_cland_w1560_ew_0433f
""")
sdc=(cross/"constraint.sdc").read_text().replace("set_clock_uncertainty -setup 60","set_clock_uncertainty -setup 0").replace("-setup 30","-setup 0")
sdc=sdc.replace("create_clock -name vclk", "create_clock -name fclk_ft6 -period 833 [get_ports fclk_in_ft6_i]\ncreate_clock -name vclk")
sdc=sdc.replace("cland_start ft6_reader_start_1", "rel_i cland_tstart_in_w").replace("{fclk_e fclk_t}", "{fclk_e fclk_t fclk_ft6}")
sdc=sdc.replace("strap_e[*]", "strap_e[*] strap_ca_k_ft6_i[*] strap_ca_pad strap_ca_efall")
sdc+="\nset_input_delay -max 166.6 -clock fclk_ft6 [get_ports {ft6_i_i[*] cland_fstart_in_ft6_i}]\nset_input_delay -min -140.5 -clock fclk_ft6 [get_ports {ft6_i_i[*] cland_fstart_in_ft6_i}]\n"
(out/"constraint.sdc").write_text(sdc)
runner = (cross/"run.sh").read_text().replace("OT_MOD=kv3_hgland_e","OT_MOD=kv3_hgland_w")
(out/"run.sh").write_text(runner)
pins=json.loads((west/"pins.json").read_text())
for pin in pins:
    y = {"fclk_in_ft6_i":280.992, "cland_fstart_in_ft6_i":289.632}.get(pin["bus"])
    if y is not None:
        pin.update(face="I",x=112.288,y=y,layer="M7",size=[0.064,0.48])
other=json.loads((cross/"pins.json").read_text())
col={}
for p in json.loads(a_sites.read_text())["pins"]:
    match=re.fullmatch(r"(a_bt|a_be0|a_be1)_i\[(\d+)\]", p["name"])
    if match:
        assert p["x"]==0 and p["layer"]=="M4"
        col[("a_bt_o" if match[1]=="a_bt" else "a_be_o",int(match[2]) + 16*(match[1]=="a_be1"))]=p
assert len(col)==1591
for p in other:
    bus, bit=p["bus"],p["bit"]
    if bus in ("clk","cland_start","ft6_reader_start_1"):
        continue
    if (bus,bit) in col:
        p.update(face="E",x=112.32,y=col[bus,bit]["y"])
    elif p["face"]=="I":
        p.update(x=112.288)  # short parent M7 jog to the die-plan tap at x=114.464
    elif p["face"]=="E":
        p.update(x=112.32)
    pins.append(p)

# Functional bus pins have priority. Move only pilot-local taps/controls when an exact column bit occupies their site.
fixed={"a_bt_o","a_be_o","b_ft6_o","ft6_i_i","i_ectl_tN_i","i_ectl_eN_i","fclk_in_ft6_i","cland_fstart_in_ft6_i","fclk_e","fclk_t","writer_e","writer_t"}
used={}
lines=[]
for p in sorted(pins,key=lambda p:p["bus"] not in fixed):
    bus=p["bus"]
    name = bus if p["bit"] is None else f"{bus}[{p['bit']}]"
    x,y = p["x"],p["y"]
    layer,face=p["layer"],p["face"]
    occupied=used.setdefault((x,layer),set())
    iy=round(1000*y)
    while any(abs(iy-j)<48 for j in occupied):
        if bus in fixed:
            raise ValueError((name,layer,x,y))
        iy+=48
    occupied.add(iy)
    y=p["y"]=iy/1000
    if face in ("E","W"):
        cx=x+(.096 if face=="W" else -.096)
        sx,sy=.192,(.032 if layer=="M6" else .024)
    else:
        cx=x
        sx,sy=p.get("size",(.064,.48))
    lines.append(f"place_pin -pin_name {{{name}}} -layer {layer} -location {{{cx:.4f} {y:.4f}}} -pin_size {{{sx:.4f} {sy:.4f}}}")
(out/"io.tcl").write_text("\n".join(lines)+"\n")
(out/"pins.json").write_text(json.dumps(pins))
print("pins",len(pins),"broadcast_to_A",len(col))

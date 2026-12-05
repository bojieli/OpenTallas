"""Generate the two-source broadcast crossing from the obstacle and track kit."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

repo, source, dest = (Path(s).resolve() for s in sys.argv[1:])
here = Path(__file__).resolve().parent
shutil.copytree(source, dest)
rtl = dest / "rtl"
shutil.copy(here / "crossing.sv", rtl / "kv3_hgland_e.sv")
shutil.copy(here.parent / "landing/kv3_hgi_soft_landing.sv", rtl)
for name in ("ot_dp_clk_landing.sv","ot_dp_clk_landing_ca.sv","ot_meso_fifo.sv"):
    (rtl/name).write_bytes(subprocess.check_output(["git", "-C", str(repo),"show","HEAD:rtl/common/"+name]))
with (dest/"config.mk").open("a") as f:
    f.write("\noverride export VERILOG_FILES = $(sort $(wildcard /work/rtl/*.sv))\n")
    f.write("override export DESIGN_NICKNAME = codex_hgi_bound_crossing\n")
sites = json.loads((here.parent/"d1_external.json").read_text())
col = json.loads((repo/"physical/die_plan/qwen_kvsys/tiles/hgcol_o/pins_o.json").read_text())["pins"]
pins = [p for p in json.loads((dest/"pins.json").read_text()) if p["bus"] in ("clk","i_ectl_tN_i","a_bt_o")]
def put(bus,bit,layer,x,y,face):
    pins.append(dict(bus=bus,bit=bit,layer=layer,x=x,y=y,face=face))
for bus,bit,l,x,y,face in sites:
    if bus == "i_ectl_Q_N_eN":
        put("i_ectl_eN_i",bit,l,x,y,face)
for p in col:
    if m:=re.fullmatch(r"a_be_i\[(\d+)\]",p["name"]):
        put("a_be_o",int(m[1]),p["layer"],1391.04,p["y"],"E")
for name,y in [("fclk_e",646.944),("writer_e",655.584),("fclk_t",1260.384),("writer_t",1269.024)]:
    put(name,None,"M7",114.464,y,"I")
# Local ports cut the parent reset tree, strap grid, and status/epoch consumers. Their
# pilot sites are outside the two D1 payload windows. D1 geometric claims exclude these ports.
for i,name in enumerate(("cland_start","ft6_reader_start_1","rr_t19","rr_t23","rr_t31","rr_t40",
                         "rr_t63","rr_t21","rst_n_t21","rst_n_t58","t_ready","t_fault","e_ready","e_fault")):
    put(name,None,"M4",0,round(947.544+i*0.192,3),"W")
for idx,bus in enumerate(("strap_t","strap_e")):
    for i in range(6):
        put(bus,i,"M4",0,round(954.264+(idx*6+i)*0.192,3),"W")
for i,bus in enumerate(("e_epoch","t_epoch")):
    put(bus,None,"M4",1391.04,round(1380.024+i*0.192,3),"E")
lines = []
seen = set()
for p in pins:
    n=p["bus"] if p["bit"] is None else f"{p['bus']}[{p['bit']}]"
    assert n not in seen, n
    seen.add(n)
    x,y = p["x"],p["y"]
    if p["bus"]=="clk":
        x,y=88.008,1330.008
        p.update(x=x,y=y)
        sx,sy=0.048,0.48
    elif p["face"]=="I":
        sx,sy = 0.064,0.48
    else:
        x += 0.096 if p["face"]=="W" else -0.096
        sx,sy=0.192,(0.032 if p["layer"]=="M6" else 0.024)
    lines.append(f"place_pin -pin_name {{{n}}} -layer {p['layer']} -location {{{x:.4f} {y:.4f}}} -pin_size {{{sx:.4f} {sy:.4f}}}")
(dest/"io.tcl").write_text("\n".join(lines)+"\n")
(dest/"pins.json").write_text(json.dumps(pins))
assert sum(p["bus"]=="a_be_o" for p in pins)==32
assert sum(p["bus"]=="a_bt_o" for p in pins)==1559
assert sum(p["bus"]=="i_ectl_eN_i" for p in pins)==33
assert sum(p["bus"]=="i_ectl_tN_i" for p in pins)==1560
shutil.copy(here/"constraint.sdc", dest)
shutil.copy(here/"run.sh",dest)

"""Build the parent of five actual child placement abstracts, specialized for the R5f default head parameters."""
import json
import os
import re
from pathlib import Path

D=Path("/dev/shm/CODEX-C")
A=D/"hier_parent"
B=D/"hier_bound"
K=D/"hier_tiles"
(K/"rtl").mkdir(exist_ok=True,parents=True)
(K/"macros").mkdir(exist_ok=True)
for n in ["make_tracks.tcl","pdn.tcl","setRC_rcx.tcl","adder_map_dontuse.v","io.tcl","constraint.sdc"]:
    if not (K/n).exists(): os.link(B/n,K/n)
for name in ["bind_cells","ot_dp_clk_landing","ot_dp_clk_landing_ca","ot_meso_fifo","kv3_hgi_soft_landing"]:
    v=A/"rtl"/(name+".sv")
    if not (K/"rtl"/v.name).exists(): os.link(v,K/"rtl"/v.name)
s=(A/"rtl/kv3_hgi_part.sv").read_text()
loc={}
for n,x,y in re.findall(r"^place_pin -pin_name (clk(?:_[tc]\d+)?) -layer \w+ -location \{([\d.]+) ([\d.]+)\}",(K/"io.tcl").read_text(),re.M): loc[n]=float(x),float(y)
assert len(loc)==89,len(loc)
hdr=s.split("\n);",1)[0]
missing=[n for n in loc if not re.search(r"\binput\s+wire\s+"+n+r"\b",hdr)]
assert len(missing)==82
s=s.replace("    input  wire clk,", "\n".join(f"    input wire {n}," for n in missing)+"\n    input  wire clk,",1)
params=dict((n,int(v,2)) for n,v in re.findall(r"parameter \[1:0\] (S_\w+) = 2'b([01]+)",hdr))
for h in (2,3):
    for e in range(8):
        assert params[f"S_head{h}_e{e}_strap_bsel"]==e//2
        assert e%2 or params[f"S_head{h}_e{e}_strap_hid"]==h
s,count=re.subn(r"(kv3_hgcol_\w+) #\([^\n]*?\) (u_[abcd]) \(",r"\1 \2 (",s)
assert count==4
plan=[("west","kv3_hgland_w",0,[]),("a","kv3_hgcol_ea",112.32,[8,9,10,11]),
      ("b","kv3_hgcol_o",432,[0,1,6,2]),("c","kv3_hgcol_ec",751.68,[12,13,14,15]),
      ("d","kv3_hgcol_o",1071.36,[3,4,7,5])]
placement="set b [ord::get_db_block]\nset dbu [$b getDbUnitsPerMicron]\n"
clock_assign={}
for inst,mod,off,core in plan:
    lef=(K/"macros"/(mod+".lef")).read_text()
    size=re.search(r"\bSIZE\s+([\d.]+) BY ([\d.]+)",lef)
    assert (float(size[1]),float(size[2]))==((112.32 if inst=="west" else 319.68),1520.64)
    mapping={}
    clks=["clk"] if inst=="west" else ["clk","clk_t1","clk_t2","clk_t3","clk_c1","clk_c2","clk_c3","clk_c4"]
    for ck in clks:
        rect=re.search(r"\n\s*PIN "+ck+r"\s+.*?\bRECT\s+([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)",lef,re.S)
        assert rect,(inst,ck)
        x1,y1,x2,y2=map(float,rect.groups())
        xx,yy=(x1+x2)/2+off,(y1+y2)/2
        signal=(f"clk_c{core[int(ck[-1])-1]}" if ck.startswith("clk_c") else min((n for n in loc if not n.startswith("clk_c")),key=lambda n:abs(loc[n][0]-xx)+abs(loc[n][1]-yy)))
        mapping[ck]=signal
        clock_assign[f"u_{inst}.{ck}"]={"tap":signal,"pin_xy":[round(xx,4),round(yy,4)],"distance_um":round(abs(loc[signal][0]-xx)+abs(loc[signal][1]-yy),4)}
    def bind(m):
        b=m[0]
        for n,t in mapping.items():
            b,nc=re.subn(r"\."+n+r"\(clk\)",f".{n}({t})",b)
            assert nc==1, (inst,n)
        return b
    s,n=re.subn(mod+r" u_"+inst+r" \([^;]*?\);",bind,s)
    assert n==1
    placement+=f'set i [$b findInst u_{inst}]\nif {{$i eq "NULL"}} {{error "absent u_{inst}"}}\n$i setOrient R0\n$i setLocation [expr {{round({off}*$dbu)}}] 0\n$i setPlacementStatus FIRM\n'
(K/"rtl/kv3_hgi_part.sv").write_text(s)
(K/"macro_place.tcl").write_text(placement)
(K/"bound_clocks.json").write_text(json.dumps(clock_assign,indent=2)+"\n")
cfg=(A/"config.mk").read_text().replace("codex_hier_parent","codex_hier_tiles").replace("4.32 4.32 1490.40 1516.32","0 0 1494.72 1520.64").replace("MACRO_PLACE_HALO = 1 1","MACRO_PLACE_HALO = 0 0")
(K/"config.mk").write_text(cfg)

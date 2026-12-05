"""Generate a whole-parent differential harness using five common stateful head models."""
import re
from pathlib import Path
K=Path("/dev/shm/CODEX-C/hier_parent")
B=K/"bench"
B.mkdir(exist_ok=True)
oracle=Path("/srv/opentallas-scratch2/claude/KV-GRID/seed/bind/rtl/kv3_hgi_part.sv").read_text()
(B/"oracle.sv").write_text(oracle.replace("module kv3_hgi_part #","module oracle #"))
D=K.parent
(B/"ring1560.sv").write_text((D/"west_composite_bench/tb.sv").read_text().split("module tb;")[0])
hdr=oracle.split("\n);",1)[0]
ports=re.findall(r'(input|output)\s+wire\s+(?:\[(\d+):0\]\s+)?(\w+)',hdr)
s="\x60timescale 1ns/1ps\nmodule tb;\ninteger cycle=0, failures=0, valid=0;\n"
conns=[[],[]]
outs=[]
for io,hi,n in ports:
    v=f"[{hi}:0] " if hi else ""
    if io=="input":
        s+=f"reg {v}{n}=0;\n"
        if n=="clk": s+="always #5 clk=~clk;\n"
        elif n.startswith("clk_t"): s+=f"always @(clk) {n}=clk;\n"
        elif n.startswith("fclk_in_"):
            off=0.15+len(n)%9*0.25
            s+=f"initial begin #{off}; forever #5 {n}=~{n}; end\n"
        elif n.startswith("strap_ca_k"): s+=f"initial {n}=2;\n"
        for c in conns: c.append(f".{n}({n})")
    else:
        s+=f"wire {v}g_{n}, d_{n};\ninteger diff_{n}=0, active_{n}=0;\n"
        for c,prefix in zip(conns,("g_","d_")): c.append(f".{n}({prefix}{n})")
        outs.append((n,hi))
for c,m,name in zip(conns,("oracle","kv3_hgi_part"),("g","d")):
    s+=f"{m} {name} (\n"+",\n".join(c)+"\n);\n"
for n in ["ft0_i","ft2_i","ft5_i","ft6_i","i_ectl_Q_N_eN","i_ectl_Q_N_tN"]:
    hi=int(next(w for _,w,k in ports if k==n))
    s+=f"always @(posedge fclk_in_{n}) begin #0.1; cland_fstart_in_{n} <= g.cland_reader_start_{n}_4;\n"
    for i in range(0,hi+1,32):
        s+=f"    {n}[{min(i+31,hi)}:{i}] <= $urandom;\n"
    s+="end\n"
s+="""reg [1055:0] delayed6[0:2]; reg [2:0] ep6;
always @(posedge clk) begin delayed6[0]<=g_ft6_o[1055:0]; delayed6[1]<=delayed6[0]; delayed6[2]<=delayed6[1]; end
always @(posedge clk or negedge g.rst_n) if (!g.rst_n) ep6<=0; else ep6<={ep6[1:0],g_ft6_o[1056]};
always @(negedge clk) begin
    cycle++;
    arst_n <= cycle>=15 && !(cycle>=430 && cycle<468);
    ri_head2_u_score_rst_n <= cycle>=22 && !(cycle>=420 && cycle<466);
    start_i <= cycle>=24 && !(cycle>=425 && cycle<472);
    cland_tstart_in <= cycle>=55 && !(cycle>=400 && cycle<540);
    if (cycle>64) begin
"""
for n,hi in outs:
    ref=("{ep6[2],delayed6[2]}" if n=="ft6_o" else "g_"+n)
    s+=f"        if (d_{n} !== {ref}) begin diff_{n}++; if(diff_{n}<3) $display(\"DIFF %0d {n} g=%h d=%h\",cycle,{ref},d_{n}); end\n"
    s+=f"        if (!$isunknown({ref}) && {ref} != 0) active_{n}++;\n"
s+="    end\n    if (cycle==925) begin\n"
for n,hi in outs:
    s+=f"        $display(\"COMPARE {n} diffs=%0d active=%0d\",diff_{n},active_{n}); failures+=diff_{n};\n"
s+="        $display(\"TOTAL comparisons %0d failures %0d\",cycle-64,failures); if(failures) $fatal; $finish; end\nend\nendmodule\n"
(B/"tb.sv").write_text(s)

"""Build a tagged-word probe of the actual ECTL K-pass score join."""
from pathlib import Path
import re
import subprocess
import sys

repo, out = map(Path, sys.argv[1:])
def source(path):
    return subprocess.check_output(["git","-C",str(repo),"show","HEAD:"+path],text=True)
def between(s, start, stop):
    a=s.index(start)
    return s[a:s.index(stop,a)]
src = source("rtl/hdc/nearhbm/ot_qkd_ectl_parts.sv")
pin = between(src, "    wire [135:0]      ts_p", "    assign {t1_c")
tag = between(src, "    localparam integer SCD", "    // running max")
params = []
for key in ["LV", "KDEPTH", "LANE_D"]:
    params.append(re.search(r"    localparam integer "+key+r" = [^;]+;",src)[0])
module = """module score_join #(parameter HXK=15)(input wire clk,rc,rsc,c_g,k_issue,
 input wire [10:0] c_pidx,input wire [63:0] ts0_sc,ts1_sc,input wire [1:0] ts0_gf,ts0_sf,ts1_gf,ts1_sf,
 output reg [11:0] sc_addr,output reg sc_valid,output reg [127:0] sc_data);
 localparam HEADS=1, HD=128, ADD_LAT=7,MUL_LAT=6;
"""
rep=source("rtl/hdc/nearhbm/ot_qwen_nearhbm_attn_stack_h.sv")
rep=rep[rep.index("module ot_nhb_rep_h "):]
(out/"score.sv").write_text(module+"\n".join(params)+pin+tag+"\nendmodule\n"+rep[:rep.index("endmodule")+9]+"\n"+source("rtl/hdc/ot_hdc_delay.sv"))

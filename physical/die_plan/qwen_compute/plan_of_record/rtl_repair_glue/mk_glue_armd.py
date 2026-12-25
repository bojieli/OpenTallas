#!/usr/bin/env python3
"""QC-PIPE-RTL 12-24: glue arm D, stage 4 (on top of mk_glue_repair.py --all and mk_glue_cal23.py in OUT_DIR).
 (i)  ev_res pre-decode: the T calendar registers `ev_stage && ta[8]` (= ev_v && ev_port==0 && ev_kind[3]) in its own flops, three keep_hierarchy
      copies (result data / tok+pos / result_v+fault), same edge, same value as the combinational decode (no added latency).
 (ii) NOT built: after two GRT TT repair rounds on A the e_we -> word_q ends are gone (measured), so no config write station is needed.
 (iii) the dq_sel copies of #948 come from mk_glue_repair.py --all (already in OUT_DIR).
usage: mk_glue_armd.py OUT_DIR"""
import re,sys,os
O=sys.argv[1]
def sub(s,a,b):
    assert s.count(a)==1,(a[:60],s.count(a)); return s.replace(a,b,1)
p=os.path.join(O,'ot_qwen_d2d_cal_sysface32_rr2.sv'); m=open(p).read()
m=sub(m,'output wire [4:0] running_rep','output wire [4:0] running_rep,\n  output wire [2:0] ev_res_r')
tail='''
  // QC-PIPE-RTL 12-24 (armD i): ev_res_r[k] == (ev_v && ev_port==3'd0 && ev_kind[3]) every cycle: same edge as ev_v, same reset, three copies.
  genvar ge;
  generate for(ge=0;ge<3;ge=ge+1) begin: g_evres
    ot_qwen_evres_ff u_ff(.ck(ck),.rst_n(rst_n[0]),.fire(!halt_k[5]&&!start_k[5]&&fire),.port(cur[16:14]),.kind3(cur[13]),.q(ev_res_r[ge]));
  end endgenerate
endmodule
(* keep_hierarchy="yes" *)
module ot_qwen_evres_ff(input wire ck,rst_n,fire,input wire [2:0] port,input wire kind3,output reg q);
  always @(posedge ck or negedge rst_n) begin
    if(!rst_n) q<=1'b0; else q<=fire&&port==3'd0&&kind3;
  end
endmodule
'''
# insert the generate before the FIRST `endmodule` of the rr2 module (the helper modules follow it)
gen,helper=tail.split('\nendmodule\n',1)
i=m.index('\nendmodule'); m=m[:i]+gen.rstrip('\n')+'\nendmodule\n'+helper.rstrip('\n')+'\n'+m[i+len('\nendmodule'):]
open(p,'w').write(m)
# wrapper rr2: pass ev_res_r; new rr3 wrapper
p=os.path.join(O,'qfd_syscal_lctx3_rr2.sv'); s=open(p).read()
s=sub(s,'output wire running,fault','output wire running,fault,output wire[2:0]ev_res_r') if 'output wire running,fault\n' in s or 'output wire running,fault' in s else s
s=sub(s,'.running_rep());','.running_rep(),.ev_res_r(ev_res_r));')
open(p,'w').write(s)
cp=os.path.join(O,'qfd_sys_face_lctx3_core.sv'); c=open(cp).read()
c=sub(c,'.ev_beat(t_b), .running(t_run), .fault(t_cf));','.ev_beat(t_b), .running(t_run), .fault(t_cf), .ev_res_r(t_res_r));')
c=sub(c,'    wire [2:0]  t_p, l_p, e_p;','    wire [2:0]  t_res_r;\n    wire [2:0]  t_p, l_p, e_p;')
c=sub(c,'    wire ev_res   = ev_stage && ta[8];\n',
 '    // QC-PIPE-RTL 12-24 (armD i): registered pre-decode at the calendar (same value, same edge); the bench mutant MUT==1 keeps the combinational form\n'
 '    wire ev_res   = (MUT == 1) ? (ev_stage && ta[8]) : t_res_r[0];\n'
 '    wire ev_res_a = (MUT == 1) ? (ev_stage && ta[8]) : t_res_r[1];\n'
 '    wire ev_res_b = (MUT == 1) ? (ev_stage && ta[8]) : t_res_r[2];\n')
c=sub(c,'else if (ev_res) begin tok <=','else if (ev_res_b) begin tok <=')
c=sub(c,'            if (ev_res) begin\n                result_done','            if (ev_res_a) begin\n                result_done')
open(cp,'w').write(c); print('armd ok')

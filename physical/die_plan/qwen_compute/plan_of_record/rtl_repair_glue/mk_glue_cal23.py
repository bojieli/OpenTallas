#!/usr/bin/env python3
"""QC-PIPE-RTL 12-24: glue repair stage 3: u_cal_e and u_cal_t (NE=16 / NE=64) get five internal replicas of `running` that drive their
own advance gates and counter enables (the 17-level / 620 ps-of-buffers cone of cnt/oh/oh_b/ptr/rep/ev_*), same D function, same reset,
same edge: replica == running every cycle.  New module names *_rr2, so no counted type that shares the calendar changes.
usage: mk_glue_cal23.py COUNTED_TREE OUT_DIR   (OUT_DIR already holds qfd_sys_face_lctx3_core.sv from mk_glue_repair.py [--all])"""
import re,sys,os
T,O=sys.argv[1],sys.argv[2]
def rd(p): return open(os.path.join(T,p)).read()
cal=rd('rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_cal_sysface32.sv')
m=re.search(r'^module ot_qwen_d2d_cal_sysface32\b.*?^endmodule',cal,re.S|re.M); mod=m.group(0)
def sub(s,a,b):
    assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b,1)
mod=sub(mod,'module ot_qwen_d2d_cal_sysface32','module ot_qwen_d2d_cal_sysface32_rr2')
mod=sub(mod,'output reg running, fault','output reg running, fault,\n  output wire [4:0] running_rep')
FIRE_SRC='run_f' if "wire fire=run_f&&cnt==14'd1;" in mod else 'running'   # main with RUNDUP (#1045) names the source run_f (= running at RUNDUP=0)
mod=sub(mod,"wire fire=%s&&cnt==14'd1;"%FIRE_SRC,"wire [4:0] cnt1_r;   // one keep_hierarchy comparator per group: the fire cone is replicated, not only the flop\n  wire fire=running&&cnt1_r[0];")
mod=sub(mod,'ot_qwen_syscal32_and u_advance(.a(fire),.b(step),.y(adv[i]));',
 "// QC-PIPE-RTL 12-24: one replica of `running` per consumer group (cur 0-2 -> [2], rep/bcur 3 -> [1], cnt 4 -> [0], oh -> [3], oh_b -> [4])\n"
 "    wire ra=(i<3)?running_rep[2]:(i==3)?running_rep[1]:(i==4)?running_rep[0]:(((i-5)%2==0)?running_rep[3]:running_rep[4]);\n"
 "    wire cb=(i<3)?cnt1_r[2]:(i==3)?cnt1_r[1]:(i==4)?cnt1_r[0]:(((i-5)%2==0)?cnt1_r[3]:cnt1_r[4]);\n    ot_qwen_syscal32_and3 u_advance(.a(ra),.b(cb),.c(step),.y(adv[i]));")
mod=sub(mod,"else if(!halt_k[4]&&%s&&cnt!=1) cnt<=cnt-1'b1;"%FIRE_SRC,"else if(!halt_k[4]&&running_rep[0]&&cnt!=1) cnt<=cnt-1'b1;")
mod=sub(mod,"else if(!halt_k[3]&&fire&&rep!=0)","else if(!halt_k[3]&&(running_rep[1]&&cnt1_r[1])&&rep!=0)")
tail='''
  // QC-PIPE-RTL 12-24: rr2 replaces the fire/cnt source itself; it is proved at RUNDUP=0 only, RUNDUP!=0 does not elaborate (undefined module).
  generate if(RUNDUP!=0) begin: g_rr2_needs_rundup0
    ot_qwen_rr2_requires_RUNDUP_0 u_guard();
  end endgenerate
  // QC-PIPE-RTL 12-24: five replicas of `running` (same D, same reset, same edge: running_rep[i]==running every cycle; induction from reset).
  genvar gr;
  generate for(gr=0;gr<5;gr=gr+1) begin: g_cnt1
    ot_qwen_cnt1_cmp u_c(.cnt(cnt),.y(cnt1_r[gr]));
  end endgenerate
  generate for(gr=0;gr<5;gr=gr+1) begin: g_run_rep
    ot_qwen_run_rep_ff2 u_ff(.ck(ck),.rst_n(rst_n[0]),.halt(halt_k[5]),.start(start_k[5]),.clr(fire&&rep==0&&cur[17]),.q(running_rep[gr]));
  end endgenerate
endmodule
(* keep_hierarchy="yes" *)
module ot_qwen_run_rep_ff2(input wire ck,rst_n,halt,start,clr,output reg q);
  always @(posedge ck or negedge rst_n) begin
    if(!rst_n) q<=1'b0;
    else if(halt) q<=1'b0;
    else if(start) q<=1'b1;
    else if(clr) q<=1'b0;
  end
endmodule
(* keep_hierarchy="yes" *)
module ot_qwen_cnt1_cmp(input wire [13:0] cnt, output wire y);
  assign y=(cnt==14'd1);
endmodule
(* keep_hierarchy="yes" *)
module ot_qwen_syscal32_and3(input wire a,b,c, output wire y);
  assign y=a&b&c;
endmodule
'''
assert mod.rstrip().endswith('endmodule')
mod=mod.rstrip()[:-len('endmodule')].rstrip()+'\n'+tail
open(os.path.join(O,'ot_qwen_d2d_cal_sysface32_rr2.sv'),'w').write('`timescale 1ns/1ps\n'+mod)
sc=rd('rtl/qwen_sys/d2d_static_20261015/qfd_syscal_lctx3.sv')
sc=sub(sc,'module qfd_syscal_lctx3 ','module qfd_syscal_lctx3_rr2 ')
sc=sub(sc,'ot_qwen_d2d_cal_sysface32 #(','ot_qwen_d2d_cal_sysface32_rr2 #(')
sc=sub(sc,'.running(running),.fault(fault));','.running(running),.fault(fault),.running_rep());')
open(os.path.join(O,'qfd_syscal_lctx3_rr2.sv'),'w').write(sc)
cp=os.path.join(O,'qfd_sys_face_lctx3_core.sv'); core=open(cp).read()
core=sub(core,'qfd_syscal_lctx3 #(.NE(64)) u_cal_t (','qfd_syscal_lctx3_rr2 #(.NE(64)) u_cal_t (')
core=sub(core,'qfd_syscal_lctx3 #(.NE(16)) u_cal_e (','qfd_syscal_lctx3_rr2 #(.NE(16)) u_cal_e (')

# ---- ev_beat / is_hdr fan-out: the 512-bit emb_word_data select (is_hdr, fanout 496 + the calendar's ev_beat[4]) in 8 keep_hierarchy copies ----
old_w="    always @(posedge ck) emb_word_data <= is_hdr ? {496'd0, rx_payload[15:0]} : rx_payload[511:0];\n"
assert core.count(old_w)==1,'emb_word_data'
new_w=(
"    // QC-PIPE-RTL 12-24: is_hdr in 8 same-cycle copies (ot_qc_ishdr, keep_hierarchy), one per 64-bit slice: emb_word_data[i] sees the same value\n"
"    wire [7:0] is_hdr_c;\n"
"    genvar gh;\n"
"    generate for (gh = 0; gh < 8; gh = gh + 1) begin : g_ishdr\n"
"        ot_qc_ishdr #(.ROPE(ROPE)) u (.ev_embw(ev_embw), .ea6(ea[6]), .ea50(ea[5:0]), .y(is_hdr_c[gh]));\n"
"        always @(posedge ck) emb_word_data[64*gh +: 64] <= is_hdr_c[gh] ? ((gh == 0) ? {48'd0, rx_payload[15:0]} : 64'd0) : rx_payload[64*gh +: 64];\n"
"    end endgenerate\n")
core=core.replace(old_w,new_w,1)
open(os.path.join(O,'ot_qc_ishdr.sv'),'w').write("""`timescale 1ns/1ps
// QC-PIPE-RTL 12-24: is_hdr = ev_embw && ea[6] && (!ROPE || ea[5:0]==0), one keep_hierarchy copy per 64-bit slice of emb_word_data.
(* keep_hierarchy = "yes" *)
module ot_qc_ishdr #(parameter ROPE = 0) (input wire ev_embw, ea6, input wire [5:0] ea50, output wire y);
  assign y = ev_embw && ea6 && (!ROPE || ea50 == 6'd0);
endmodule
""")
open(cp,'w').write(core)
print('cal23 ok')

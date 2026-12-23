#!/bin/bash
# prove_glue_lookahead.sh COUNTED_CORE REPAIRED_CORE DQ_SEL_SV [--mutate=A|B]
# Sequential equivalence (temporal induction from reset, yosys) of the two glue look-ahead repairs against the counted core:
#   A  program-row decode: tt_pw_a / dh_prog_a with dq_sel_pw / dq_sel_dw registered copies  ==  the dq_prog && dq_idx<PW_ROWS block
#   B  tcyc: late record faults one mux from D  ==  the t_go form
# The text of every compared block is extracted from the two files (not retyped), so the proof is about the files that are built.
set -eu
OLD=${1:?}; NEW=${2:?}; SEL=${3:?}; MUT=${4:-}
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
W=$(mktemp -d /srv/opentallas-scratch2/claude/QC-PIPE-RTL/rec32/proveL.XXXXXX)
python3 -I - "$OLD" "$NEW" "$W" "$MUT" <<'PY'
import re,sys
old=open(sys.argv[1]).read(); new=open(sys.argv[2]).read(); W=sys.argv[3]; mut=sys.argv[4]
def cut(t,a,b,incl=True):
    i=t.index(a); j=t.index(b,i)+(len(b) if incl else 0); return t[i:j]
BEG='    always @(posedge ck or negedge rst_bpay) begin\n        if (!rst_bpay) begin\n            `QFD_SF_TTPW <= 75\'d0;'
ob=cut(old,BEG,'`undef QFD_SF_DHP\n'); nb=cut(new,BEG,'`undef QFD_SF_DHP\n')
ob=ob.replace('`undef QFD_SF_DHP\n',''); nb=nb.replace('`undef QFD_SF_DHP\n','')
inst=cut(new,'    wire [5:0] dq_sel_pw;','endgenerate\n    generate for (gq = 0; gq < 3')
inst+=cut(new,'    generate for (gq = 0; gq < 3','endgenerate\n')[len('    generate for (gq = 0; gq < 3'):] if False else ''
i1=new.index('    wire [5:0] dq_sel_pw;'); i2=new.index('    // program row decode payload'); inst=new[i1:i2]
if mut=='--mutate=A': nb=nb.replace('if (dq_sel_pw[4]) `QFD_SF_DHP[63:32] <= rom_qr[63:32];','if (dq_sel_pw[4]) `QFD_SF_DHP[63:32] <= rom_qr[31:0];')
a=f'''`define OT_QC_SF_PROG_RELAY
module pa(input wire ck, rst_boot, rst_bpay, rd_prog, input wire [10:0] rd_idx, input wire [63:0] rom_qr);
  localparam integer PW_ROWS = 1024;
  reg dq_prog; reg [10:0] dq_idx;
  always @(posedge ck or negedge rst_boot) if (!rst_boot) begin dq_prog <= 1'b0; dq_idx <= 11'd0; end else begin dq_prog <= rd_prog; dq_idx <= rd_idx; end
  wire [10:0] dq_cmp = dq_idx, dq_ttw = dq_idx, dq_dhw = dq_idx;
  reg [74:0] o_tt; reg [142:0] o_dh; reg [74:0] n_tt; reg [142:0] n_dh;
{ob.replace('`QFD_SF_TTPW','o_tt').replace('`QFD_SF_DHP','o_dh')}
{inst}
{nb.replace('`QFD_SF_TTPW','n_tt').replace('`QFD_SF_DHP','n_dh')}
  always @* assert(o_tt == n_tt && o_dh == n_dh);
endmodule
'''
open(W+'/pa.sv','w').write(a)
# B
def tgo(t): return re.search(r'^\s*assign t_go = .*;$',t,re.M).group(0)
oldff=re.search(r'^\s*assign face_fault_go = .*;$',old,re.M).group(0)
newff=cut(new,'    assign face_fault_go_e =','    assign tcyc_d    =').rstrip('\n'); newff+=new[new.index(newff)+len(newff):].split('\n')[0]
OT=cut(old,"            if (t_go) begin t_running_q <= 1'b1; tcyc <= 32'd0; end","tcyc <= tcyc_inc;\n            end\n")
NT=cut(new,"            if (t_go) t_running_q <= 1'b1;","tcyc <= tcyc_d;")
if mut=='--mutate=B': newff=newff.replace('assign tcyc_d    = face_fault_go_l ? tcyc_hold : tcyc_go0;','assign tcyc_d    = face_fault_go_l ? tcyc_go0 : tcyc_hold;')
ins=('input wire ck, rst, ev_end, halt, e_go, loop_go, boot_fault, prog_fault, cal_fault_go, emb_fault, prov_fault_q, rp_fault, head_tx_fault, '
     'head_mux_fault, armed_fault, go_fault, mu_hc_fault, obs_fault_q, input wire [31:0] tcyc_inc')
def mod(name,ff,body,extra):
    return f'''module {name}({ins}, output wire [31:0] tcyc_o, output wire run_o);
  reg [31:0] tcyc; reg t_running_q; wire t_go, face_fault_go;{extra}
{ff}
{tgo(old)}
  always @(posedge ck or negedge rst) begin
    if (!rst) begin t_running_q <= 1'b0; tcyc <= 32'd0; end else begin
{body}
    end
  end
  assign tcyc_o = tcyc; assign run_o = t_running_q;
endmodule
'''
b=mod('pb_old',oldff,OT,'')+mod('pb_new',newff,NT,'\n  wire face_fault_go_e, face_fault_go_l; wire [31:0] tcyc_hold, tcyc_go0, tcyc_d;')
b+=f'''module pb(input wire ck, rst, ev_end, halt, e_go, loop_go, boot_fault, prog_fault, cal_fault_go, emb_fault, prov_fault_q, rp_fault, head_tx_fault,
  head_mux_fault, armed_fault, go_fault, mu_hc_fault, obs_fault_q, input wire [31:0] tcyc_inc);
  wire [31:0] a, b; wire ra, rb;
  pb_old o(.ck(ck),.rst(rst),.ev_end(ev_end),.halt(halt),.e_go(e_go),.loop_go(loop_go),.boot_fault(boot_fault),.prog_fault(prog_fault),.cal_fault_go(cal_fault_go),.emb_fault(emb_fault),.prov_fault_q(prov_fault_q),.rp_fault(rp_fault),.head_tx_fault(head_tx_fault),.head_mux_fault(head_mux_fault),.armed_fault(armed_fault),.go_fault(go_fault),.mu_hc_fault(mu_hc_fault),.obs_fault_q(obs_fault_q),.tcyc_inc(tcyc_inc),.tcyc_o(a),.run_o(ra));
  pb_new n(.ck(ck),.rst(rst),.ev_end(ev_end),.halt(halt),.e_go(e_go),.loop_go(loop_go),.boot_fault(boot_fault),.prog_fault(prog_fault),.cal_fault_go(cal_fault_go),.emb_fault(emb_fault),.prov_fault_q(prov_fault_q),.rp_fault(rp_fault),.head_tx_fault(head_tx_fault),.head_mux_fault(head_mux_fault),.armed_fault(armed_fault),.go_fault(go_fault),.mu_hc_fault(mu_hc_fault),.obs_fault_q(obs_fault_q),.tcyc_inc(tcyc_inc),.tcyc_o(b),.run_o(rb));
  always @* assert(a == b && ra == rb);
endmodule
'''
open(W+'/pb.sv','w').write(b)
PY
for P in pa pb; do
  "$Y" -Q -q -l $W/$P.log -p "read_verilog -sv -formal $SEL $W/$P.sv; hierarchy -top $P; proc; setattr -mod -unset keep_hierarchy =*; flatten; async2sync; dffunmap; opt_clean; sat -tempinduct -prove-asserts -set-init-zero -seq 1 -verify $P" >/dev/null 2>&1 || { tail -12 $W/$P.log; echo "GLUE_LOOKAHEAD_PROOF_FAIL $P"; exit 1; }
  grep -a "Induction step proven\|SUCCESS" $W/$P.log | tail -1
  echo "GLUE_LOOKAHEAD_PROOF_PASS $P"
done

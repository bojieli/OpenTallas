#!/bin/bash
# prove_link_stages.sh [--mutate=NAME]       (S81-RTL-MAIN 2026-12-25)   OT_QC_GS_LINK == default, no added cycle.  Yosys, no bound on time (induction).
#  L1 crc    ot_qwen_crc_split_ne == (ot_qwen_crc_parallel(rf) != crc) one edge after any frame, real width 567 / 16
#  L2 land   ot_qwen_slot_land: fault, take and the data of every take equal; invariant: present, acnt equal, and mem / tag equal where present
#            (D = 16, payload cut to 8 bits, CRC compare free: the CRC is L1)
#  L3 obs    ot_qwen_status_obs_v1_state: every next state and output, arbitrary state
#  L4 ctl    ot_qwen_static_slot_ctl_s7 without OT_PAIR_ELASTIC: only crc_bad changes there; text check that nothing else does, value by L1
# Mutants (each must fail): part (one CRC part from the wrong slice), init, sel (one-hot slot off by one), wr (write without the present test),
#  rd (read mux without the hit), full (overflow without the epoch test)
set -eu
cd "$(dirname "$0")/../../.."
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}; MUT=${1:-}
W=$(mktemp -d "${TMPDIR:-/tmp}/linkgs.XXXXXX"); trap 'rm -rf "$W"' EXIT
S=rtl/qwen_sys/split_20261014; T=rtl/qwen_sys/d2d_static_20261015
cp $S/ot_qwen_crc_parallel.sv "$W/crc.sv"; cp $S/ot_qwen_slot_land.sv "$W/land.sv"; cp $T/ot_qwen_status_observers_v1.sv "$W/obs.sv"
m() { cp "$1" "$W/x"; sed -i "$2" "$1"; cmp -s "$1" "$W/x" && { echo LINK_MUTANT_NOT_APPLIED; exit 2; }; true; }
case "$MUT" in "") ;;
 --mutate=part) m "$W/crc.sv" 's/pq\[g\]<=^(d_n\[LO+:W\]&M\[LO+:W\]);/pq[g]<=^(d_n[LO+:W]\&M[0+:W]);/';;
 --mutate=init) m "$W/crc.sv" 's/\^crc_n\[b\]^INIT\[b\];/^crc_n[b];/';;
 --mutate=sel)  m "$W/land.sv" 's/<<fslot_n\[AW-1:0\]/<<(fslot_n[AW-1:0]+1)/';;
 --mutate=wr)   m "$W/land.sv" 's/fsel\[k\] && rv && !present\[k\]/fsel[k] \&\& rv/';;
 --mutate=rd)   m "$W/land.sv" 's/assign data=hit ? mem/assign data=present[es[AW-1:0]] ? mem/';;
 --mutate=full) m "$W/obs.sv" 's/|| *(obs_native\[59\]&&hfull&&same);/||(obs_native[59]\&\&hfull);/';;
 *) echo "unknown $MUT"; exit 2;; esac
fail() { [ -n "$MUT" ] && { echo "LINK_MUTANT_RED $MUT $1"; exit 0; }; echo "LINK_PROOF_FAIL $1"; grep -E "ERROR|FAIL" "$W/$1.log" | head -3; exit 1; }
run() { "$Y" -Q -q -l "$W/$1.log" -p "$2" > "$W/$1.out" 2>&1 || { grep -qE "proof did fail|FAIL!" "$W/$1.log" || { tail -3 "$W/$1.log"; echo "LINK_PROOF_BROKEN $1"; exit 3; }; fail "$1"; }; echo "LINK_$1 pass"; }
# L1: both sides are affine over GF(2) by construction (XOR of masked bits and a constant), so equality on 0 and on every unit vector of the
# 583 frame bits is equality everywhere (a SAT solver does not finish on these XOR trees)
cat > "$W/l1.sv" <<'V'
module l1; reg ck=0;reg[566:0]d=0,rd=0;reg[15:0]c=0,rc=0;wire[15:0]q;wire ne;integer i,bad=0;
 ot_qwen_crc_parallel u(.d(rd),.q(q)); ot_qwen_crc_split_ne v(.clk(ck),.d_n(d),.crc_n(c),.ne(ne));
 task t;begin #1 ck=1;rd=d;rc=c;#1 ck=0;#1 if(v.syn!==(q^rc)||ne!==(q!=rc))bad=bad+1;end endtask
 initial begin t; for(i=0;i<583;i=i+1)begin {c,d}=583'd1<<i;t;end
  for(i=0;i<2000;i=i+1)begin d={18{$random}};c=$random;t;c=q;t;end
  if(bad==0)$display("L1_PASS 584 basis vectors");else $display("proof did fail %0d",bad);$finish;end endmodule
V
iverilog -g2012 -DOT_QC_GS_LINK -o "$W/l1" "$W/crc.sv" "$W/l1.sv" && vvp -n "$W/l1" > "$W/L1_crc.log"; grep -q L1_PASS "$W/L1_crc.log" && echo "LINK_L1_crc pass" || fail L1_crc
# L2: the two forms side by side, state brought out as ports
python3 -I - "$W" <<'PY'
import re, sys, subprocess
w = sys.argv[1]; t = open(w + '/land.sv').read()
a, b = t.split('`ifdef OT_QC_GS_LINK\n'); b = b[:b.rindex('`endif')]
for tag, s, name in (('old', a, 'ot_qwen_slot_land'), ('new', b, 'ot_qwen_slot_land_gs')):
    assert s.count(f'module {name} #') == 1
    s = s.replace(f'module {name} #', f'module land_{tag} #')
    if tag == 'new': s = re.search(r'`ifndef OT_PAIR_ELASTIC_DEPTH.*?`endif\n', a, re.S)[0] + s
    s = s.replace('    output wire [3:0]    fault,', '    output wire [D-1:0] o_p, output wire [D*FW-1:0] o_m, output wire [D*6-1:0] o_t, output wire [5:0] o_a,\n    output wire [3:0]    fault,')
    s = s.replace('\nendmodule', '\n assign o_p=present; assign o_a=acnt; for(genvar z=0;z<D;z=z+1)begin assign o_m[z*FW+:FW]=mem[z]; assign o_t[z*6+:6]=tag[z]; end\nendmodule')
    open(f'{w}/land_{tag}.sv', 'w').write(s)
PY
cat > "$W/l2.sv" <<'V'
module l2(input wire ck,rst_n,eb,ab,rvn,input wire[42:0]rfn,input wire nen,input wire[7:0]re,input wire ev,input wire[5:0]es);
 reg[42:0]rf;reg rv,ne;reg[5:0]fs;                    // the control's own registers: frame, valid, CRC result, all on one edge
 always@(posedge ck)begin rf<=rfn;ne<=nen;end
 always@(posedge ck or negedge rst_n)if(!rst_n)rv<=0;else rv<=rvn;
 wire[15:0]c=ne?~rf[42:27]:rf[42:27]; wire[3:0]fa,fb;wire ta,tb;wire[7:0]da,db;wire[15:0]pa,pb;wire[127:0]ma,mb;wire[95:0]ga,gb;wire[5:0]aa,ab_;
 land_old #(.FW(8),.D(16)) a(.clk(ck),.rst_n(rst_n),.epoch_begin(eb),.epoch_abort(ab),.rv(rv),.rf(rf),.rx_crc(c),.re(re),.ev(ev),.es(es),.fault(fa),.take(ta),.data(da),.o_p(pa),.o_m(ma),.o_t(ga),.o_a(aa));
 land_new #(.FW(8),.D(16)) b(.clk(ck),.rst_n(rst_n),.epoch_begin(eb),.epoch_abort(ab),.rv(rv),.rf(rf),.crc_ne_i(ne),.fslot_n(rfn[13:8]),.re(re),.ev(ev),.es(es),.fault(fb),.take(tb),.data(db),.o_p(pb),.o_m(mb),.o_t(gb),.o_a(ab_));
 reg go; initial go=0; always@(posedge ck)go<=1;
 integer i;
 always@*if(go)begin assert(fa==fb);assert(ta==tb);if(ta)assert(da==db);assert(pa==pb);assert(aa==ab_);
  for(i=0;i<16;i=i+1)if(pa[i])begin assert(ma[i*8+:8]==mb[i*8+:8]);assert(ga[i*6+:6]==gb[i*6+:6]);end end
 always@*if(!go)assume(pa==0&&pb==0&&aa==0&&ab_==0&&!rst_n);
endmodule
V
run L2_land "read_verilog -sv -formal $W/land_old.sv $W/land_new.sv $W/l2.sv; hierarchy -top l2; proc; flatten; memory; async2sync; dffunmap; chformal -lower; opt_clean; sat -tempinduct -prove-asserts -set-assumes -verify -seq 1 -maxsteps 4"
# L3: both forms side by side; every register and output equal in one cycle -> equal in the next (outputs are compared in the same cycle)
sed 's/module ot_qwen_status_obs_v1_state(/module obs_x(output wire [92:0] o_s,/; s/^    wire ch_lo=ep_lo!=epoch16/    assign o_s={ep_lo,ep_hi,ep_id,count_lo,count_hi,ctx_seen,nat_seen,res_seen,overflow,bad_q};\n&/' "$W/obs.sv" > "$W/o.sv"
grep -c 'assign o_s=' "$W/o.sv" | grep -qx 1
pp() { "$Y" -Q -q -p "read_verilog -sv $1 $W/o.sv; hierarchy -top obs_x; proc; setattr -mod -unset keep_hierarchy =*; flatten; hierarchy -top obs_x -purge_lib; opt_clean; rename obs_x $2; select -module $2; write_rtlil -selected $W/$2.il" ; }
pp "" obs_old; pp -DOT_QC_GS_LINK obs_new
cat > "$W/l3.sv" <<'V'
module l3(input wire ck,input wire[2:0]rst_n,input wire[15:0]ep,input wire[61:0]a,input wire[46:0]b,input wire[59:0]c);
 wire[92:0]so,sn;wire[207:0]xo,xn;wire fo,fn;
 obs_old o(.o_s(so),.ck(ck),.rst_n(rst_n),.epoch16(ep),.obs_ctx(a),.obs_res(b),.obs_native(c),.snapshot(xo),.fault(fo));
 obs_new n(.o_s(sn),.ck(ck),.rst_n(rst_n),.epoch16(ep),.obs_ctx(a),.obs_res(b),.obs_native(c),.snapshot(xn),.fault(fn));
 reg go; initial go=0; always@(posedge ck)go<=1;
 always@*if(go)begin assert(so==sn);assert(xo==xn);assert(fo==fn);end else assume(so==0&&sn==0&&rst_n==0);
endmodule
V
run L3_obs "read_rtlil $W/obs_old.il; read_rtlil $W/obs_new.il; read_verilog -sv -formal $W/l3.sv; hierarchy -top l3; proc; flatten; async2sync; dffunmap; chformal -lower; opt_clean; sat -tempinduct -prove-asserts -set-assumes -verify -seq 1 -maxsteps 3"
# L4
python3 -I - $T/ot_qwen_d2d_safe7.sv <<'PY' || fail L4
import re, sys
t = open(sys.argv[1]).read(); b = t[t.index('module ot_qwen_static_slot_ctl_s7'):t.index('module ot_qwen_static_slot_link_s7')]
new = b[:]; assert b.count('OT_QC_GS_LINK') == 3 and t.count('OT_QC_GS_LINK') == 3
assert 'wire crc_bad=rv && ev && rx_crc_ne;' in b and "wire crc_bad=rv && ev && (rx_crc!==rf[PW-1-:CW]);" in b
assert '.d_n(p_rx_flit[FW+18:0]),.crc_n(p_rx_flit[PW-1-:CW])' in b and re.search(r'\n\s*rf<=p_rx_flit;', b)
PY
[ -z "$MUT" ] || { echo "LINK_MUTANT_SURVIVED $MUT"; exit 1; }
echo LINK_PROOF_PASS

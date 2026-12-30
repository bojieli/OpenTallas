#!/bin/bash
# xs4_lockstep.sh OUTDIR OLD_XS4_SV [form] (cwd = repo root): XS4-POR (12-27) old-vs-new lockstep of ot_s81sl_xs4 for a change that
# must be cycle identical: OLD_XS4_SV (e.g. git show <rev>:rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv > old.sv), its modules renamed
# ot_s81sl_xs4old*, and the tree's file get the SAME inputs on the same edge; xw_v / xw_d / fault are compared on EVERY edge (during
# reset and after a fault too).  Stimulus = xs4_equiv.sh's (tb_s81sl_xs4_equiv.sv patched): production L0 / L2 programs, late-beat
# offsets, fault injections, in-flight resets, plus dense random lookups (+dense=1 with a controller stand-in, several seeds).
# form = default | narrow (NARROW + XOUT2, the dsdv C kit form) | rdq | banks | banks_rdq | banks_kit (BANKS on the new side only;
# the old file has no BANKS code, the other defines of a form apply to both); MUT=<name> (env) adds +define+OT_S81SL_XS4_MUT_<name> to the
# NEW side only: the run must then FAIL.  Final line XS4_LOCKSTEP PASS|FAIL.
set -u; O=$(realpath -m $1); OLD=$(realpath $2); FORM=${3:-default}; mkdir -p $O
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
$V --version > $O/verilator_version.log
case "$FORM" in
  default) D="";; rdq) D="+define+OT_S81SL_XS4_RDQ";; narrow) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_XOUT2";;
  banks) D="+define+OT_S81SL_XS4_BANKS";; banks_rdq) D="+define+OT_S81SL_XS4_BANKS +define+OT_S81SL_XS4_RDQ";;
  banks_kit) D="+define+OT_S81SL_XS4_BANKS +define+OT_S81SL_XS_XBPIPE6 +define+OT_S81SL_XS_RDHOP5";;
  # c1x_kit (C1X 12-30): the form the c1x slice kits build (config.mk VERILOG_DEFINES), both sides
  c1x_kit) D="+define+OT_S81SL_XS_XBPIPE4 +define+OT_S81SL_XS_RDHOP3";;
  # kit_narrow (C1X 12-28): OLD = the c1x kit form (XBPIPE6 RDHOP5, latency 14), NEW = NARROW + XOUT3 (11 + 3 = 14); kit_narrow_x2 = control (13)
  kit_narrow) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_XOUT3 +define+OT_XSOLD_XS_XBPIPE6 +define+OT_XSOLD_XS_RDHOP5";;
  kit_narrow_x2) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_XOUT2 +define+OT_XSOLD_XS_XBPIPE6 +define+OT_XSOLD_XS_RDHOP5";;
  *) echo "unknown form $FORM"; echo "XS4_LOCKSTEP FAIL"; exit 2;;
esac
S=rtl/dsrom_sys/s81_dv/slice
CAT=results/rtl/dsrom_recovery_20261004/immutable_fullcatalog
MAC="physical/asap7_memory_macros_v2/ot_rom_4096x72_m8/ot_rom_4096x72_m8.v physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v physical/asap7_memory_macros_v2/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1.v"
OLDREN=""; case "$FORM" in kit_narrow*) OLDREN="-e s/OT_S81SL_/OT_XSOLD_/g";; esac
# old side: every module of the old file renamed, its mutant defines renamed away
sed -e 's/ot_s81sl_xs4/ot_s81sl_xs4old/g' -e 's/OT_S81SL_XS4_MUT_/OT_S81SL_XS4_OLDNOMUT_/g' $OLDREN $OLD > $O/xs4old.sv
grep -q '^module ot_s81sl_xs4old ' $O/xs4old.sv || { echo "old rename failed"; echo "XS4_LOCKSTEP FAIL"; exit 3; }
python3 - $S/test/tb_s81sl_xs4_equiv.sv $O/tb.sv <<'PY' || { echo "XS4_LOCKSTEP FAIL"; exit 3; }
import re, sys
s = open(sys.argv[1]).read()
def sub(pat, rep, n):
    global s
    s, k = re.subn(pat, rep, s, flags=re.S)
    assert k == n, (pat, k)
sub(r"ot_s81sl_xs_refm u_a \(.*?\.fault\(a_f\)\);",
    "ot_s81sl_xs4old u_a (.clk(clk), .rst_n(rst_n), .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d),\n"
    "        .is_v(is_v), .is_d(is_d), .xw_v(a_xwv), .xw_d(a_xw), .fault(a_f));", 1)
# every edge, also in reset and after a fault
sub(r"`ifdef XS_TB_XBPIPE\n        // XBPIPE: same power-up.*?`endif\n            if \(a_f !== b_f\)", "        if (cyc >= 1) begin\n            if (a_f !== b_f)", 1)
sub(r"if \(dense != 0 \|\| a_fault_at < 0 \|\| cyc <= a_fault_at \+ 4\)", "if (1)", 1)
sub(r"rst_v == 0 && ", "", 1)
open(sys.argv[2], "w").write(s)
PY
SRC="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv rtl/dsrom_sys/s81_die_bind/dsfd_sp_pq_n.sv $MAC $O/xs4old.sv $S/ot_s81sl_xs4.sv $O/tb.sv"
M=""; [ -n "${MUT:-}" ] && M="+define+OT_S81SL_XS4_MUT_$MUT"
$V --cc --exe --build -j ${J:-8} -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --x-assign 0 --x-initial 0 \
  +define+DSFD_PQ_STATIC_X2 --prefix Vxs4eq --top-module tb_s81sl_xs4_equiv --Mdir $O/obj $D $M $SRC \
  $S/test/tb_s81sl_xs4_equiv.cpp -o tb > $O/build.log 2>&1 || { echo BUILD_FAILED; grep -i error $O/build.log | head -20; echo "XS4_LOCKSTEP FAIL"; exit 3; }
ALL=1; N=0
prog() {  # name args...
  local n=$1; shift; local w=$O/p_$n
  python3 tools/s81_slice/xs_program.py --out $w "$@" > $w.log 2>&1 || { echo "PROGRAM_FAILED $n"; tail -3 $w.log; ALL=0; return 1; }
  python3 - $w <<'PY'
import sys, json
w = sys.argv[1]
out = []
for l in open(w + "/prog.txt"):
    f = l.split()
    if f[1] == "XIS":
        out.append(f"{f[0]} 0 0 0 0 0 {f[2]}")
    elif f[1] == "XG":
        out.append(f"{f[0]} 1 {f[2]} {f[3]} {f[4]} {f[5]} 0")
open(w + "/stim.txt", "w").write("\n".join(out) + "\n")
open(w + "/end.txt", "w").write(str(json.load(open(w + "/meta.json"))["end_iter"]))
PY
}
run() {  # case program plusargs...
  local n=$1 p=$2; shift 2; local w=$O/p_$p
  local end=$(cat $w/end.txt); local cyc=$((end + 40))
  case "$*" in *rstat=*) local rs=$(echo "$*" | sed 's/.*rstat=\([0-9]*\).*/\1/'); cyc=$((rs + 24 + end + 40));; esac
  (cd $w && $O/obj/tb +stim=$w/stim.txt +OT_ROM_DIR=$w +cycles=$cyc "$@" > $O/case_$n.log 2>&1)
  N=$((N + 1)); grep -q '^XS4_EQUIV PASS' $O/case_$n.log || ALL=0
  echo "XS4_CASE $n $(grep -ho '^XS4_EQUIV \(PASS\|FAIL\)' $O/case_$n.log) :: $(grep -h '^XS4_EQUIV cycles' $O/case_$n.log)"
  grep -h '^MISMATCH' $O/case_$n.log | head -2
}
L0="--stage-dir $CAT/stage0"; L2="--stage-dir $CAT/stage3"
prog L0n5  $L0 --order near --slice 5
prog L2n9  $L2 --order near --slice 9
prog L0f0  $L0 --order far --slice 0 --off 52
prog L0r15 $L0 --order rand --slice 15 --seed 7 --off 29
prog L2r3  $L2 --order rand --slice 3 --seed 11 --off 44
prog L2f12 $L2 --order far --slice 12 --off 61
prog L0r8  $L0 --order rand --slice 8 --seed 3 --off 40
prog L0m1  $L0 --order near --slice 5 --off-load 36
prog L2m1  $L2 --order rand --slice 3 --seed 11 --off 44 --off-load 43
run L0_near_s5  L0n5  +legal=1
run L0_far_s0   L0f0  +legal=1
run L0_rand_s15 L0r15 +legal=1
run L2_near_s9  L2n9  +legal=1
run L2_rand_s3  L2r3  +legal=1
run L2_far_s12  L2f12 +legal=1
run L0_rand_s8  L0r8  +legal=1 +seed=5
run L0_offm1    L0m1  +expfault=1
run L2_offm1    L2m1  +expfault=1
for k in 1 2 3 4 5 6 7; do run L0_inj$k L0n5 +inj=$k +injt=$((430 + 13 * k)); done
for k in 1 2 7; do run L2_inj$k L2n9 +inj=$k +injt=$((440 + 17 * k)); done
run L2_reset    L2n9  +legal=1 +rstat=500
run L0_reset    L0n5  +legal=1 +rstat=900
run L0_frst     L0n5  +inj=1 +injt=443 +rstat=520
for r in 37 61 333 701 1201; do run L0_reset_$r L0r8 +rstat=$r +seed=$r; done
# dense random lookups: the controller of BOTH sides replaced by one stand-in (stream heads are a hash of the edges since reset: q and
# BF heads on most edges over the FULL beat / unit range, both parities), gather beats random over the full beat range
python3 - $O $FORM <<'PY' || { echo "XS4_LOCKSTEP FAIL"; exit 3; }
import re, sys
O = sys.argv[1]
def stub(src, name, out):
    s = open(src).read()
    m = re.search(r"^module %s \(.*?^\);\n" % name, s, re.S | re.M); e = s.index("\nendmodule", m.end())
    body = '''    reg [31:0] n;
    function automatic [31:0] h(input [31:0] a, input [31:0] b);
        reg [31:0] x;
        begin x = (a * 32'h9E3779B1) ^ (b * 32'h85EBCA77); x = x ^ (x >> 15); x = x * 32'h2C1B3C6D; x = x ^ (x >> 12); x = x * 32'h297A2D39; h = x ^ (x >> 15); end
    endfunction
    reg [169:0] hq_r; reg [4:0] qc_r; reg [42:0] hb_r; reg bc_r; reg [609:0] br; reg [68:0] bv_r;
    integer k; reg [31:0] r, u; reg [33:0] hd;
    always @(posedge clk or negedge rc[0])
        if (!rc[0]) begin n <= 0; hq_r <= 0; qc_r <= 0; hb_r <= 0; bc_r <= 0; br <= 0; bv_r <= 0; fault <= 0; end
        else begin
            n <= n + 1; fault <= 0;
            if (n >= 16) begin
                r = h(n, 1); u = h(n, 2);
                hd = {(u[31] ? 16'd192 : 16'd0) + 16'(u[14:0] % 192), (u[31] ? 16'd192 : 16'd0) + 16'(u[30:16] % 192), r[5:4]};
                hq_r <= {5{hd}}; qc_r <= {5{r[1:0] != 0}}; bc_r <= r[3:2] != 0;
                for (k = 0; k < 4; k = k + 1) begin u = h(n, 10 + k); hb_r[7 + 9*k +: 9] <= (u[0] ? 9'd48 : 9'd0) + 9'(u[20:4] % 40); end
                u = h(n, 3); hb_r[6:0] <= u[6:0];
                for (k = 0; k < 19; k = k + 1) br[32*k +: 32] <= h(n, 100 + k);
                br[609:608] <= 2'(h(n, 200)); bv_r <= {5'(h(n, 201)), h(n, 202), h(n, 203)};
            end
        end
    assign hq_o = hq_r; assign qc_o = qc_r; assign hb_o = hb_r; assign hbk_o = hb_r[42:7]; assign bc_o = bc_r; assign bc_hr_o = br; assign bv_o = bv_r;
'''
    if sys.argv[2].startswith("kit_narrow"):  # q and BF heads exclusive, as in the controller
        x = "qc_r <= {5{r[1:0] != 0}}; bc_r <= r[3:2] != 0;"; assert body.count(x) == 1
        body = body.replace(x, "qc_r <= {5{r[1:0] != 0 && r[6]}}; bc_r <= r[3:2] != 0 && !r[6];")
    open(out, "w").write(s[:m.end()] + body + s[e:])
stub(O + "/xs4old.sv", "ot_s81sl_xs4old_ctl", O + "/xs4old_dense.sv")
stub("rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv", "ot_s81sl_xs4_ctl", O + "/xs4new_dense.sv")
s = open(O + "/tb.sv").read()
a = "7'($urandom % (n_gf[s] ? 24 : 12))"; assert s.count(a) == 1
s = s.replace(a, "7'($urandom % (n_gf[s] ? 80 : 96))")
open(O + "/tb_dense.sv", "w").write(s)
PY
DSRC=${SRC/"$O/xs4old.sv $S/ot_s81sl_xs4.sv $O/tb.sv"/"$O/xs4old_dense.sv $O/xs4new_dense.sv $O/tb_dense.sv"}
$V --cc --exe --build -j ${J:-8} -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --x-assign 0 --x-initial 0 \
  +define+DSFD_PQ_STATIC_X2 --prefix Vxs4eq --top-module tb_s81sl_xs4_equiv --Mdir $O/objd $D $M $DSRC \
  $S/test/tb_s81sl_xs4_equiv.cpp -o tb > $O/build_dense.log 2>&1 || { echo BUILD_FAILED; grep -i error $O/build_dense.log | head -20; echo "XS4_LOCKSTEP FAIL"; exit 3; }
dense() {  # case plusargs...
  local n=$1; shift; local w=$O/p_L0n5
  (cd $w && $O/objd/tb +stim=$w/stim.txt +OT_ROM_DIR=$w +cycles=20000 +dense=1 "$@" > $O/case_$n.log 2>&1)
  N=$((N + 1)); grep -q '^XS4_EQUIV PASS' $O/case_$n.log || ALL=0
  echo "XS4_CASE $n $(grep -ho '^XS4_EQUIV \(PASS\|FAIL\)' $O/case_$n.log) :: $(grep -h '^XS4_EQUIV cycles' $O/case_$n.log)"
  grep -h '^MISMATCH' $O/case_$n.log | head -2
}
for k in 1 2 3 4 5 6; do dense dense_$k +seed=$((100 + k)); dense dense_reset_$k +seed=$((200 + k)) +rstat=$((1500 + 977 * k)); done
echo "XS4_LOCKSTEP cases=$N"
[ $ALL = 1 ] && { echo "XS4_LOCKSTEP PASS"; exit 0; }; echo "XS4_LOCKSTEP FAIL"; exit 1

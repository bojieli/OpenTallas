#!/bin/bash
# Host exit of the head control block (HOST_EXIT, default 0).  Run from the repository root:  run.sh <output folder>
#  exit   head control and four stage receivers in a ring, host lane in, STATUS frames out: every RETURN frame reaches the host once and none is
#         sent round again; frames nobody took are reported; two RETURN frames in consecutive clocks are held, five lose one and say so.
#         Six forms must fail.
#         Token results every 3 to 7 clocks in every phase must not cost a STATUS frame.
#  equal  HOST_EXIT 0 and 1 side by side on 44,000 random ring words other than host frames: all outputs the same in every clock
set -u; D=$(cd "$(dirname "$0")" && pwd); O=$1; V=${VERILATOR:-verilator}; mkdir -p "$O"
H=rtl/dsrom_sys/s81_head; R=rtl/dsrom_sys/s81_dv/hostb; M=rtl/dsrom_sys/mtp
S=physical/die_plan/s81/bind/source_modules/portfix178/dsdv_hostb_stage_hbc.sv
cat > "$O/mem.sv" <<'V'
module ot_sram_1r1w_64x512_m1_r2c2_p192_mir(input wire clk,input wire r_ce_in,input wire [5:0] r_addr_in,output reg [511:0] rd_out,input wire w_ce_in,input wire [5:0] w_addr_in,input wire [511:0] wd_in,w_mask_in,input wire [1:0] rr_en,input wire [11:0] rr_addr,input wire [1:0] cr_en,input wire [17:0] cr_sel);
 reg [511:0] m[0:63];always@(posedge clk)begin if(r_ce_in)rd_out<=m[r_addr_in];if(w_ce_in)m[w_addr_in]<=(m[w_addr_in]&~w_mask_in)|(wd_in&w_mask_in);end
endmodule
V
C="rtl/lib/ot_reset_sync.sv $R/dsdv_hostb_hold.sv $R/dsdv_hostb_crc512.sv $R/dsdv_hostb_rx.sv $R/dsdv_hostb_tx.sv $R/dsdv_hostb_stage.sv $R/dsdv_hostb_return.sv $R/dsdv_hbc1_loader.sv $R/dsdv_hbc1_affine_book.sv $R/dsdv_hbc1_loader_id.sv $S"
P="$H/ot_s81hd_elem.sv $H/ot_s81hd_spo.sv $H/ot_s81hd_static_issue.sv $H/ot_s81hd_util.sv $O/mem.sv $H/ot_s81hd_host276.sv $H/ot_s81hd_beat_link.sv $H/ot_s81hd_best64.sv $H/ot_s81hd_mesh_ep_core.sv
 $M/dsfd_mtp_tops.sv $M/ot_dsrom_mtp_link_pair.sv rtl/lib/ot_rst_relay_tree3.sv rtl/lib/sram_p192_1019/ot_sram_1r1w_64x512_m1_r2c2__p192.sv"
W="--binary --timing -O1 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-TIMESCALEMOD -Wno-MODDUP -Wno-PINMISSING -y $H -y rtl/lib -y $M -y rtl/dsrom_sys/s81_link +incdir+rtl/hdc +incdir+$M --build-jobs ${JOBS:-4}"
python3 "$D/gen_exit.py" "$O/vec" tools/s81_dv/hostctx_1021/gen_vectors.py >/dev/null || exit 1
L=$H/ot_s81hd_ctl_hsf0_static.sv; K=$H/ot_s81hd_ctl_core.sv; rc=0
mut(){ sed "$2" $L > "$O/$1.sv"; cmp -s $L "$O/$1.sv" && { echo "mutant $1 changes nothing"; rc=1; }; }
mut nogap 's/{2{sp}}/2'"'"'b00/'
mut nolost 's/if (put \&\& n == 2.d2) lost <= 1.b1;//; s/bad <= (put \&\& n == 2.d2) ||/bad <=/'
mut nostray 's/if (v1 \&\& !isret) stray <= 1.b1;//; s/ || (v1 \&\& !isret);/;/'
mut nobody 's/ \&\& !(|p\[511:414\]) \&\& !body;/ \&\& !(|p[511:414]);/'
mut noqueue 's/q1v <= n == 2.d2 || (n == 2.d1 \&\& put);/q1v <= 1'"'"'b0;/'
for n in new old nogap nolost nostray nobody noqueue; do
 e=1; s=$L; [ $n = old ] && e=0; [ -f "$O/$n.sv" ] && s=$O/$n.sv
 $V $W --top-module tb_head_exit -GEXIT=$e -Mdir "$O/o_$n" $K $s $P $C "$D/tb_head_exit.sv" > "$O/b_$n.log" 2>&1 || { echo "exit $n: build failed"; rc=1; continue; }
 a=0; g=0; : > "$O/r_$n.txt"
 for v in "$O"/vec/*.memh; do r=$("$O/o_$n/Vtb_head_exit" +F=$v $(cat "${v%.memh}.arg") | grep "PASS\|FAIL"); echo "$(basename $v .memh) $r" >> "$O/r_$n.txt"; a=$((a+1)); case "$r" in PASS*) g=$((g+1));; esac; done
 echo "exit $n: $g of $a"
 if [ $n = new ]; then [ $g = $a ] || rc=1; elif [ $g = $a ]; then echo "$n should fail"; rc=1; fi
done
$V $W --top-module tb_head_eq -Mdir "$O/o_eq" $K $L $P "$D/tb_head_eq.sv" > "$O/b_eq.log" 2>&1 || { echo "equal: build failed"; exit 1; }
for s in 1 2 3 4 5 6 7 8; do r=$("$O/o_eq/Vtb_head_eq" +SEED=$s | grep HEADEQ); echo "$r"; case "$r" in *"different 0 "*) ;; *) rc=1;; esac; done
r=$("$O/o_eq/Vtb_head_eq" +SEED=1 +K6=1 | grep HEADEQ); case "$r" in *"different 0 "*|"") echo "control with a host frame: no difference seen"; rc=1;; *) echo "control: red";; esac
exit $rc

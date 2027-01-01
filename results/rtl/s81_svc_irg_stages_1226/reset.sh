#!/bin/bash
# WORK=<scratch folder> reset.sh : first header D edges after reset release, real score engine; the engine under test has two more reset registers in front of
# every score core, as the counted idx_hslice_fp (31eac4678512) has them.  Forms: stages off / on, OT_IRG_RSX 0 / 2, OT_IDX_RG3_PRIME off / on.
set -u; H=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd $H/../../.. && pwd); W=${WORK:?set WORK to a scratch folder}/reset; mkdir -p $W; cd $ROOT; V=${VERILATOR:-verilator}
SRC=physical/die_plan/s81/bind/source_modules/portfix178/dsdv_idx_rg3.sv; G=rtl/dsrom_sys/s81_dv/idx/dsdv_idx_rg2.sv; C=rtl/dsrom_sys/s81_svc/ot_s81_svc_idx_hslice_fp.sv
ON="-GKT=13 -GKB=32'h04060a0d -GSQS=2 -GLWS=3 -GLAS=3 -GLQS=3 -GPAS=3 -GHRS=1 -GGSS=1 -GHXS=2 -GEOS=11 -GQCS=10 -GLRS=3 -GLRQ=3 -GLMS=4 -GSRS=10"
# NQ=1: the chain end reader of u_irg_07 (the child of dsdv_idx_rg3_nq) on both sides
[ -n "${NQ:-}" ] && { W=$W/nq; mkdir -p $W; sed 's/^module dsdv_idx_rg3_nq_native #/module dsdv_idx_rg3 #/' ${SRC%.sv}_nq_native.sv > $W/dut.sv; SRC=$W/dut.sv; }
sed -e 's/^module dsdv_idx_rg3 #/module dsdv_idx_rg3_ref #/' -e 's/dsdv_idx_rg2_chunk #/ref_chunk #/' -e 's/`OT_IRG_[A-Z]*/0/'  $SRC | sed 's/`OT_IRG_[A-Z]*/0/g' > $W/ref.sv
sed -n '/^module dsdv_idx_rg2_chunk #/,/^endmodule/p' $G | sed -e 's/^module dsdv_idx_rg2_chunk/module ref_chunk/' -e 's/`OT_IRG_RSX/0/' > $W/ref_chunk.sv
sed -e '/^module dsdv_idx_rg2_chunk #/,/^endmodule/s/ot_s81_svc_idx_hslice_fp /hslice_fp_w /' $G > $W/rg2.sv
sed -n '/^module ot_s81_svc_idx_hslice_fp/,/^endmodule/p' $C | sed -e 's/^module ot_s81_svc_idx_hslice_fp/module hslice_fp_w/' \
  -e 's/^\(  *\)ot_rst_relay \(.*\)\.rst_n_in(rst_n)/\1reg [1:0] rw; always @(posedge clk) rw <= {rw[0], rst_n};\n\1ot_rst_relay \2.rst_n_in(rw[1])/' > $W/core_w.sv
sed -n '/^module hbm /,/^endmodule/p' $H/tb_irg_stages.sv > $W/hbm.sv
[ $(grep -c 'rst_n_in(rw\[1\])' $W/core_w.sv) = 1 ] && grep -q 'hslice_fp_w ' $W/rg2.sv || { echo "RESET BENCH: source forms not found"; exit 1; }
L="rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_delay.sv rtl/hdc/v41x/ot_hdc_v41x_idx_arith.sv rtl/hdc/v41x/ot_hdc_v41x_idx.sv rtl/hdc/v41x/ot_hdc_v41x_idx_hbm.sv rtl/lib/ot_rst_relay.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_fp32_add_lat_nr.sv rtl/hdc/v41x/ot_hdc_v41x_idx_arith_lat.sv rtl/hdc/v41x/ot_hdc_v41x_idx_lat.sv rtl/hdc/v41x/ot_hdc_v41x_idx_hslice.sv rtl/hdc/v41x/ot_hdc_v41x_idx_chunk_el.sv physical/asap7_memory_macros/ot_sram_1r1w_1024x256_m2_r2c2/ot_sram_1r1w_1024x256_m2_r2c2.v rtl/dsrom_sys/s81_svc/ot_s81_svc_fp32_add_lat_cs.sv"
form(){ n=$1; g=$2; shift 2; $V --binary --timing -j ${JOBS:-3} -O3 -Wno-fatal -Wno-lint -Wno-MULTIDRIVEN --top-module tb +define+OT_IDX_HSLICE_FASTPAD +define+OT_IDX_HSLICE_FP_CS "$@" --Mdir $W/$n \
    -MAKEFLAGS "OPT_FAST=-O1 OPT_SLOW=-O0" $g $L $C $W/core_w.sv $W/rg2.sv $W/ref_chunk.sv $W/ref.sv $SRC $W/hbm.sv $H/tb_irg_reset.sv > $W/$n.log 2>&1 || { echo "BUILD FAILED $n"; return 1; }
  for s in ${SEEDS:-1 2 3}; do for hd in ${HDS:-8 9 10 11 12 13 14 15 16 18 20 40}; do echo "$n $s $hd"; done; done | xargs -P 6 -L1 bash -c 'r=$('$W'/$0/Vtb +SEED=$1 +HD=$2 | grep "^D "); echo "$0 seed $1 $r"'; }
P=+define+OT_IDX_RG3_PRIME R=+define+OT_IRG_RSX=2; F=${FORMS:-off_rsx0_prime on_rsx0_prime off_rsx2_prime on_rsx2_prime off_rsx0 off_rsx2}; i=0
for f in $F; do g=""; a=(); case $f in on*) g="$ON";; esac; case $f in *rsx2*) a+=($R);; esac; case $f in *prime) a+=($P);; esac; form $f "$g" "${a[@]}" & i=$((i+1)); [ $((i % ${PAR:-1})) = 0 ] && wait; done
wait; echo RESETEND

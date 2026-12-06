set -eu
cd /work
s=/tree/rtl/dsrom_sys/s81_dv/slice
/diag/iverilog -B /diag/ivl -g2012 -DOT_SVC_HMUX_OH -DOT_S81SL_VP_SRAMREG -DOT_S81SL_VP_CFX -s tb -o /work/fixture.vvp /tree/rtl/lib/ot_rst_relay.sv "$s"/ot_s81sl_rstop.sv "$s"/ot_s81sl_rstopt_xo.sv "$s"/ot_s81sl_xrt.sv /tree/physical/die_plan/s81/bind/source_modules/portfix178/dsdv_idx_bsplit.sv /bind/rtl/bind_cells.sv /tree/rtl/dsrom_sys/s81_ctrl/ot_s81_svc_job_a0.sv "$s"/ot_s81sl_vp.sv /tree/physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r0c0/ot_sram_1r1w_512x128_m4_r0c0.v /tree/rtl/hdc/v41x/ot_hdc_v41x_kreg.sv /tree/rtl/hdc/ot_hdc_delay.sv no_post.sv entry.sv fixture.sv
for mode in 0 -1 1; do /diag/vvp -M /diag/ivl fixture.vvp +MUT="$mode"; done

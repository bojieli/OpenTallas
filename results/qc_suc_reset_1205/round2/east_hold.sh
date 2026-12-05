set -eu
root=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/gen/sle_st_a_v2__pv4242de79
k=$root/eco2_20261205_064741_2212769/x1
export OT_ECO2_GATES="setup hold" OT_ECO2_PHASES="hold" OT_ECO2_REF_TT=-4.67 OT_ECO2_REF_FF=-119.88
export OT_ECO2_CLK_FREEZE=$k/eco2_tools/clk_freeze.tcl
export OT_ECO2_SETUP_MARGIN=0 OT_ECO2_HOLD_MARGIN=8
exec bash "$k/eco2_tools/eco2_run.sh" "$k" "$PWD/eco" 16 64

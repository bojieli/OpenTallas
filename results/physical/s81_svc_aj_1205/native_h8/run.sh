#!/usr/bin/env bash
set -euo pipefail
O=$(realpath -m "${1:?outdir}")
KIT_RTL=$(realpath "${2:?landed kit rtl directory}")
D=$(cd "$(dirname "$0")" && pwd)
cd "$(git -C "$D" rev-parse --show-toplevel)"
mkdir -p "$O"
patch --output="$O/candidate.sv" "$KIT_RTL/dsdv_svc_att.sv" "$D/dsdv_svc_att.sv.patch"
sed -n '/^module dsdv_svc_pv_delivery /,$p' rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv >> "$O/candidate.sv"
patch --output="$O/tb.sv" rtl/dsrom_sys/s81_dv/svc_rs/test/tb_svc_native_programme.sv "$D/tb.sv.patch"
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
mkdir -p "$O"
OBJ=${OBJ_DIR:-$O/obj}
# engine form under test (S81-SVC-J9 11-23): default = the band form as before; e.g.
#   NATIVE_FORM="-DOT_SVC_SRX=7 -DOT_SVC_ENG_XS -DOT_SVC_BCAST" for the SRX 7 + kept engine stages + per-tile copies form
FORM='-DOT_SVC_SRX=7 -DOT_SVC_ENG_XS -DOT_SVC_BCAST -DOT_S81C_TILE_PAIR -DOT_S81C_TILE_CORE -DOT_SVC_ATT_LAND_SRAM -DOT_SVC_ALLQ'
if [[ ${QK_EARLY2:-0} == 1 ]]; then FORM+=" -DOT_SVC_QK_EARLY2"; fi
files=(rtl/hdc/v41x/ot_hdc_v41x_kreg.sv rtl/hdc/v41x/ot_hdc_v41x_attn_tile.sv rtl/hdc/v41x/ot_hdc_v41x_attn_tile_s.sv rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/ot_hdc_fp32_f12.sv rtl/hdc/v41x/ot_hdc_v41x_attn_s.sv rtl/hdc/v41x/ot_s81c_attn_hcore.sv rtl/hdc/v41x/ot_s81c_attn_hcore_h8.sv rtl/hdc/v41x/ot_s81c_attn_h8_rt2.sv rtl/hdc/v41x/ot_dsrom_su_add6.sv rtl/hdc/ot_hdc_delay.sv rtl/hdc/v41x/ot_dsrom_su_f12.sv rtl/hdc/ot_hdc_fastfp_lat_f12.sv rtl/hdc/ot_hdc_fp32_mul_lat.sv rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv rtl/dsrom_sys/s81_dv/ot_s81_svc_merge_h4.sv rtl/dsrom_sys/s81_svc/ot_s81_svc_band.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_ar.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_la.sv rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_lr.sv physical/asap7_memory_macros_v2/ot_sram_1r1w_32x128_m1_r0c0/ot_sram_1r1w_32x128_m1_r0c0.v physical/asap7_memory_macros_v2/ot_sram_1r1w_160x256_m1_r0c0/ot_sram_1r1w_160x256_m1_r0c0.v)
# Select the matching landed source wherever the kit supplied one. Behavioral
# hard-macro models come from the source tree; the bound P&R IO blackboxes cannot execute.
engine=rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv
if [[ ${QK_EARLY2:-0} != 1 && -f "$KIT_RTL/ot_s81_svc_attn_s.sv" ]]; then
    engine="$KIT_RTL/ot_s81_svc_attn_s.sv"
fi
if [[ ${IK_GROUPED:-0} == 1 || ${MIRROR_SKID:-0} == 1 ]]; then
    options=()
    if [[ ${IK_GROUPED:-0} == 1 ]]; then options+=(--grouped); fi
    if [[ ${MIRROR_SKID:-0} == 1 ]]; then options+=(--mirror); fi
    python3 -I "$D/prepare_full.py" "$O/candidate.sv" rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv "$engine" "$O/engine.sv" "${options[@]}"
    engine="$O/engine.sv"
    if [[ ${IK_GROUPED:-0} == 1 ]]; then
        patch "$O/tb.sv" "$D/ik_frames.patch"
        FORM+=" -DOT_SVC_IK_GROUPED"
    fi
fi
for index in "${!files[@]}"; do
    src=${files[$index]}
    name=${src##*/}
    if [[ $name == dsdv_svc_att.sv ]]; then files[$index]="$O/candidate.sv";
    elif [[ $name == ot_s81_svc_attn_s.sv ]]; then files[$index]="$engine";
    elif [[ -f "$KIT_RTL/$name" ]]; then files[$index]="$KIT_RTL/$name"; fi
done
if [[ ${WRITER_TABLE:-0} == 1 ]]; then
    python3 -I "$D/../writer_table/project_bench.py" "$KIT_RTL/dsdv_svc_mem_ar.sv" "$O/land_mem.sv"
    for index in "${!files[@]}"; do
        if [[ ${files[$index]##*/} == dsdv_svc_mem_ar.sv ]]; then files[$index]="$O/land_mem.sv"; fi
    done
    files+=("$D/../writer_table/writer_table.sv")
fi
models=()
for model in ot_sram_1r1w_1024x256_m2_r2c2 ot_sram_1r1w_160x265_m1_r0c0 ot_sram_1r1w_256x256_m2_r2c2; do
    models+=("$O/$model.v")
    git show "HEAD:physical/asap7_memory_macros_v2/$model/$model.v" > "$O/$model.v"
done
files+=("$KIT_RTL"/ot_hdc_v41x_attn_staging.sv "$KIT_RTL"/ot_hdc_v41x_attn_staging_fit.sv "${models[@]}")
if [[ ${MIRROR_SKID:-0} == 1 ]]; then
    m=ot_sram_1r1w_256x256_m1_r0c0
    git show "HEAD:physical/asap7_memory_macros_v2/$m/$m.v" > "$O/$m.v"
    files+=("$D/../ot_t7_pmem_slots.sv" "$O/$m.v")
fi
"$VL" --binary --timing --top-module tb_svc_native_programme -Mdir "$OBJ" -j 8 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --output-split 20000 --output-split-cfuncs 2000 -fno-inline -MAKEFLAGS OPT_FAST=-O1 -DOT_SVC_MERGE_H4 -DOT_ATTN_HCORE -DOT_S81C_HCORE_CTLA -DOT_S81C_HCORE_RST_TIMED -DOT_SVC_H8 -DOT_SVC_H8_REUSE_RT2 -DOT_SVC_NATIVE_RT2_CALENDAR $FORM -DOT_SVC_ATT_MEM_MACRO -y rtl/hdc/v41x -y rtl/hdc -y rtl/dsrom_sys/s81_svc -y rtl/dsrom_sys/s81_dv "${files[@]}" "$O/tb.sv" >"$O/build.log" 2>&1
"$OBJ/Vtb_svc_native_programme" +tail=100 >"$O/run.log" 2>&1
cat "$O/run.log"
grep -q '^NATIVE_PROGRAMME PASS' "$O/run.log"
python3 tools/s81_dv/svc_rs/check_native_programme_oracle.py "$O/run.log"
if [[ ${IK_GROUPED:-0} == 1 ]]; then
    grep -Fxq 'AJ_IK_FRAME PASS 16 headers 48 address and data writes' "$O/run.log"
fi
python3 -I "$D/verify.py" "$O"

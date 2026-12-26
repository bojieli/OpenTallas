#!/bin/bash
# CORE-S81-ENG (10-23): lockstep bench of the three-core split dsdv_eng_rr_split (cores dsdv_eng_rr_e + dsdv_eng_rr_h0 + dsdv_eng_rr_h1)
# against the monolithic dsdv_eng_rr_c in tb_dsdv_eng_rr (OT_S81ENG_RR_SPLIT_LOCKSTEP): the monolith drives the bench
# system (python bit-exact vs hdc_golden_v41 as in bench_rr_snapshot.sh), the split runs on the same inputs and every
# output bit + the crossing is compared on every edge.   bench_rr_split.sh <work dir> <base|sm1|sm2> [plusargs...]
# sm1 / sm2 = SPLIT_MUT negative controls (hash crossing bit flip / H0-H1 halves swapped): must FAIL.
# Prints ENG_RR_SPLIT PASS <variant> or ENG_RR_SPLIT FAIL <variant>.  Run from the repo root.
# SPLIT_SV=<file> (S81-KITS-RTLA 10-24) replaces dsdv_eng_rr_split.sv, e.g. the pre-fix split (H cores without the in_w
# capture flop) as a negative control of the +1-edge crossing check: must FAIL.
# XDEF="+define+..." (DIE-S81-51/RF-G 11-03) adds Verilator defines to the build (e.g. +define+OT_S81ENG_HXL = the E
# hx_res landing stage; +define+OT_S81ENG_HXL_MUT = its negative control, must FAIL).
# XG="-GLAYER=0 -GROW_IN0=1 -GROW_IN1=1 -GROW_RES=1" (S81-RTL-MAIN 12-25) sets bench parameters: hash layer and the relay
# rows of a plan; +define+OT_S81ENG_HXWAIT=<n> in XDEF sets E's hash wait where the parameter is not given;
# +define+OT_ENG_TB_PCC puts the real channel controller ot_s81_hbm_pcc behind the controllers.
set -u
W=$(realpath -m ${1:?work}); V=${2:?variant}; shift 2; mkdir -p $W
VL=${VL:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
command -v $VL >/dev/null 2>&1 || VL=verilator
F=($(python3 - tools/s81_dv/eng_rr/run_eng_rr.sh <<'PY'
import re, sys
print(' '.join(re.search(r'F=\((.*?)\)\n', open(sys.argv[1]).read(), re.S).group(1).split()))
PY
))
F=("${F[@]:0:${#F[@]}-1}" rtl/dsrom_sys/engram/static_lookup_1015/ot_s81_engram_hash_n32_layer.sv
   rtl/dsrom_sys/engram/static_lookup_1015/ot_s81_engram_hash_n32_layer_pr.sv
   physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r0c0_pc/ot_sram_1r1w_128x256_m1_r0c0_pc.v
   physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r0c0_pc/ot_sram_1r1w_512x128_m4_r0c0_pc.v
   physical/asap7_memory_macros_v2/ot_sram_1r1w_64x512_m1_r0c0_pc/ot_sram_1r1w_64x512_m1_r0c0_pc.v
   rtl/dsrom_sys/s81_link/ot_s81_hbm_pcc.sv
   rtl/dsrom_sys/engram/static_lookup_1015/dsfd_engram_lkp_ra640_hx.sv ${SPLIT_SV:-rtl/dsrom_sys/s81_dv/eng/dsdv_eng_rr_split.sv}
   rtl/dsrom_sys/s81_dv/eng/test/dsdv_eng_rr_split_rows.sv "${F[@]: -1}")
case $V in base) G=();; sm1) G=(-GSPLIT_MUT=1);; sm2) G=(-GSPLIT_MUT=2);; *) echo "ENG_RR_SPLIT FAIL bad variant $V"; exit 2;; esac
python3 tools/s81_dv/eng_rr/prep_rom.py $W/rom > $W/prep.log 2>&1 || { echo "ENG_RR_SPLIT FAIL prep_rom"; exit 1; }
$VL --version
$VL --binary --timing -j ${J:-8} -Wno-fatal -Wno-lint -Wno-style -Wno-WIDTH -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-PINMISSING \
    -Wno-IMPLICIT -Wno-SELRANGE -CFLAGS -O1 +define+OT_S81ENG_RR_N32 +define+OT_S81ENG_RR_MUL_N32 +define+OT_ENGRAM_CRCMAT \
    +define+OT_S81ENG_RR_SPLIT_LOCKSTEP ${XDEF:-} --top-module tb_dsdv_eng_rr "${G[@]}" ${XG:-} "${F[@]}" --Mdir $W/obj -o sim > $W/build.log 2>&1 \
    || { tail -20 $W/build.log; echo "ENG_RR_SPLIT FAIL build"; exit 1; }
$W/obj/sim +OT_ROM_DIR=$W/rom "$@" > $W/run.log 2>&1
python3 tools/s81_dv/eng_rr/check_eng_rr.py $W/run.log $PWD >> $W/run.log 2>&1
grep -h 'TB_ENG_RR_LAT\|TB_ENG_RR_STATS\|TB_ENG_RR_LOCKSTEP\|TB_ENG_RR PASS\|TB_ENG_RR FAIL\|ENG_RR_PY' $W/run.log | tail -12
if grep -q 'TB_ENG_RR PASS' $W/run.log && grep -q 'ENG_RR_PY PASS' $W/run.log && \
   grep -q 'TB_ENG_RR_LOCKSTEP .* mismatches 0$' $W/run.log; then echo "ENG_RR_SPLIT PASS $V"; exit 0; fi
echo "ENG_RR_SPLIT FAIL $V"; exit 1

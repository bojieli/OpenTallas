#!/bin/bash
# run_pair_epoch.sh OUTDIR : KV-QC link over renewed host resets (the ROM die and the KV link are reset, KV's PLL-lock reset stays high).
# QC counts epochs from 0 after each reset; KV's counter must do the same (EPOCH_LRST = 1).  About 3 min per case, all cases in parallel.
# MODE 0 = as built; 4 = KV link por_n wired to the link reset; 5 = EPOCH_LRST; 6 = 5 with QC's counter shifted by one (control).
# NREN renewed resets with traffic before and after each; NOLOAD = KV's calendar is loaded once only; LINKDLY = link reset later than the ROM reset;
# ROMFIRST = a reset of the ROM die alone first.
set -u
W=$(cd "$(dirname "$0")/../.." && pwd); R=$(cd "$W/.." && pwd); O=$(mkdir -p "${1:?OUTDIR}" && cd "$1" && pwd); PHY=12; T=tb_pair_epoch; bad=0
python3 "$R/tools/qwen_split/d2d_link_calendar.py" --out "$O/cal" --txl 6 --phy $PHY > "$O/cal.log" || exit 2
D=$W/qwen_sys/split_20261014; E=$W/qwen_sys/d2d_static_20261015; M=$R/physical/asap7_memory_macros_v2
SRC=("$D/ot_qwen_crc_parallel.sv" "$D/ot_qwen_static_slot_link.sv" "$D/ot_qwen_slot_land.sv" "$D/ot_qkvd_d2d_llr.sv" "$D/qkd_native_attention_record.sv"
 "$E/ot_qwen_d2d_static.sv" "$E/ot_qwen_d2d_services.sv" "$E/ot_qwen_d2d_sfm.sv" "$W/qwen_split/ot_pair_boot_hold.sv" "$W/qwen_split/ot_pair_ckrst_rx.sv"
 "$R/physical/qwen_kv_die_phy/ot_qkvd_ucie_x64_phy/ot_qkvd_ucie_x64_phy_model.sv" "$M/ot_sram_1r1w_64x512_m1_r2c2/ot_sram_1r1w_64x512_m1_r2c2.v"
 "$M/d2d_sram_1r1w_64x137_m1_r2c2_p192/d2d_sram_1r1w_64x137_m1_r2c2_p192.v" "$W/test/qwen_split/$T.sv")
names=()
c() { local n=$1 want=$2 p a=(); shift 2; names+=("$n $want"); for p in "$@"; do a+=("-P$T.$p"); done
  ( iverilog -g2012 -DOT_MEM_NO_INIT -DOT_PAIR_ELASTIC -s $T -P$T.TXL=6 -P$T.PHY=$PHY -P$T.PHYM=5 -P$T.KN0=2 "-P$T.CALDIR=\"$O/cal\"" "${a[@]}" -o "$O/$n.vvp" "${SRC[@]}" \
      && vvp -n "$O/$n.vvp" ) > "$O/$n.log" 2>&1 & }
c base             PASS NREN=0
c as_built         FAIL MODE=0 NREN=3
c por_on_link      FAIL MODE=4 NREN=1 NOLOAD=1
c lrst             PASS MODE=5 NREN=3
c lrst_noload      PASS MODE=5 NREN=3 NOLOAD=1
c lrst_linkdly     PASS MODE=5 NREN=3 NOLOAD=1 LINKDLY=1000
c lrst_romfirst    PASS MODE=5 NREN=1 NOLOAD=1 ROMFIRST=1
c control_shifted  FAIL MODE=6 NREN=1 NOLOAD=1
wait
for l in "${names[@]}"; do read -r n want <<< "$l"; got=$(grep -oE '^PAIR_EPOCH_(PASS|FAIL)' "$O/$n.log" | tail -1); [ "$got" = "PAIR_EPOCH_$want" ] || bad=1; echo "$n want $want got ${got:-NO-RESULT}"; done
[ $bad = 0 ] && echo PAIR_EPOCH_BENCH_PASS || { echo PAIR_EPOCH_BENCH_FAIL; exit 1; }

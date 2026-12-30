#!/usr/bin/env bash
# S81 KP4 encoder parity pipeline rank (OT_S81_KP4_ENC_PIS): lock-step equivalence at +1 cycle, with red controls.
# Usage: tools/s81_link/run_kp4_enc_pis_bench.sh BUILD_DIR   (needs verilator on PATH; run under ot-run)
set -euo pipefail
cd "$(dirname "$0")/../.."
D=${1:?usage: $0 BUILD_DIR}; mkdir -p "$D"; D=$(cd "$D" && pwd)
L=rtl/dsrom_sys/s81_link
python3 -I tools/s81_link/split_kp4_pi.py $L/ot_s81_kp4_enc_la_mat.svh "$D/pi16.svh" > /dev/null
cmp "$D/pi16.svh" $L/ot_s81_kp4_enc_la_mat_pi16.svh || { echo "committed split differs from the generator"; exit 1; }
KIT="OT_S81_KP4_ENC_LA OT_S81_KP4_ENC_PW16"
go() { # name expect defines...
  local n=$1 want=$2 got=FAIL; shift 2
  verilator --binary --timing -j 4 -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style -Wno-UNOPTFLAT -Wno-MULTITOP +incdir+$L \
    --top-module tb_s81_kp4_enc_pis "${@/#/-D}" --Mdir "$D/$n" -o tb $L/ot_s81_kp4_common.sv $L/ot_s81_kp4_enc.sv \
    $L/tb_s81_kp4_enc_pis.sv > "$D/$n.build" 2>&1 || { echo "$n BUILD_FAIL"; grep -m5 -E "%Error" "$D/$n.build"; exit 1; }
  "$D/$n/tb" > "$D/$n.run" 2>&1 || true
  grep -q '^TB_S81_KP4_ENC_PIS .* PASS' "$D/$n.run" && got=PASS
  echo "$n $got (want $want) $(grep -m1 '^TB_S81' "$D/$n.run" || true)"
  [ $got = $want ]
}
go la PASS OT_S81_KP4_ENC_LA
go la_pw16 PASS $KIT
go la_pw16_chs PASS $KIT OT_S81_KP4_ENC_CHS
go mut_noshift FAIL $KIT ENCPIS_MUT_NOSHIFT
go mut_drop FAIL $KIT ENCPIS_MUT_DROP
echo ENC_PIS_BENCH PASS

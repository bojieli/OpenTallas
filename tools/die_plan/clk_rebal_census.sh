#!/bin/bash
# clk_rebal_census.sh ROWS [PAR]  -- run on the host that holds the kits.  ROWS lines (tab): die type kit_dir stage ; stage = "5_route" or "3_place+4_cts" (CLK-APPLY INVENTORY.tsv)
# For every row: pick the newest DB of that stage under KIT/run/results/asap7/*/base (5_route.odb if stage 5_route else 4_cts.odb; falls back to 5_1_grt/4_cts),
# write a spec, run clk_rebal_run.sh through ot-run pinned to THIS host (the data is only here), then clk_rebal.py census.  Report-only.
H=$(hostname -s); T=/srv/opentallas-scratch2/claude/CLK-REBAL; PAR=${2:-3}
one() {
  die=$1; typ=$2; K=$3; st=$4; O=$T/census/$typ
  B=$(ls -d "$K"/run/results/asap7/*/base 2>/dev/null | head -1); [ -n "$B" ] || B=$K
  db=
  if [ "$st" = 5_route ]; then cands="5_route.odb 5_1_grt.odb 5_1_grt_pre_tt.odb 4_cts.odb 4_cts_pre_tt.odb"; else cands="4_cts.odb 4_cts_pre_tt.odb"; fi
  for c in $cands; do [ -f "$B/$c" ] && { db=$c; break; }; done
  [ -n "$db" ] || { echo "$typ NO-DB ($cands) under $B"; return; }
  sdc=${db%.odb}.sdc; [ -f "$B/$sdc" ] || sdc=constraint.sdc
  mkdir -p "$O"; rel=; [ "$B" != "$K" ] && rel=${B#$K/}
  printf 'K=%s\nDB=%s%s\nSDC=%s\nOUT=%s\nCR_SMAX_S=300\nCR_SMAX_H=300\n' "$K" "${rel:+$rel/}" "$db" "$( [ -f "$B/$sdc" ] && echo ${rel:+$rel/}$sdc || echo $sdc )" "$O" > "$O/spec"
  ot-run --mem 32 --threads 4 --hosts "$H" --dir "$T" -- bash "$T/tool/clk_rebal_run.sh" "$O/spec" > "$O/otrun.log" 2>&1
  echo "$typ $db rc=$? $(grep -h OT_CR_PAIRS "$O"/dump_*.log 2>/dev/null | tr '\n' ' ')"
  [ -f "$O/pairs_TT_max.tsv" ] && python3 -I "$T/tool/clk_rebal.py" census "$O" > "$O/census.tsv" 2>"$O/census.err"
}
export -f one; export H T
cut -f1-4 "$1" | xargs -P "$PAR" -L1 bash -c 'one "$0" "$1" "$2" "$3"'

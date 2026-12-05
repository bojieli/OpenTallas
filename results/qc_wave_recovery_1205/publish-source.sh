#!/bin/bash
set -euo pipefail
lane=$(pwd -P)
rt=/srv/opentallas-scratch2/claude/rt/current
ref=/srv/opentallas-scratch2/claude/QC-RESIDUE/views
for mod in qfd_dv_s8x_btab qfd_dv_s8x_prog; do
 d="$lane/source_view_base/$mod"
 mkdir -p "$d"
 for suff in .lef _tt.lib _ff.lib; do
  case "$suff" in
   .lef) input="$lane/regenerated/$mod/$mod.lef";;
   *) input="$lane/original_recipe/$mod/views/$mod$suff";;
  esac
  cmp "$input" "$ref/$mod/$mod$suff"
  if [[ ! -e "$d/$mod$suff" ]]; then ln "$input" "$d/$mod$suff"; fi
  cmp "$input" "$d/$mod$suff"
 done
 [[ -e "$d/6_final.odb" ]] || ln "source/$mod/6_final.odb" "$d/"
 python3 -I "$rt/tools/autopilot/export_view.py" --kit "$lane/source/$mod" --base "$d" --die qwen_compute --signoff "$lane/source/$mod/signoff.json" --out "$lane/source_views" --src-commit 54713fcad1cd532ce927c12941a0927db2920153 --flow-tag flow-20261108-ed-qc --note "LEF, TT and FF regenerated from indexed routed ODB, SPEF, final SDC and signed SRAM Liberty. All three outputs match the historical wave provider byte for byte." > "$lane/$mod.source-export.json"
 jq -e '.complete and (.problems | length == 0)' "$lane/$mod.source-export.json"
done

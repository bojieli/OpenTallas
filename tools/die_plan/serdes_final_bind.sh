#!/bin/bash
# serdes_final_bind.sh bind|post   (run_kit.sh, inside the ORFS container, /work = the kit; marker /work/serdes_final_bind.on)
#   bind: output_net_identity + rewrite 6_final.odb/.v/.def + antenna count (serdes_final_bind.tcl), then serdes_final_bind.py swap
#   post: after the in-flow merged DRC: all-layer short scan + fresh drt::check_drc on the SAME 6_final.odb, then serdes_final_bind.py verify
set -u
B=$(dirname "$(ls /work/run/results/asap7/*/base/6_final.odb | tail -1)")
case "${1:?bind|post}" in
bind)
  openroad -no_init -exit /work/serdes_final_bind.tcl || exit 1
  python3 -I /work/serdes_final_bind.py swap --base "$B" --antenna /work/final_bind.antenna.json --out /work/final_bind.json ;;
post)
  mkdir -p /work/final_bind
  OT_SHORT_SCAN_ARGS="$B/6_final.odb --out /work/final_bind/short_scan.json" openroad -python -exit /work/odb_short_scan.py > /work/final_bind/short_scan.log 2>&1
  printf "set_thread_count 8\nread_db %s/6_final.odb\ndrt::check_drc -output_file /work/final_bind/check_drc.rpt\nputs FINAL_BIND_DRC_DONE\n" "$B" > /work/final_bind/check_drc.tcl
  openroad -no_init -exit /work/final_bind/check_drc.tcl > /work/final_bind/check_drc.log 2>&1
  # optional explicit merged DRC on THIS database: marker lines "core MASTER=GDS" and "allow-empty REGEX" (arm4: ot_s81_kp4_dchn=signed core GDS,
  # ^(ot_sram_...|ot_s81_pma_rxm|ot_s81_pma_txm)$ empty per OWNER 12-05); without them the in-flow merged_gds_drc.py kit verdict is used
  MV=/work/merged_gds_drc/verdict.json
  if grep -q '^core ' /work/serdes_final_bind.on 2>/dev/null; then
    A=(); for l in /work/macros/*.lef; do A+=(--lef "$l"); done
    while read -r k v; do [ "$k" = core ] && A+=(--core "$v"); [ "$k" = allow-empty ] && A+=(--allow-empty "$v"); done < /work/serdes_final_bind.on
    D=$(grep -m1 DESIGN_NAME /work/config.mk | sed 's/.*= *//')
    python3 -I /work/merged_gds_drc.py run --parent-def "$B/6_final.def" --design "$D" "${A[@]}" --out /work/merged_gds_drc_final --local > /work/final_bind/merged_final.log 2>&1
    MV=/work/merged_gds_drc_final/verdict.json
  fi
  python3 -I /work/serdes_final_bind.py verify --base "$B" --bind /work/final_bind.json --short /work/final_bind/short_scan.json \
      --drc /work/final_bind/check_drc.rpt --merged $MV --out /work/final_bind.json ;;
esac

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for m in kv_cland_w1057_ns_94a44 kv_cland_w1057_ew_94a44 kv_cland_w257_ns_69586; do
  digest=$(sha256sum "views/$m.lef" | cut -c1-12)
  stream="pack/${m}__${digest}.gds"
  python3 -I tools/merged_gds_drc.py core-gds --master "$m" --db "src/$m/6_final.odb" --view-lef "views/$m.lef" --out "$stream" --image openroad/orfs:asap7lock-ot6 --mem-gb 18
  case "$m" in
    kv_cland_w1057_ns_94a44) def_hash=149c379bd1c7f08f4f692b24a4f91d1621a3bbed689d5a4be23c0455e988ef12 ;;
    kv_cland_w1057_ew_94a44) def_hash=06151d4a0b481cb62149181b835f5e658e44e189b0186c7c74d830b6127fac07 ;;
    kv_cland_w257_ns_69586) def_hash=329bed0014d3776dedfd93d0233f4cf4fd3ec91bd5da3d8547306dbf6860abd4 ;;
  esac
  printf '%s  %s\n' "$def_hash" "$stream.work/core.def" | sha256sum -c -
  sha256sum "$stream"
done

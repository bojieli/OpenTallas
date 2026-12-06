#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
out=$root/spine_logic
macros=$root/spine10/ot_s81_spine_h10r2__t1/macros
cache=/srv/opentallas-scratch2/claude/MERGED-DRC/core
while read -r master want pin_view; do
  src=$cache/${master}__${want:0:8}/6_final.odb
  printf '%s  %s\n%s  %s\n' "$want" "$src" "$pin_view" "$macros/$master.lef" | sha256sum -c -
  ln "$src" "$out/$master.odb"
  python3 -I source/tools/die_plan/merged_gds_drc.py core-gds \
    --db "$out/$master.odb" --master "$master" --view-lef "$macros/$master.lef" \
    --out "$out/$master.gds" --mem-gb 16
done <<'SOURCES'
dsfd_node_LLfd 6e611fdfc18b0b2d85410e845e27e1811b00451ae4d9a00584526eeba0966777 b6405c298205070be484d57bb1c4e25b92d375f31edfcf061646e854132153d1
dsfd_node_LLfu 8484e2f66fe786054fde7c97eeaaee035812da3709fa167e9a8d35f2227482f6 b84636b8bab94cd98341c52d1edd0fe1e96e5957f717376256507897a8e637bf
dsfd_node_NNfu 6a9459a0a974c0fb6d2b84da589efd42041cecf8121bb1ad528efdec566a2eed f4e0985f2836bdafb992d3954e6424b87fdd97dbdbdedd8d9c62d8667e0851de
ot_s81_sstn_payload536 4508bc7cafa28ae278bef594493cf29aeee9f196771d4e31e1a3870cab88e679 5c14147f7d851126987c5a03532880a00070159f6655ad7b49b8b49aaff78381
SOURCES
sha256sum "$out"/*.{gds,gds.json,odb} > "$out/streams.sha256"

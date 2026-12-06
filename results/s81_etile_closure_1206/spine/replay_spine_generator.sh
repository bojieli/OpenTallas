#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
source=/srv/opentallas-scratch2/claude/COL-SPINE2
template=/srv/opentallas-scratch2/claude/S81-COL-ONEBUILD/spinekit
kind=ot_s81_spine_h10r2
work=$source/kinds/$kind/work
out=$root/spine_generator
proof_inputs=(check_cut_equivalence.py original.json recomposed.json dup.json)
for f in "${proof_inputs[@]}"; do
  if [ -e "$out/proof/$f" ]; then
    [[ "$work/proof/$f" -ef "$out/proof/$f" ]]
  else
    ln "$work/proof/$f" "$out/proof/"
  fi
done
(cd "$out/proof" && sha256sum "${proof_inputs[@]}" > inputs.sha256)
(cd "$out/proof" && python3 -I check_cut_equivalence.py)
(cd "$out/proof" && sha256sum -c inputs.sha256)
python3 -I "$out/spine_tile_kit.py" --work "$work" --tmpl "$template" \
  --kind "$kind" --tmpl-kind ot_s81_spine_h9r2 --out "$out/replay"
for f in spine_map.json rtlkit/${kind}__t1.sv rtlkit/${kind}__t1_bound.sv; do
  cmp "$source/kit/$f" "$out/replay/$f"
  sha256sum "$out/replay/$f"
done > "$out/generator_output.sha256"

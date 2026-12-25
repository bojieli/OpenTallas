#!/bin/bash
set -euo pipefail
platform=/OpenROAD-flow-scripts/flow/platforms/asap7
cp "$platform"/verilog/stdcell/*_RVT_TT_[0-9]*.v .
mkdir -p libs
libs=()
for group in AO OA SIMPLE INVBUF SEQ; do
  src=("$platform"/lib/NLDM/asap7sc7p5t_"${group}"_RVT_TT_nldm_[0-9]*.lib*)
  test "${#src[@]}" -eq 1
  gzip -cdf "${src[0]}" > "libs/$group.lib"
  libs+=(-liberty "libs/$group.lib")
done
sha256sum libs/*.lib
yosys -V
yosys -ql map.log -p "
read_liberty -lib -ignore_miss_func libs/*.lib
read_verilog candidate.v
synth -noabc -top edge32_candidate
dfflibmap -liberty libs/SEQ.lib
abc ${libs[*]}
clean
check -assert
stat ${libs[*]}
write_verilog -noattr mapped.v
"
grep -E "Found and reported [0-9]+ problems|cells$|DFFHQN.*75t_R$|Chip area for module" map.log | tail -6
grep -Eq "^[[:space:]]+2112[[:space:]]+[^ ]+[[:space:]]+DFFHQNx1_ASAP7_75t_R$" map.log

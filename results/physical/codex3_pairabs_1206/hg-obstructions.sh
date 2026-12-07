#!/bin/bash
set -euo pipefail
files=()
for master in kv3_head_eighth_e{0,1,2,5,6}; do
  files+=("input/$master.lef" "input/$master.exact.lef")
done
python3 prepare-exact.py "${files[@]}" >input/hg.exact.tsv
sha256sum input/hg.exact.tsv
wc -l input/hg.exact.tsv

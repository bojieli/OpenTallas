#!/bin/bash
set -euo pipefail
lane=$PWD
src=$1
out=$2
master=$3
case "$src" in epyc8|epyc9) ;; *) exit 2 ;; esac
while ! ssh -o ConnectTimeout=10 "$src" "cd $lane && test -s $out/5_2_route.odb && test -s $out/5_2_route.def && test -s $out/5_2_route.json && test -s $out/$master.reharden.exact.lef"; do
  sleep 45
done
scp -3 -q -o ConnectTimeout=90 "$src:$lane/$out/5_2_route.odb" "$src:$lane/$out/5_2_route.def" \
  "$src:$lane/$out/5_2_route.json" "$src:$lane/$out/$master.reharden.exact.lef" "epyc13:$lane/$out/"
ssh -o ConnectTimeout=90 epyc13 "touch $lane/$out/relayed"

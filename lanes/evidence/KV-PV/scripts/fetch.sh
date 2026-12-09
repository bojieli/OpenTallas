#!/bin/bash
# fetch.sh TYPE : tar the already generated kit of TYPE to epyc14, stop my gen driver + run-item, patch + preflight
t=$1; B=$HOME/tmp/kv-pv; SP=/srv/opentallas-scratch2/claude/KV-PV/spec/$t; cd $B
read W h < <(python3 -c "import json;s=json.load(open('$SP/spec.json'));print(s['work'],s['gen_host'])")
ssh $h "test -f $W/gen/$t/config.mk && cd $W/gen && tar -cf - run_kit.sh $t \$(ls orfs_image flow_tag 2>/dev/null)" | ssh epyc14 "cat > tmp/kvpv/kits/$t.tar"
[ "${PIPESTATUS[0]}" = 0 ] || { echo "$(date +%T) $t FAIL tar" >> genall.tsv; exit 1; }
for p in $(pgrep -f "bash genone.sh $t epyc" ; pgrep -f "genone.sh $t epyc[0-9]*\$"); do kill $p 2>/dev/null; done
for p in $(pgrep -f "run-item $SP/spec.json\$"); do kill $p 2>/dev/null; done
echo "$(date +%T) $(ssh epyc14 "cd tmp/kvpv && bash kvprep.sh $t kits/$t.tar" 2>&1 | tail -1)" >> genall.tsv

#!/bin/bash
# genone.sh TYPE GENHOST : private-spec gen of a PV source kit, stop at gen_lint (advisory; preflight is re-run by kvprep), tar it to epyc14, patch + preflight (kvprep.sh).
t=$1; h=$2; B=$HOME/tmp/kv-pv; SP=/srv/opentallas-scratch2/claude/KV-PV/spec/$t; L=$B/run_$t.log; export OT_LANE=KV-PV
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); cd $B
say() { echo "$(date +%T) $t $*" >> $B/genall.tsv; }
if [ ! -f $L ]; then
  timeout 900 python3 -I $rt/tools/autopilot/kit_wave.py private-spec qwen_kvsys $t --lane KV-PV --goal place --host $h --out $SP > $B/ps_$t.log 2>&1 || { say "FAIL private-spec $(tail -1 $B/ps_$t.log | cut -c1-200)"; exit 1; }
  setsid python3 -I $rt/tools/autopilot/kit_wave.py run-item $SP/spec.json > $L 2>&1 < /dev/null & pid=$!
else pid=$(pgrep -f "run-item $SP/spec.json" | head -1); fi
while [ -n "$pid" ] && kill -0 $pid 2>/dev/null; do grep -qE "^KW_STAGE gen_lint " $L && break; sleep 5; done
if ! grep -qE "^KW_STAGE gen_lint " $L; then say "FAIL gen: run-item ended; $(python3 -c "import json;r=json.load(open('$SP/result.json'));print(r.get('stage'),r.get('verdict'),str(r.get('why') or r.get('error') or r.get('detail'))[:200])" 2>&1)"; exit 1; fi
[ -n "$pid" ] && kill -- -$pid 2>/dev/null
W=$(python3 -c "import json;print(json.load(open('$SP/spec.json'))['work'])")
h=$(python3 -c "import json;print(json.load(open('$SP/spec.json'))['gen_host'])")
ssh -o ConnectTimeout=30 $h "cd $W/gen && tar -cf - run_kit.sh $t \$(ls orfs_image flow_tag 2>/dev/null)" | ssh -o ConnectTimeout=30 epyc14 "cat > tmp/kvpv/kits/$t.tar"
[ ${PIPESTATUS[0]} = 0 ] || { say "FAIL tar copy"; exit 1; }
say "$(ssh epyc14 "cd tmp/kvpv && bash kvprep.sh $t kits/$t.tar" 2>&1 | tail -1)"

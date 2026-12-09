#!/bin/bash
# units.sh : write ~/coord/lanes/evidence/KV-PV/units.tsv (one row per PV unit: state, durable kit path, held reason)
O=$HOME/coord/lanes/evidence/KV-PV/units.tsv; B=$HOME/tmp/kv-pv; P=/srv/opentallas-scratch2/claude/KV-PV/kvpv
ready=" $(ssh epyc14 "cd $P/ready && for d in *; do grep -q \"PASS issues 0\" \$d/preflight.log && echo \$d; done" | tr "\n" " ") "
{ printf "unit\tstate\tkit\treason\t(updated %s)\n" "$(date "+%F %H:%M %Z")"
printf "kv3_pv_v12e\tRUNNING (example)\tintel2:/srv/opentallas-scratch2/claude/LAYERS-M10M11/kit_pv_m13/kv3_pv_v12e\tdetail route; fix arm KV-PV/vfix beside it\n"
for t in kv3_pv kv3_pve kv3_pv_v{1,12,1e,1n,2,2e,2n,2ne,3,3e,3n,3ne,4,4e,4n,4ne,5,5e,5n,5ne,6,6e,6n,6ne,7,7e,8,8e}; do
  if grep -q "^$t " $B/launched.tsv 2>/dev/null; then printf "%s\tLAUNCHED\t%s\tunits pvc-%s\n" $t "$(grep "^$t " $B/launched.tsv | cut -d" " -f2)" $t
  elif [[ $ready == *" $t "* ]]; then printf "%s\tHELD-READY\tepyc14:%s/ready/%s\twaits for PV example kv3_pv_v12e ROUTED (hub unit kvpv-watch launches)\n" $t $P $t
  elif [ -f $B/run_$t.log ] && [ -n "$(pgrep -f "genone.sh $t epyc[0-9]*\$")" ]; then printf "%s\tREGENERATING\t-\tgen running; then held for the PV example\n" $t
  elif grep -q " $t FAIL" $B/genall.tsv 2>/dev/null; then printf "%s\tGEN-FAILED\t-\t%s\n" $t "$(grep " $t FAIL" $B/genall.tsv | tail -1 | cut -c1-200)"
  else printf "%s\tQUEUED-GEN\t-\tin kvpv-genall list; then held for the PV example\n" $t; fi
done; } > $O
cut -f2 $O | sort | uniq -c

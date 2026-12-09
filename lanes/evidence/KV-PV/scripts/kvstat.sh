#!/bin/bash
# kvstat.sh : one line per launched copy: host, state, GRT overflow total, last error line
B=$HOME/tmp/kv-pv; W=/srv/opentallas-scratch2/claude/KV-PV
for h in $(awk '{print $2}' $B/launched.tsv 2>/dev/null | sort -u); do
  c="for t in $(awk -v h=$h '$2==h{printf "%s ",$1}' $B/launched.tsv); do K=$W/s14c/\$t/\$t; s=\$(cat \$K/KV_STATE 2>/dev/null || echo SYNTH-CTS); a=\$(systemctl --user is-active pvc-\$t); g=\$(grep -ah '^Total ' \$K/run/logs/asap7/*/base/5_1_grt*.log 2>/dev/null | tail -1 | awk '{print \$(NF-4)\"/\"\$(NF-2)\"/\"\$NF}'); l=\$(ls -t \$K/run/logs/asap7/*/base/*.log 2>/dev/null | head -1); e=\$(grep -ah -m1 -E '^Error|^\\[ERROR' \$l 2>/dev/null | cut -c1-160); f=\$(head -c 200 \$K/FAIL* 2>/dev/null | head -1); echo \"\$t $h \$s unit=\$a ovfl=\$g step=\$(basename \"\$l\" .log) \$e \$f\"; done"
  if [ $h = intel2 ]; then bash -c "$c"; else ssh -o ConnectTimeout=60 $h "$c"; fi
done

#!/bin/bash
set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
o=$d/m5
g=$d/native_guides/m5
post() {
  printf -- '- %s [CODEX2-SERDES] %s\n' "$(TZ=America/Los_Angeles date '+%F %R %Z')" "$*" | ssh -o ConnectTimeout=90 intel2 'cat >> ~/coord/lanes/posts/CODEX2-SERDES.md'
}
exec 9>"$o/launch.lock"
flock -n 9 || exit 1
test ! -e "$o/route.log"
until [[ -s "$g/guided.odb" && -f "$g/ready" && -s "$g/ap_mode" ]]; do sleep 30; done
read -r mode <"$g/ap_mode"
[[ "$mode" == verified || "$mode" == recompute ]]
ssh -o ConnectTimeout=90 intel2 "OT_LANE=CODEX2-SERDES ~/.local/bin/ot-run --hosts epyc7 --no-spill --dir $d --mem 96 --threads 16 -- bash $o/run.sh $mode" >"$o/ot-run.log" 2>&1 &
pid=$!
unit=''
while kill -0 "$pid" 2>/dev/null; do
  unit=$(sed -nE 's/^ot-heavy: admitted .* as (oth-[^ ]+) after .*/\1/p' "$o/ot-run.log" | head -n 1)
  [[ -n "$unit" ]] && break
  sleep 4
done
[[ -n "$unit" ]] || { post "m5 DRT admission stopped without unit; see epyc7 m5/ot-run.log"; exit 1; }
printf '%s\n' "$unit" >"$o/unit"
post "t13 m5 DRT admitted on epyc7 as $unit; $o, AP mode $mode. Native guides include corrected decoder and M4 rip. Two guarded 48 nm M5 metal extensions. Retained DB and output tracked here; private export on epyc9."
nohup bash "$d/scripts/return_m5.sh" "$unit" </dev/null >"$o/return.log" 2>&1 &
echo $! >"$o/return.pid"
wait "$pid"

#!/bin/bash
# EARLYOOM / MEMCG-OOM kills per host in THIS window only (REVIEW-R15: the old copy re-listed everything since a fixed
# baseline, so kills could not be counted).  The per-host line offset advances after every read; a shorter log restarts at 0.
# Appends to ~/coord/lanes/EARLYOOM-WATCH.tsv: ts, host, NEW kills since the previous row, victims.
D=${EARLYOOM_STATE:-$HOME/.local/state/earlyoom-offset}; OUT=${EARLYOOM_OUT:-$HOME/coord/lanes/EARLYOOM-WATCH.tsv}; mkdir -p $D
[ -f "$OUT" ] || printf 'ts_pst\thost\tnew_kills\tvictims(comm:count[RSS GiB])\n' > "$OUT"
read_new='L=/var/tmp/ot-heavy/exit.log; [ -f $L ] || L=/dev/null; n=$(wc -l < $L); o=OFFSET; [ $o -le $n ] || o=0; echo $n; tail -n +$((o+1)) $L | head -n $((n-o)) | grep -a -E "EARLYOOM|MEMCG-OOM"'
for h in ${EARLYOOM_HOSTS:-intel2 epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3}; do
  o=$(cat $D/$h 2>/dev/null)
  if [ -z "$o" ]; then   # first run: start at the end, report nothing old
    n=$(${EARLYOOM_SSH:-ssh -o BatchMode=yes -o ConnectTimeout=20} $h 'cat /var/tmp/ot-heavy/exit.log 2>/dev/null | wc -l' 2>/dev/null) && echo $n > $D/$h; continue
  fi
  r=$(${EARLYOOM_SSH:-ssh -o BatchMode=yes -o ConnectTimeout=20} $h "${read_new/OFFSET/$o}" 2>/dev/null)
  n=$(printf '%s\n' "$r" | head -1)
  case $n in ''|*[!0-9]*) printf '%s\t%s\t?\tunread\n' "$(date +%F_%H:%M)" $h >> "$OUT"; continue;; esac
  body=$(printf '%s\n' "$r" | tail -n +2 | grep . )
  k=$(printf '%s' "$body" | grep -c .)
  v=$(printf '%s\n' "$body" | grep . | sed -E 's/.*(EARLYOOM|MEMCG-OOM).*pid [0-9]+ ([A-Za-z0-9_.+-]+) VmRSS ([0-9.]+) GiB.*/\2 \3/; s/.*MEMCG-OOM.*/memcg 0/' | awk 'NF{c[$1]++; r[$1]=r[$1]" "$2} END{for(x in c) printf "%s:%d[%s] ", x, c[x], r[x]}')
  printf '%s\t%s\t%s\t%s\n' "$(date +%F_%H:%M)" $h "$k" "$v" >> "$OUT"
  echo $n > $D/$h
done

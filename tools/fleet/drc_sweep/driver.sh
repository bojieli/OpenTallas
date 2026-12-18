#!/bin/bash
# SIGNED-DRC-SWEEP2 driver v2. Restart: nohup ~/sweep2/driver.sh >> ~/sweep2/driver.log 2>&1 &   (skips units that already have a final row)
# results.tsv columns: unit sha status real markers iso_time attempt mem
# Repo copy (SIGN-QC-HEAD-R2 12-18, COORD R83) of ~/sweep2/driver.sh merged with its two lane variants:
#   * a todo row is skipped only when the results hold a finished row for the same UNIT AND SHA (sweep_done.sh); it was keyed by
#     unit alone, so a repaired database of an already-measured unit was never measured;
#   * MINFREE (fleet disk floor, GB) may come from the environment (driver_sqh2.sh);
#   * RETRY=1 (driver_sqh2_retry.sh): only an OK row is done, and a database that failed its whole ladder is set aside
#     (STAGED.ok -> STAGED.failed-retry) instead of being re-run forever;
#   * OT_DRC_TRUTH_TIMEOUT (seconds per drc_truth container step) is passed to the run, default 21600 here (drc_truth's own
#     default is 5400).  Per host: on a saturated host (epyc13 12-18, load 167/96) the OpenROAD DRC step ran past 5400 s and
#     every row there ended FAILED-rc1 with subprocess.TimeoutExpired (PEAK_RSS_MB 53 = the wrapper, not memory); an idle host
#     finishes the same database well inside 5400 s, so raise it per host with the environment, not per unit.
H=${1:-epyc9}; TODOF=${2:-$HOME/sweep2/todo.tsv}; LADDER=${3:-"64 110 140"}; HOURLY=${HOURLY:-1}; B=/srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2; R=~/sweep2/results.tsv; LOGF=~/sweep2/driver.$1.log; MINFREE=${MINFREE:-500}; RETRY=${RETRY:-0}
DONE="$(cd "$(dirname "$0")" && pwd)/sweep_done.sh"; DRC_TO=${OT_DRC_TRUTH_TIMEOUT:-21600}
T=/srv/opentallas-scratch2/claude/rt/current/tools/die_plan/drc_truth.py
ROSTER=~/sweep2/roster.tsv; touch $R
log(){ echo "$(date -Is) $H $*" >> ~/sweep2/driver.log; }
# disk guard (logic of SIGN-HQ pgfree.sh): unreadable -> retry 5x/20s, then ALERT and go on; numeric below limit -> wait, never stop
free_gb(){ local i v; for i in 1 2 3 4 5; do v=$(ssh -n -o ConnectTimeout=20 $H "df -BG --output=avail $B | tail -1" 2>/dev/null | tr -dc 0-9); [ -n "$v" ] && { echo $v; return 0; }; sleep 20; done; return 1; }
guard(){ local g; while :; do g=$(free_gb) || { log "ALERT disk-free unreadable on $H after 5 tries; continuing"; return 0; }; [ "$g" -ge $MINFREE ] && return 0; log "disk $g GB < $MINFREE on $H; waiting"; sleep 600; done; }
admits(){ ot-run --status 2>&1 | tr '|' '\n' | sed -n "s/^ *$H admits \([0-9]*\) GB.*/\1/p" | head -1; }
attempt(){ # unit sha mem  -> prints status;real;markers
  local u=$1 sha=$2 mem=$3 d=$B/$1 a; scp -q ~/sweep2/peak.py $H:$d/peak.py 2>/dev/null || { ssh -n $H "mkdir -p $d"; scp -q ~/sweep2/peak.py $H:$d/peak.py; }; ssh -n $H "mkdir -p $d/work"
  while :; do a=$(admits); [ -n "$a" ] && [ "$a" -ge "$mem" ] && break; log "$u waiting admission: $H admits '${a:-?}' GB, need $mem"; sleep 120; done
  ssh -n $H "cd $d && ~/.local/bin/ot-run --die --mem $mem --threads 8 --hosts $H --dir $d -- env OT_DRC_TRUTH_TIMEOUT=$DRC_TO python3 -I $d/peak.py python3 -I $T --odb $d/6_final.odb --threads 8 --mem $((mem*3/4)) --work $d/work --out $d/result.json > $d/run.log 2>&1; echo \$? > $d/rc"
  local line=$(ssh -n $H "grep -E 'DRC_TRUTH' $d/run.log | tail -1"); local rc=$(ssh -n $H "cat $d/rc")
  local mk=$(echo "$line" | sed -n 's/.*markers \([0-9]*\).*/\1/p') rl=$(echo "$line" | sed -n 's/.*real \([0-9]*\).*/\1/p')
  local pk=$(ssh -n $H "grep -h PEAK_RSS_MB $d/run.log | tail -1 | awk '{print \$2}'")
  if [ -n "$rl" ]; then echo "OK;$rl;$mk;$pk"; else echo "FAILED-rc$rc;;;$pk"; fi
}
hourly(){ # per die summary post
  python3 - <<'P' > ~/sweep2/hourly.txt
import csv,collections
die={l.split('\t')[1]:l.split('\t')[0] for l in open('/home/ubuntu/sweep2/roster.tsv')}
todo=collections.Counter(); fin={}
for l in open('/home/ubuntu/sweep2/roster.tsv'):
    f=l.rstrip('\n').split('\t')
    if f[6]=='TODO': todo[f[0]]+=1
for l in open('/home/ubuntu/sweep2/results.tsv'):
    f=l.rstrip('\n').split('\t')
    if len(f)<9: continue
    if f[2]=='OK' or f[8]=='final': fin[f[0]]=f
newest=max([f[5] for f in fin.values()],default='none')
out=[]
for d in ('HEAD','QC'):
    rs=[f for u,f in fin.items() if die.get(u)==d]
    z=sum(1 for f in rs if f[2]=='OK' and f[3]=='0'); p=[f[0] for f in rs if f[2]=='OK' and f[3]!='0']; fl=sum(1 for f in rs if f[2]!='OK')
    out.append(f"{d}: to-run {todo[d]}, done {len(rs)}, real 0 {z}, real>0 {len(p)} {p}, failed {fl}")
print("HOURLY; newest result row "+newest+"; "+"; ".join(out))
P
  ssh -n -T intel2 "~/coord/bin/post.sh SIGNED-DRC-SWEEP2 \"STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] $(cat ~/sweep2/hourly.txt | tr '"' "'")\"" >/dev/null 2>&1 </dev/null
}
last=0
while :; do
  left=0
  staged=$(ssh -n -o ConnectTimeout=30 $H "ls $B/*/STAGED.ok 2>/dev/null")
  while IFS=$'\t' read -r u sha _; do
    bash "$DONE" $R $u $sha $([ "$RETRY" = 1 ] && echo ok || echo final) && continue
    left=1
    [ "$HOURLY" = 1 ] && [ $(( $(date +%s) - last )) -ge 3600 ] && { hourly; last=$(date +%s); }
    grep -q "/$u/STAGED.ok" <<<"$staged" || continue
    got=$(ssh -n $H "sha256sum $B/$u/6_final.odb | cut -c1-64")
    [ "$got" = "$sha" ] || { printf "%s\t%s\tSHA-MISMATCH\t\t\t%s\t0\t\tfinal\n" $u $sha "$(date -Is)" >> $R; continue; }
    guard
    n=0; set -- $LADDER; lastmem=${!#}; for mem in $LADDER; do
      n=$((n+1)); r=$(attempt $u $sha $mem); IFS=';' read -r st rl mk pk <<<"$r"
      fin=""; { [ "$st" = OK ] || [ $mem = $lastmem ]; } && fin=final
      printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" $u $sha "$st" "$rl" "$mk" "$(date -Is)" $n $mem "$fin" "$pk" $H >> $R
      [ "$st" = OK ] && break
    done
    [ "$st" = OK ] && ssh -n $H "rm -f $B/$u/6_final.odb $B/$u/STAGED.ok"
    [ "$st" = OK ] || [ "$RETRY" != 1 ] || ssh -n $H "mv $B/$u/STAGED.ok $B/$u/STAGED.failed-retry"   # retry: no endless re-run of a failed ladder
  done < $TODOF
  [ $left = 0 ] && break
  sleep 120
done
hourly; log "all HEAD units have final rows"

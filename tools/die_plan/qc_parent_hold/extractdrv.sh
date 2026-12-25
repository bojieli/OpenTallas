#!/bin/bash
# DIE-PORT-HOLD: re-extract 6_final.v + SPEF (docker ORFS RCX) from the COUNTED 6_final.odb, one unit at a time
S=/tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad
B=/srv/opentallas-scratch2/claude/DIE-PORT-HOLD
LOG=/tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/extract.log
for u in "$@"; do
  d=$B/headodb/$u
  ssh -n -T epyc13 "mkdir -p $d"
  ssh -n -T intel2 "ssh -n -o ConnectTimeout=60 -i ~/.ssh/agidock_ot ubuntu@155.103.253.53 'f=/archive/opentallas-signed-1114/s81_head/$u/6_final.odb; if [ -f \$f ]; then cat \$f; else zstd -dc \$f.zst; fi'" | ssh -T epyc13 "cat > $d/6_final.odb"
  sha=$(ssh -n -T epyc13 "sha256sum $d/6_final.odb | cut -d' ' -f1"); pre=${u##*__ax_}
  case "$sha" in $pre*) echo "ODB_OK $u $sha" >> $LOG;; *) echo "ODB_SHA_MISMATCH $u $sha" >> $LOG; continue;; esac
  ot-run --mem 64 --threads 8 --hosts epyc13 --dir $B -- /usr/bin/time -v python3 -I $B/tools/die_plan/die_sta.py extract --odb $d/6_final.odb --out $B/headext/$u --mem 48 > $S/ext_$u.log 2>&1
  echo "EXTRACT_RC $u $? $(grep -h 'Maximum resident\|Elapsed' $S/ext_$u.log | tr '\n' ' ')" >> $LOG
  ssh -n -T epyc13 "ls -la $B/headext/$u 2>&1 | tail -3; rm -f $d/6_final.odb" >> $LOG 2>&1
done
echo EXTRACTDONE >> $LOG

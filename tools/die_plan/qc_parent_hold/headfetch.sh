#!/bin/bash
B=/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/headviews
M=/tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/headman.tsv
LOG=/tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/headfetch.log
: > $LOG
while IFS=$'\t' read -u 3 loc unit file size sha; do
  [ "$loc" = AGIdock -o "$loc" = rtx-pro ] || continue
  b=$(basename $file)
  case "$b" in 6_final.v|6_final.spef|6_final.spef.zst|*.sdc) ;; *) continue;; esac
  ssh -n -T epyc13 "mkdir -p $B/$unit"
  got=$(ssh -n -T epyc13 "test -f $B/$unit/$b && sha256sum $B/$unit/$b | cut -d' ' -f1")
  if [ "$got" = "$sha" ]; then echo "HAVE $unit $b" >> $LOG; continue; fi
  if [ "$loc" = AGIdock ]; then
    ssh -n -T intel2 "ssh -n -o ConnectTimeout=60 -i ~/.ssh/agidock_ot ubuntu@155.103.253.53 'f=/archive/opentallas-signed-1114/s81_head/$unit/$file; if [ -f \$f ]; then cat \$f; else zstd -dc \$f.zst; fi'" | ssh -T epyc13 "cat > $B/$unit/$b"
  else
    cat /home/ubuntu/signed-export-1114/s81_head/$unit/$file | ssh -T epyc13 "cat > $B/$unit/$b"
  fi
  got=$(ssh -n -T epyc13 "sha256sum $B/$unit/$b | cut -d' ' -f1")
  [ "$got" = "$sha" ] && echo "OK $unit $b" >> $LOG || echo "BAD $unit $b size $size" >> $LOG
done 3< $M
echo FETCHDONE >> $LOG

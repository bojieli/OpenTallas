#!/bin/bash
# MERGED-DRC (OWNER 11-30) runner on the signed-export machine (installed copy: ~/bin/ot-merged-drc/cron.sh).  Tools come from intel2
# rt/current; the list is the queue's own `tool-files`, never a hand-kept copy (COUNT-11 12-03: a hand list missed the witness tools
# and every run died with FileNotFoundError, so nothing got a verdict).
D=${OT_MDRC_DIR:-/home/ubuntu/bin/ot-merged-drc}; R=/srv/opentallas-scratch2/claude/rt/current/tools
cd $D || exit 1
fetch() {
  local t=$D/.$(basename $1).fetch.$$
  if scp -q -o BatchMode=yes -o ConnectTimeout=15 intel2:$R/$1 $t 2>/dev/null; then mv -f $t $D/$(basename $1); else rm -f $t; echo "$(date) fetch failed: $1"; fi
}
fetch autopilot/merged_drc_queue.py
fetch autopilot/merged_drc_gate.py
fetch die_plan/view_sources.py          # fetched whatever tool-files says (SIGNOFF-INTEG 12-03)
[ -f $D/merged_drc_queue.py ] || { echo "$(date) tools not yet in rt/current"; exit 0; }
for f in $(/usr/bin/python3 -I $D/merged_drc_queue.py tool-files); do fetch $f; done
export MDRC_HOST=${MDRC_HOST:-epyc13} MDRC_WORK=${MDRC_WORK:-/srv/opentallas-scratch2/claude/MERGED-DRC}
exec /usr/bin/timeout 43200 /usr/bin/python3 -I $D/merged_drc_queue.py ${OT_MDRC_ARGS:-run --max 6}

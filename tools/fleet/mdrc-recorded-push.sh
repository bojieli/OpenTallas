#!/bin/bash
# mdrc-recorded-push.sh (OPS-LANE 12-15, hub only): build merged_drc_recorded.txt from lanes/MERGED-DRC.tsv and push it to every build
# host's ~/.local/state/ot-delete-guard/, next to counted_dbs.txt / exported_records.txt.  Same shape as counted_dbs_push.sh (FLEET
# 12-11), kept in the tree instead of ~/bin so the push itself stays reviewable.  Not installed by this change: wiring this into the
# hub's crontab (e.g. "*/10 * * * *", beside counted-dbs) is a separate, explicit deploy step.
set -u
B=$HOME/.local/state/ot-delete-guard; mkdir -p "$B"
T=/srv/opentallas-scratch2/claude/rt/current/tools/fleet/merged_drc_recorded.py
python3 -I "$T" --tsv "$HOME/coord/lanes/MERGED-DRC.tsv" --out "$B/merged_drc_recorded.txt" || {
  echo "mdrc-recorded-push: build FAILED (MERGED-DRC.tsv unreadable or empty); hosts fail open to KEEP once the old list is stale" >&2
  exit 1
}
rc=0
for h in epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3; do
  timeout 60 scp -q -o BatchMode=yes "$B/merged_drc_recorded.txt" "$h:.local/state/ot-delete-guard/merged_drc_recorded.txt" 2>/dev/null || { echo "push to $h failed"; rc=1; }
done
exit $rc

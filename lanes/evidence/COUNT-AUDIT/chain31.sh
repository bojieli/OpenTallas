set -eu
export COUNT_COORD=${COORD:-$HOME/coord} COUNT_COORD_ALLOW_NONHUB=1
T=/srv/opentallas-scratch2/claude/rt/current/tools
export LANES=${LANES:-$HOME/coord/lanes}
export SIM=${SIM:-0}
R=/srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/LEAF-SIGN-RRH1
DB=016f78086baf43f40bfa035d957479d3796e2de480c71ca0630914223b49bd83
cd $LANES
[ "${LIVE:-0}" = 1 ] && cp DIE-FIT.tsv evidence/COUNT-AUDIT-BACKUPS-kvtruth-1224/DIE-FIT.tsv.pre-rrh1 || true
python3 -I $T/die_plan/die_fit_row.py S81 dsdv_eng_rr_h1 $DB --ports $R/ports_dsdv_eng_rr_h1.json --pins $R/pins_$DB.json --tally $LANES/STAGE1-TALLY.tsv --candidates $LANES/CANDIDATES-WAITING.tsv --index $HOME/.local/state/fleet-viz/agidock_archive_index.json --slot-outlines $LANES/SLOT-OUTLINES.tsv --file $LANES/DIE-FIT.tsv --write 2>&1 | tail -2
python3 -I /srv/opentallas-scratch2/claude/COUNT-AUDIT/sim/chain31.py

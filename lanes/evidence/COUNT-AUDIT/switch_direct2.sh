#!/bin/bash
# COUNT-AUDIT switch_direct.sh: switch a counted database to a new sha with a COUNT-DIRECT record + window-edge waiver + obligation text.
# usage: switch_direct.sh LANES_DIR DIE UNIT OLD_SHA12 NEW_FULL_SHA SIGNOFF_JSON RECORD12 ARCHIVE_PATH "NOTE" [WAIVER_REAL WAIVER_TOTAL TT_PS]
#   LANES_DIR   the hub ~/coord/lanes for a live write, or a COPY of it for the simulation (then run the tally on the copy, never the hub).
#   NEW_FULL_SHA the 64-hex db sha; RECORD12 = first 12 hex of sha256(SIGNOFF_JSON) (checked here).
#   waiver args optional: with them (real total) a DRC-EDGE-WAIVER row is added, which needs evidence/EDGE-WAIVER/<NEW_FULL_SHA>/verdict.json
#   and a judged sweep row (SIGNED-DRC-SWEEP2/results.tsv) on NEW_FULL_SHA; both are checked and the script stops if absent.
# env NO_PIN=1: no DIE-BOUND pin (the unit moves through SWAP-ALLOWED.tsv instead; one route per unit)
# Writes: COUNT-DIRECT.tsv, DIE-BOUND.tsv, DIE-OBLIGATION.tsv, DRC-EDGE-WAIVER.tsv, evidence/EDGE-WAIVER/<sha>.json, evidence/COUNT-AUDIT/<unit>_direct/signoff.json,
#   backups in evidence/COUNT-AUDIT-BACKUPS-switch-<unit>-<time>/ (restore = copy the four files back).  Does NOT commit or publish.
# Then: python3 -I waiver_obl_check.py LANES_DIR ; run stage1_tally on the copy (sim) ; only after the sim, commit with bin/coord-commit.sh.
set -euo pipefail
L=${1%/}; DIE=$2; U=$3; OLD=$4; NEW=$5; SO=$6; REC=$7; ARCH=$8; NOTE=$9; WR=${10:-}; WT=${11:-}; TT=${12:-n/a}
[[ $NEW =~ ^[0-9a-f]{64}$ ]] || { echo "NEW sha not 64 hex"; exit 2; }
[ "$(sha256sum "$SO" | cut -c1-12)" = "$REC" ] || { echo "record sha mismatch"; exit 2; }
python3 -I - "$SO" "$NEW" <<'P' || exit 2
import json,sys
d=json.load(open(sys.argv[1]))
assert d['inputs']['odb_sha256']==sys.argv[2],'signoff.json names another db'
assert d.get('verdict')=='SIGNED','verdict not SIGNED'
ih=d.get('internal_hold') or {}
assert ih.get('complete') is True and ih.get('violators')==0,'internal hold not complete/0'
print('signoff ok: SIGNED, db matches, internal hold complete 0 violators, tt',d.get('corners',{}).get('tt',{}).get('sdc_wns_max'))
P
if [ -n "$WR" ]; then
  [ -f "$L/evidence/EDGE-WAIVER/$NEW/verdict.json" ] || { echo "no SEAM verdict dir for the new sha"; exit 2; }
  grep -q -P "\t$NEW\t" "$L/evidence/SIGNED-DRC-SWEEP2/results.tsv" || { echo "no judged sweep row for the new sha"; exit 2; }
fi
# precondition (COORD 12-23): a pin dump of the NEW sha on the hub, a DIE-FIT FITS row (die_fit_row.py needs the sha known to the tally, CANDIDATES-WAITING or the archive index)
PD=$(ls "$L"/evidence/CAND-RUNNER/pindump-*/*/"$NEW".json 2>/dev/null | head -1)
[ -n "$PD" ] || { echo "PRECONDITION: no pin dump for the new sha under evidence/CAND-RUNNER/pindump-*/<unit>/$NEW.json"; exit 3; }
python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));assert d.get('sha')==sys.argv[2] and not d.get('error') and d.get('pins'),'pin dump bad'" "$PD" "$NEW" || exit 3
IDXJ=${INDEX_JSON:-$HOME/.local/state/fleet-viz/agidock_archive_index.json}
[ -n "${SKIP_INDEX:-}" ] || grep -q "$NEW" "$IDXJ" 2>/dev/null || { echo "PRECONDITION: no INDEX row for the new sha in $IDXJ (ARCHIVE-SPACE writes it; in a simulation copy add it to the copy's index file and set INDEX_JSON)"; exit 3; }
if ! grep -q -P "^$DIE\t$U\t.*\t${NEW:0:12}\t(FITS)\t" "$L/DIE-FIT.tsv" 2>/dev/null; then
  echo "NOTE: no DIE-FIT FITS row for $DIE $U ${NEW:0:12}: the DIE-BOUND pin stays inert until die_fit_row.py --write has added it (and the sha must be in the tally, CANDIDATES-WAITING or the archive index)."
fi
B=$L/evidence/COUNT-AUDIT-BACKUPS-switch-$U-$(date +%Y%m%d-%H%M%S); mkdir -p "$B"
cp -a "$L/COUNT-DIRECT.tsv" "$L/DIE-BOUND.tsv" "$L/DIE-OBLIGATION.tsv" "$L/DRC-EDGE-WAIVER.tsv" "$B/"
D=$L/evidence/COUNT-AUDIT/${U}_direct; mkdir -p "$D"; cp "$SO" "$D/signoff.json"
if [ -n "$WR" ]; then cp -n "$L/evidence/EDGE-WAIVER/$NEW/verdict.json" "$L/evidence/EDGE-WAIVER/$NEW.json" 2>/dev/null || true; fi
python3 -I - "$L" "$DIE" "$U" "$OLD" "$NEW" "$REC" "$ARCH" "$NOTE" "$WR" "$WT" "$TT" "$D" <<'P'
import sys,hashlib
L,die,u,old,new,rec,arch,note,wr,wt,tt,D=sys.argv[1:]
hubD='/srv/opentallas-scratch2/claude/hub-coord/lanes/'+D.split('/lanes/',1)[1] if '/lanes/' in D else D
open(L+'/COUNT-DIRECT.tsv','a').write('intel2\t%s/signoff.json\t%s %s\n'%(hubD,rec,new[:12]))
import os
if not os.environ.get('NO_PIN'): open(L+'/DIE-BOUND.tsv','a').write('%s\t%s\t%s\tCOUNT-AUDIT (switch_direct.sh): counted db %s -> %s; %s; record %s SIGNED (COUNT-DIRECT), TT %s ps; archive %s\n'%(die,u,new,old,new[:12],note,rec,tt,arch))
Lg=open(L+'/DIE-OBLIGATION.tsv').read().split('\n'); n=0
vsha=''
if wr:
    vsha=hashlib.sha256(open(L+'/evidence/EDGE-WAIVER/%s/verdict.json'%new,'rb').read()).hexdigest()
for i,l in enumerate(Lg):
    f=l.split('\t')
    if len(f)>=3 and f[0]==die and f[1]==u:
        former=f[2].replace('DRC FAIL:','DRC-FAIL(former text):')
        head=('WINDOW-EDGE DISMISSED (OWNER 12-23): %s markers (sweep row, db %s, real %s), SEAM verdict %s; '%(wt,new[:12],wr,vsha[:12])) if wr else ''
        f[2]=head+'counted db switched %s -> %s (%s); former text: %s'%(old,new[:12],note,former)
        Lg[i]='\t'.join(f); n+=1
if n==0 and wr:
    Lg.insert(len(Lg)-1 if Lg and Lg[-1]=='' else len(Lg),'%s\t%s\tWINDOW-EDGE DISMISSED (OWNER 12-23): %s markers (sweep row, db %s, real %s), SEAM verdict %s; counted db switched %s -> %s (%s)'%(die,u,wt,new[:12],wr,vsha[:12],old,new[:12],note))
open(L+'/DIE-OBLIGATION.tsv.new','w').write('\n'.join(Lg))
if wr:
    open(L+'/DRC-EDGE-WAIVER.tsv','a').write('%s\t%s\t%s\t%s\t%s\tresults.tsv sweep\tintel2:%s/evidence/EDGE-WAIVER/%s/verdict.json\t%s\t%s\t0\t0\t0\tOWNER 12-23: window-edge-only errors dismissed\n'%(die,u,new,wr,wt,'/srv/opentallas-scratch2/claude/hub-coord/lanes',new,vsha,wt))
P
mv "$L/DIE-OBLIGATION.tsv.new" "$L/DIE-OBLIGATION.tsv"
echo "written to $L; backup $B. Next: waiver_obl_check.py $L ; stage1_tally on the copy ; commit only after the simulation."

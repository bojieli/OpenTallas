#!/bin/bash
# CLOSURE-DRC 12-19: replay of PR #401 (head 17a9364a3d16) check_only on a real database COPY, against the independent k3_exempt.py (unmodified rt exempt()).
# usage: replay401.sh UNIT SRC_ODB MEM_GB HOSTALIAS      everything is written under $B/$UNIT; the source database is only read.
set -u
U=$1; SRC=$2; MEM=$3; H=$4
B=/srv/opentallas-scratch2/claude/CLOSURE-DRC/c1/replay401; D=$B/$U; IMG=openroad/orfs:asap7lock-ot6
RT=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
mkdir -p $D/k3work; cp $SRC $D/6_final.odb; SHA=$(sha256sum $D/6_final.odb | cut -c1-64)
L=$D/replay.log; exec >> $L 2>&1
echo "== $(date -u +%FT%TZ) $U $SHA on $H image $(docker image inspect -f '{{.Id}}' $IMG | cut -c8-19) rt $RT PR route_bind.py $(sha256sum $B/dp_pr/route_bind.py | cut -c1-12)"
cd $D
~/.local/bin/ot-run --mem $MEM --threads 8 --hosts $H --dir $D -- python3 -I $B/dp_pr/route_bind.py check --odb $D/6_final.odb --image $IMG > $D/pr_check.log 2>&1
echo "PR rc=$? $(grep -h '^ROUTE_BIND' $D/pr_check.log | tail -1 | cut -c1-300)"
python3 -I -c "
import json;e=[x for x in json.load(open('$D/route_binding.json'))['entries'] if x.get('odb_sha256')=='$SHA'][-1]
print('PR-RECEIPT', json.dumps({k:e.get(k) for k in ('drc','violations','markers_total','markers_exempt','obstructions','open_nets','written_by')}))
json.dump(e, open('$D/pr_receipt_entry.json','w'), indent=1)" 2>&1 | tail -1
RPT=$(ls $D/route_binding.${SHA:0:16}.drc.rpt 2>/dev/null)
[ -n "$RPT" ] || { echo "no PR report"; exit 1; }
~/.local/bin/ot-run --mem 32 --threads 4 --hosts $H --dir $D -- python3 -I $B/k3_exempt.py $RT/tools/die_plan $D/6_final.odb $RPT $D/k3work $IMG > $D/k3.log 2>&1
grep -v '^ot-run:\|^ot-heavy\|OT-RUN-EVIDENCE' $D/k3.log > $D/per_marker.txt
echo "K3EX $(grep -h '^K3 total' $D/per_marker.txt | tail -1)"
python3 -I -c "
import json
e=json.load(open('$D/pr_receipt_entry.json')); k=json.load(open('$D/k3work/k3_exempt.json'))
pt,pe,pl=e.get('markers_total'),e.get('markers_exempt'),e.get('drc'); kt,ke=k['total'],k['exempt']
print('COMPARE $U', 'PR total/exempt/left', pt,pe,pl, '| k3_exempt total/exempt/left', kt,ke,kt-ke, '|', 'AGREE' if (pt,pe,pl)==(kt,ke,kt-ke) else 'DISAGREE')"
echo "== $(date -u +%FT%TZ) $U done"

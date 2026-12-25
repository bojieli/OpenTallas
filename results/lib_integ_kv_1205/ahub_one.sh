#!/bin/bash
# LIB-INTEG: diagnostic re-read of a qkd_ahub parent record with one ot_nhb_zh view; OT_AUTO_EXPORT=0
W=/srv/opentallas-scratch2/claude/LIB-INTEG; r=$1; v=$2; D=$W/ahub/$r/$v; mkdir -p $D
[ -d $D/kit ] || cp -r $W/ahub/$r/kit $D/kit
for f in $W/ahub/views/$v/ot_nhb_zh*; do rm -f $D/kit/macros/$(basename $f); cp $f $D/kit/macros/; done
mkdir -p $D/base; for f in 6_final.odb 6_final.spef 6_final.v 6_final.sdc; do ln -f $W/ahub/$r/base/$f $D/base/$f; done
OT_AUTO_EXPORT=0 SIGNOFF_DOCKER=docker python3 -I $W/tool/tools/die_plan/signoff.py run --base $D/base --kit $D/kit --out $D/out --name libinteg_${r}_$v --image openroad/orfs:asap7lock --corners tt,ff --ff-vclk bound-ff --ff-bound-ps 202.5 --ff-vclk-contract "LIB-INTEG diagnostic re-read: record's bound-ff 202.5" --flow-tag libinteg-reread > $D/signoff.log 2>&1
echo "$r $v rc $?"
python3 -I - $D/out/signoff.json <<'P'
import json,sys
r=json.load(open(sys.argv[1]));f=r['corners']['ff'];t=r['corners']['tt'];s=r.get('short_scan') or {}
print('RESULT ff_wns',f.get('std_wns_min'),'nviol',f.get('std_nviol_min'),'start',str(f.get('std_min_start',{}).get('counts') or {k:v for k,v in (f.get('std_min_start') or {}).items() if k not in ('ports','oports')})[:200],'tt',t.get('std_wns_max'),'short',s.get('verdict'),s.get('shorts'),s.get('wall_s'),'verdict',r['verdict'],r['reasons'][:3])
P

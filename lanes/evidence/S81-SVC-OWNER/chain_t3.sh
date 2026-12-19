#!/bin/bash
# growth arm for svc_hi rs__t3 (+120.96 um): legalize taps, strict bind under ot-run, then launch with plain GPL M9 three flags
S=/srv/opentallas-scratch2/claude/S81-SVC-OWNER
G=$S/grow
cd $G
python3 -I /srv/opentallas-scratch2/claude/S81-SVC-HI-RELAUNCH/rowspread/legalize_added_taps.py g_t3.json l_t3.json svc_hi_dsdv_svc_rs__t3 > l_t3.log 2>&1 || { echo LEGALIZE_FAIL; exit 1; }
sha256sum l_t3.json > l_t3.sha
sed "s#^P=.*#P=\$S/S81-SVC-OWNER/grow/l_t3.json#" gbind2.sh > gbind_gt3.sh
echo growth t3 bind start $(date -u +%H:%M)
/home/ubuntu/.local/bin/ot-run --mem 128 --threads 8 --hosts epyc10 --dir $G -- bash gbind_gt3.sh svc_hi_dsdv_svc_rs__t3 gt3 > gt3.otrun.log 2>&1
grep -q "BIND_REPORT {'n_errors': 0, 'n_advisories': 0" gt3.otrun.log || { echo BIND_NOT_CLEAN; exit 2; }
sed "s|^G=.*|G=/srv/opentallas-scratch2/claude/S81-SVC-OWNER/grow|; s|plan_gutter_svc.json|l_t3.json|; s|private gutter plan d952c824 (budgets.gutter_block_types 12->36), plain GPL (.303), M9 three flags, strict views; NO export before the plan PR merges|private growth plan t3 +120.96um (l_t3, plain GPL, M9 three flags); export allowed via the normal path with the owed-plan-row mark: COORD 12-18|; s|plan=d952c824|plan=l_t3|; s|svcowner_gutter_|svcowner_grow_|" /tmp/gutter_launch.sh > /tmp/grow_launch_t3.sh
bash /tmp/grow_launch_t3.sh svc_hi_dsdv_svc_rs__t3 gt3 epyc10

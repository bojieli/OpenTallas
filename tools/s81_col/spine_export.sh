#!/bin/bash
# usage: spine_export.sh <kitdir> <module>   (stage-1 export; same layout as ET00 export_gen2/<odb16>)
set -e
K=$1; M=$2; BASE=$K/run/results/asap7/dp_$M/base
[ -f $BASE/6_final.odb ] || { echo NO_ODB; exit 1; }
EXP=/srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2
O=$(sha256sum $BASE/6_final.odb | cut -d' ' -f1); D=$EXP/${O:0:16}; mkdir -p $D
for f in 6_final.odb 6_final.def 6_final.sdc 6_final.spef 6_final.v $M.lef ${M}_tc.lib ${M}_bc.lib; do [ -f $BASE/$f ] && cp -f $BASE/$f $D/; done
cp -f $K/run/logs/asap7/dp_$M/base/5_2_route.json $D/ 2>/dev/null || true
cp -f $K/signoff/signoff.json $K/config.mk $K/signoff/${M}_tt.lib $K/signoff/${M}_ff.lib $D/ 2>/dev/null || true
cp -f $K/run/reports/asap7/dp_$M/base/5_route_drc.rpt $D/ 2>/dev/null || true
cd $D && python3 -c 'import hashlib,json,os; print(json.dumps({f:hashlib.sha256(open(f,"rb").read()).hexdigest() for f in sorted(os.listdir(".")) if f!="sha256.json" and os.path.isfile(f)},indent=1))' > sha256.json
echo $D

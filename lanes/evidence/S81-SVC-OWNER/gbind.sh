# usage: gbind.sh UNIT TAG  (run under ot-run): scoped strict bind of the private gutter plan copy (sha d952c824...) for one type
U=$1; TAG=$2
S=/srv/opentallas-scratch2/claude
W=$S/S81-SVC-OWNER/gutter/bind_$TAG
E=$S/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203
TL=$S/rt/c6dd94471745/tools/die_plan
AB=$E/physical/die_plan/s81/plan_of_record/native_bind/asbuilt_formg2e_crs4_lgate_1201.json
P=$S/S81-SVC-OWNER/gutter/plan_gutter_svc.json
mkdir -p $W/bound
export PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT=$E WB_NO_START_DROP=1 OT_BIND_EMIT_JOBS=1 OT_PLAN_GATE_PRE=off
cache=${E}_postbind_1203103800/_postbind/out
for f in asbuilt.json asbuilt_sources.json asbuilt.ys asbuilt_lib_stubs.sv; do ln -f "$cache/$f" "$W/bound/$f" 2>/dev/null || cp "$cache/$f" "$W/bound/$f"; done
echo "PLAN sha $(sha256sum $P | cut -c1-64)"
cd $W; python3 -I $TL/bind.py bind $P --out $W/bound --asbuilt $AB --mem 64 --strict --all-gaps --allow-src-root $E --types $U > $W/bind.log 2>&1; echo "BIND rc=$?"
python3 -I -c "
import json;r=json.load(open('$W/bound/bind_report.json'));print('BIND_REPORT',{k:r.get(k) for k in ('n_errors','n_advisories','plan_sha256')})"

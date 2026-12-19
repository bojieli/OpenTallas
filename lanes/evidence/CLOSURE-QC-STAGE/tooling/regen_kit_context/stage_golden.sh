#!/bin/bash
# stage_golden.sh UNIT SHA ODB SPEF BUNDLE [launch]  -- CLOSURE-QC-STAGE: kitless kit with the REGENERATED golden SDC context (regen/UNIT, REGEN PASS)
# + the counted lane-core views; first sign-off as a measurement (OT_AUTO_EXPORT=0)
set -euo pipefail
U=$1; SHA=$2; ODB=$3; SPEF=$4; B=$5; GO=${6:-}
W=/srv/opentallas-scratch2/claude/CLOSURE-QC-STAGE
RT=/srv/opentallas-scratch2/claude/rt/a8a46c3531e0
PLAN=$W/plan/physical/die_plan/qwen_compute/plan_of_record/plan_roll_qwen_compute_r002t.json
D=$W/g_$U
[ -e $D/kit ] && { echo "kit exists"; exit 2; }
grep -q '"lint_errors": \[\]' $W/regen/$U/REGEN.json
python3 -I -c "
import json,sys;d=json.load(open('$W/regen/$U/REGEN.json'));x=d.get('db_sdc') or {}
assert not d['lint_errors'] and x.get('n_latency_diff',0)==0 and not x.get('clk_ports_db_not_in_ctx'), 'regen context does not match the database SDC'
print('regen ok', d['files'])"
test "$(sha256sum $ODB | cut -c1-64)" = $SHA
mkdir -p $D
python3 -I $RT/tools/die_plan/kitless.py --unit $U --odb $ODB --sha $SHA --out $D/kit --export-root $W/agi_export --donor $W/regen/$U \
  --macro-root $B --spef $SPEF --plan $PLAN > $D/kitless.json 2> $D/kitless.err || { cut -c1-600 $D/kitless.err; exit 3; }
cut -c1-300 $D/kitless.err
[ -f $D/kit/POSTROUTE_SDC.json ] && { echo "UNEXPECTED post-route SDC marker"; exit 4; }
for f in constraint.sdc sdc_lint.json core_taps_ff.sdc; do cmp $W/regen/$U/$f $D/kit/$f; done
python3 -I - $B $D/kit/macros <<'EOF'
import json,sys,hashlib,glob,os,re
b,m=sys.argv[1:]
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
ch={}
for lef in sorted(glob.glob(m+"/qfd_qc_su_lane_w_l*.lef")):
    c=os.path.basename(lef)[:-4]; r=json.load(open(f"{b}/{c}/core_receipt.json"))
    assert r["valid"] and sha(lef)==r["lef_sha256"], c
    for x in ("tt","ff"): assert sha(f"{m}/{c}_{x}.lib")==sha(f"{b}/{c}/{c}_{x}.lib"), (c,x)
    ch[c]={"odb_sha256":r["final_odb_sha256"],"record_sha256":r.get("signoff_sha256"),"libs":{"tt":sha(f"{m}/{c}_tt.lib"),"ff":sha(f"{m}/{c}_ff.lib")}}
    print(c,"odb",r["final_odb_sha256"][:12],"lef",r["lef_sha256"][:12])
assert len(ch)==4, ch.keys()
json.dump({"schema":"opentallas.child_binding.v1","children":ch},open(f"{m}/child_binding.json","w"),indent=1)
EOF
cat $D/kit/config.mk | cut -c1-200
cat > $D/run.sh <<EOF
#!/bin/bash
D=$D
echo "base_sha=\$(sha256sum \$D/kit/base/6_final.odb | cut -c1-64) rt=$RT start=\$(date -u +%FT%TZ)" > \$D/so.log
cd \$D && ot-heavy --mem 64 -- env OT_AUTO_EXPORT=0 python3 -I $RT/tools/die_plan/signoff.py run --base \$D/kit/base --kit \$D/kit --sdc \$D/kit/constraint.sdc --name $U --corners tt,ff --margin-policy nominal --image openroad/orfs:latest --docker docker --out \$D/so0 >> \$D/so.log 2>&1
echo "EXIT \$? \$(date -u +%FT%TZ)" >> \$D/so.log
EOF
chmod +x $D/run.sh; echo STAGED $D
if [ "$GO" = launch ]; then cd $D && (nohup setsid ./run.sh > run.out 2>&1 < /dev/null &); echo LAUNCHED; fi

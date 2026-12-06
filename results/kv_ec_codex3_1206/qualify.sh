#!/bin/bash
set -euo pipefail
root=$(cd .. && pwd)
tools=/srv/opentallas-scratch2/claude/rt/bfc43c18f866/tools
base=$PWD/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
metrics=$PWD/run/logs/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base/5_2_route.json
for file in 6_final.odb 6_final.spef 6_final.def 6_final.gds 6_final.v kv3_hgcol_ec.lef; do
    test -s "$base/$file"
done
jq -e '."detailedroute__route__drc_errors" == 0' "$metrics" >/dev/null
grep -q "^AC_FRESH_DRC markers=" fresh_final.log
if [[ ! -s merged_gds_drc/verdict.json ]]; then
    bash merge-eco.sh >merged-drc.log 2>&1
fi
parent_sha=$(sha256sum "$base/6_final.def" | cut -d" " -f1)
jq -e --arg parent "$parent_sha" '
    .verdict == "PASS" and .parent_def_sha256 == $parent and .empty_allowed == [] and
    (.cores | sort) == ["kv3_head_eighth_e0", "kv3_head_eighth_e2", "kv3_head_eighth_e6"] and
    .nested_logic_checked and .new_hardcore == 0 and .new_parent == 0 and .new_unchecked == 0
' merged_gds_drc/verdict.json >/dev/null
OT_AUTO_EXPORT=0 python3 -I "$tools/die_plan/signoff.py" run --docker "$root/docker-user" \
    --base "$base" --kit "$PWD" --name kv3_hgcol_ec --corners tt,ff --out "$PWD/signoff" >signoff.log 2>&1 || signoff_exit=$?
python3 "$root/tap_receipt.py" signoff
if [[ ${signoff_exit:-0} != 0 ]]; then
    exit "$signoff_exit"
fi
jq -e '.verdict == "SIGNED" and .policy.period_ps == 833 and .checks.setup_tt.wns_ps >= -42 and
    .checks.hold_ff.verdict == "PASS" and .checks.drc.count == 0 and
    .internal_hold.complete and .internal_hold.violators == 0 and .internal_hold.wns_ps >= 0 and
    .checks.drc.odb_sha256 == .inputs.odb_sha256 and
    .checks.short_scan.verdict == "PASS" and .checks.short_scan.shorts == 0 and
    .checks.short_scan.short_pairs == 0 and .checks.short_scan.odb_sha256 == .inputs.odb_sha256 and
    .checks.merged_gds_drc.verdict == "PASS"' signoff/signoff.json >/dev/null
src_commit=$(jq -er '.provenance.commit | select(test("^[0-9a-f]{40}$"))' PROVENANCE.json)
python3 -I "$tools/autopilot/export_view.py" --kit "$PWD" --base "$base" \
    --signoff "$PWD/signoff/signoff.json" --out "$PWD/routed-view" --die kv \
    --src-commit "$src_commit" \
    --note "CODEX3-KVEC routed, 833 ps, equivalence pending" >export.json
jq -e '.complete == true' export.json >/dev/null

#!/bin/bash
set -euo pipefail
merge_unit=oth-ubuntu-1607860-1796557051
root=$(cd .. && pwd)
tools=/srv/opentallas-scratch2/claude/rt/bfc43c18f866/tools
base=$PWD/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base

test -f finish-transfer.ok
for manifest in primary-route.sha256 extracted-route.sha256 finish-artifacts.sha256; do
    sha256sum -c "$manifest"
done
grep -q "^AC_FRESH_DRC markers=" fresh_final.log
OT_AUTO_EXPORT=0 python3 -I "$tools/die_plan/signoff.py" run --docker "$root/docker-user" \
    --base "$base" --kit "$PWD" --name kv3_hgcol_ec --corners tt,ff --out "$PWD/signoff-native" >signoff-native.log 2>&1 ||
    native_exit=$?
test "${native_exit:-0}" -le 1
jq -e '.verdict == "SIGNED" or
       ((.reasons | length) == 1 and (.reasons[0] | startswith("merged_gds_drc: NOT RUN")))' \
    signoff-native/signoff.json >/dev/null

while [[ ! -s merged_gds_drc/verdict.json ]]; do
    systemctl --user is-active --quiet "$merge_unit.scope" ||
        { echo "Merged DRC ended before its verdict" >&2; exit 1; }
    sleep 15
done
parent_sha=$(sha256sum "$base/6_final.def" | cut -d" " -f1)
jq -e --arg parent "$parent_sha" '
    .verdict == "PASS" and .parent_def_sha256 == $parent and .empty_allowed == [] and
    (.cores | sort) == ["kv3_head_eighth_e0", "kv3_head_eighth_e2", "kv3_head_eighth_e6"] and
    .nested_logic_checked and .new_hardcore == 0 and .new_parent == 0 and .new_unchecked == 0
' merged_gds_drc/verdict.json >/dev/null
for manifest in primary-route.sha256 extracted-route.sha256 finish-artifacts.sha256; do
    sha256sum -c "$manifest"
done
mkdir signoff
for item in signoff-native/*; do
    if [[ ${item##*/} == signoff.json ]]; then
        cp "$item" signoff/signoff.json
    else
        cp -al "$item" signoff/
    fi
done
python3 -I "$tools/die_plan/signoff.py" verdict "$PWD/signoff/signoff.json" --rejudge --write \
    --rejudge-note "Attach completed merged DRC to the same SHA-verified routed ODB/SPEF/DEF measurements" \
    >signoff-rejudge.log 2>&1
python3 "$root/tap_receipt.py" signoff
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
    --src-commit "$src_commit" --note "CODEX3-KVEC routed, 833 ps, equivalence pending" >export.json
jq -e '.complete == true' export.json >/dev/null

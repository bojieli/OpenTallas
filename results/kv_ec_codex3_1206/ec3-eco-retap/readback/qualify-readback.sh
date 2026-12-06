#!/bin/bash
set -euo pipefail
merge_unit=oth-ubuntu-1607860-1796557051
while [[ ! -s merged_gds_drc/verdict.json ]]; do
    systemctl --user is-active --quiet "$merge_unit.scope" ||
        { echo "Merged DRC producer ended without a verdict" >&2; exit 1; }
    sleep 15
done
jq -e '.verdict == "PASS"' merged_gds_drc/verdict.json >/dev/null
while [[ ! -f finish-transfer.ok ]]; do
    [[ ! -f finish-transfer.failed ]] || { echo "Native finish transfer failed" >&2; exit 1; }
    sleep 15
done
sha256sum -c primary-route.sha256
sha256sum -c extracted-route.sha256
sha256sum -c finish-artifacts.sha256
bash ../qualify.sh

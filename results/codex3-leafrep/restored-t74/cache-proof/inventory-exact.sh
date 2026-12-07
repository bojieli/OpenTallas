#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
source="$PWD/distributed.wGbX7srl"
out=$(mktemp -d "$PWD/final-inventory.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
ln "$source/merged/merged.gds" "$out/"
ln "$source/initial_owner_status.json" "$out/"
(cd "$out"; sha256sum merged.gds initial_owner_status.json) > "$out/input.sha256"
uid=$(id -u)
test "$uid" -ne 0
docker run --rm --user "$uid:$(id -g)" --cpus 4 -e HOME=/tmp     -v "$PWD/tools:/tools:ro" -v "$out:/out" openroad/orfs:asap7lock     klayout -b -r /tools/inventory_pya.py -rd gds_path=/out/merged.gds         -rd design_name=s81p_ot_s81sl_leaf__t74 -rd policy_path=/out/initial_owner_status.json         -rd count_path=/out/empty_hierarchy.json > "$out/inventory.log" 2>&1
test -s "$out/empty_hierarchy.json"
sha256sum "$out/empty_hierarchy.json" > "$out/output.sha256"

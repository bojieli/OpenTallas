#!/usr/bin/env bash
set -euo pipefail
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
tool=$rt/tools/physloop/actions/short_scan.py
db=run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base/6_final.odb
test -s "$db"
sha256sum "$tool" "$db" > short_scan.inputs.sha256
docker run --rm --user "$(id -u):$(id -g)" --cpus=2 -e HOME=/tmp \
  -v "$PWD:/work" -v "$tool:/short_scan.py:ro" -e SS_DB="/work/$db" \
  -e SS_OUT=/work/short_scan.json openroad/orfs:asap7lock \
  /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -exit /short_scan.py

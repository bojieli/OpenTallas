#!/usr/bin/env bash
# From the private ea kit, stage ingress.tcl as retime.tcl and the CORRIDOR2
# hook as pre_detail.tcl. Enable incremental-rank, two-rank and shared-first-rank.
set -euo pipefail
bash measure.sh two
test -s cor-grt.odb
docker run --rm --user "$(id -u):$(id -g)" --cpus=2 \
    -e HOME=/tmp -e VARIANT=ingress -e EXPECTED_RANKS=2 -v "$PWD:/work" \
    openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -exit /work/audit.py
base=run/results/asap7/hc_kv3_hgcol_ea__319_68x1520_64/base
ln cor-grt.odb "$base/5_1_grt.odb"
cp constraint.sdc "$base/5_1_grt.sdc"
sha256sum input.odb input-arrivals.tsv retime.tcl shared_first_cut.tcl pre_detail.tcl cor-grt.odb > shared-build.sha256

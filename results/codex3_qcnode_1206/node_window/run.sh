#!/usr/bin/env bash
set -euo pipefail
test "$(id -u)" -ne 0
mkdir out out/win
run=(docker run --rm --user "$(id -u):$(id -g)" --memory 28g -e HOME=/tmp
     -v "$PWD:/work" -w /work openroad/orfs:asap7lock)
"${run[@]}" klayout -b -r /work/check_scope.py > out/scope.log 2>&1
python3 compare.py prepare
"${run[@]}" bash -euc '
for type in merged parent_only macros_only; do
  klayout -b -r /work/tool-b80/merged_gds_drc_pya.py -rd mode=window \
    -rd in_gds=/work/new/$type.gds -rd cells_json=/work/out/node_cells.json \
    -rd margin_um=5 -rd out_prefix=/work/out/win/$type > /work/out/win/$type.clip.log 2>&1 &
  case "$type" in merged) mp=$!;; parent_only) pp=$!;; macros_only) qp=$!;; esac
done
rc=0; for pid in "$mp" "$pp" "$qp"; do wait "$pid" || rc=1; done
test "$rc" = 0
for type in merged parent_only macros_only; do
  klayout -b -r /work/new/beol.lydrc -rd in_gds=/work/out/win/${type}_0.gds \
    -rd report_file=/work/out/win/${type}_0.lyrdb > /work/out/win/$type.deck.log 2>&1 &
  case "$type" in merged) mp=$!;; parent_only) pp=$!;; macros_only) qp=$!;; esac
done
rc=0; for pid in "$mp" "$pp" "$qp"; do wait "$pid" || rc=1; done
test "$rc" = 0
klayout -b -r /work/tool-b80/merged_gds_drc_pya.py -rd mode=shorts -rd win_dir=/work/out/win > /work/out/win/shorts.log 2>&1'
python3 compare.py judge

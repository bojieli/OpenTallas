#!/bin/bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude/CODEX3-HEADCLK
R=$D/r_extract_e8
S=$D/clock_firstpass64
clock_unit=codex3-headclk-clock-firstpass64-e13.service
remote=(ssh -n -o ConnectTimeout=90 epyc13)
until "${remote[@]}" test -s "$S/local_summary.json"; do
  if ! "${remote[@]}" systemctl --user is-active --quiet "$clock_unit"; then
    "${remote[@]}" test -s "$S/local_summary.json" ||
      { printf '%s\n' 'First-pass clock ended without an extracted receipt' >&2; exit 1; }
  fi
  sleep 30
done
rsync -a -e 'ssh -o ConnectTimeout=90' --include='kit/' --include='kit/clock/' \
  --include='kit/clock/tree.json' --include='combo_drt.odb' --include='combo_drc.rpt' \
  --include='combo_*.spef' --include='tap_arrivals_*.json' --include='obstruction_coverage.json' \
  --include='local_extracted.sha256' --include='local_summary.json' --include='route.log' \
  --exclude='*' "epyc13:$S/" local7/ </dev/null
(
  cd local7
  mv local_extracted.sha256 extracted_source.sha256
  sha256sum --quiet -c extracted_source.sha256
)
ln local7/kit/clock/tree.json kit/clock/tree.json
sha256sum kit/clock/tree.json local7/combo_drt.odb local7/combo_{TT,FF}.spef \
  local7/tap_arrivals_*.json >local7/local_extracted.sha256
grep -qx OT_DETAIL_ROUTE_COMPLETE local7/route.log
export CODEX3_LOCAL_DRT_MARKERS
CODEX3_LOCAL_DRT_MARKERS=$(sed -n 's/.*Number of violations = \([0-9][0-9]*\)\./\1/p' local7/route.log | tail -1)
[[ "$CODEX3_LOCAL_DRT_MARKERS" =~ ^[0-9]+$ ]]
SPEF="$R/kit/run/results/asap7/dp_hd_lep0N/base/6_final.spef"
test "$(tail -1 "$SPEF")" = '*END'
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts epyc8 --dir "$PWD" --mem 48 --threads 12 \
  -- bash retime_local7.sh lep0N "$R/kit" "$R/rebalanced_firstpass64"

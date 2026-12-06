#!/bin/bash
set -euo pipefail
part=$1
kit=$(realpath "$2")
out=$(realpath -m "$3")
clock=$PWD
route=$clock/local7
export CODEX3_LOCAL_DRT_MARKERS
CODEX3_LOCAL_DRT_MARKERS=$(sed -n 's/.*Number of violations = \([0-9][0-9]*\)\./\1/p' "$route/route.log" | tail -1)
[[ "$CODEX3_LOCAL_DRT_MARKERS" =~ ^[0-9]+$ ]]
tree=$clock/kit/clock/tree.json
bound=$out/clock_sources
sha256sum --quiet -c "$route/local_extracted.sha256"
python3 -I -B - "$route" <<'PY'
import hashlib
import json
from pathlib import Path
import sys
route = Path(sys.argv[1])
record = json.loads((route / 'obstruction_coverage.json').read_text())
with (route / 'combo_drt.odb').open('rb') as stream:
    if record['routed_odb_sha256'] != hashlib.file_digest(stream, 'sha256').hexdigest():
        raise ValueError('Obstruction coverage and routed-clock ODB differ')

summary = json.loads((route / 'local_summary.json').read_text())
expected_spef = {f'combo_{corner}-{slew}.spef'
                 for corner in ('TT', 'FF') for slew in (30, 120, 300)}
if set(summary['spef_sha256']) != expected_spef:
    raise ValueError('Clock receipt does not cover every corner and slew SPEF')
for name, expected in summary['spef_sha256'].items():
    with (route / name).open('rb') as stream:
        if hashlib.file_digest(stream, 'sha256').hexdigest() != expected:
            raise ValueError(f'Clock SPEF digest mismatch: {name}')
PY
for slew in 30 120 300; do
  C=$bound/slew$slew
  mkdir -p "$C/kit/clock" "$C/out"
  ln "$tree" "$C/kit/clock/tree.json"
  ln "$route/combo_drt.odb" "$C/out/combo_drt.odb"
  for corner in TT FF; do
    ln "$route/combo_$corner-$slew.spef" "$C/out/combo_$corner.spef"
    ln "$route/tap_arrivals_$corner-$slew.json" "$C/out/tap_arrivals_$corner.json"
  done
  sha256sum "$C/kit/clock/tree.json" "$C/out/combo_drt.odb" "$C"/out/combo_*.spef \
    "$C"/out/tap_arrivals_*.json >"$C/out/extracted.sha256"
  for f in bind_extracted.py docker_user.sh dump_clock_pins.py retime.sh retime_signoff.py; do
    ln "$clock/$f" "$C/$f"
  done
  if (cd "$C" && CODEX3_LOCAL_SLEW_PS=$slew bash retime.sh "$part" "$kit" "$out/slew$slew"); then
    printf 'STA finished with signed tool verdict for %s ps entry slew\n' "$slew"
  else
    printf 'STA returned %s at %s ps entry slew. See the saved timing record.\n' "$?" "$slew"
  fi
done
python3 -I -B "$clock/summarize_local_sta.py" "$out"

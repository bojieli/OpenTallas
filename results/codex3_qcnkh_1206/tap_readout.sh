#!/usr/bin/env bash
set -euo pipefail
d=$PWD
base=$d/core-timing
test "$(id -u)" -ne 0
img=$(cat "$base/hold_eco/image.txt")
or=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
cd "$d/tapcheck"
python3 - "$base" <<'PY'
from pathlib import Path
import re
import sys
base = Path(sys.argv[1])
for corner in ("tt", "ff"):
    session = (base / f"qualified/{corner}/run.tcl").read_text()
    start = session.index("proc ot_ps_ckarr")
    end = session.index("\nproc ", start + 1)
    header = session[:session.index("\nso CORNER")]
    # At this point the clock and SPEF are loaded, but vclk has not yet been
    # matched to measured pin-flop insertion. Internal paths do not use vclk.
    tcl = header + "\n" + session[start:end] + "\nsource /tapout/readout.tcl\n"
    Path(f"{corner}.tcl").write_text(tcl)
PY
for c in tt ff; do
  vclk_ps=$(python3 - "$base/qualified/$c/run.log" <<'PYVCLK'
import re
from pathlib import Path
import sys
log = Path(sys.argv[1]).read_text()
rows = re.findall(r"^SO FF_VCLK applied mode pin_flop_mean clock vclk latency_ps (\S+) samples 2584 missing 0 clocks 1 forwarded_excluded 0$", log, re.M)
if len(rows) != 1:
    raise RuntimeError("expected one measured IO clock reference")
print(rows[0])
PYVCLK
)
  docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -e CORNER="$c" -e VCLK_PS="$vclk_ps" \
    -v "$base:/base:ro" -v "$base/qualified:/qual:ro" -v "$PWD:/tapout" \
    "$img" "$or" -threads 4 -no_init -exit "/tapout/$c.tcl" > "$c.log" 2>&1
  grep '^NKH_' "$c.log"
done
sha256sum "$base"/qualified/base/6_final.{odb,spef} {tt,ff}.{tsv,tcl,log} > SHA256SUMS

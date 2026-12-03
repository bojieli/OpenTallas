#!/usr/bin/env bash
# default-off equality, dated equality against delayed stock, one wrong-phase mutant (port 3); 16 ports, 8 contexts.
set -euo pipefail
here=$(dirname "$(readlink -f "$0")"); R=$(cd "$here/../../.." && pwd)
w=$(mktemp -d); trap 'rm -rf "$w"' EXIT
python3 -I "$R/tools/qwen_kv_die/vrow_phase_variant.py" --check
python3 -I - "$R" "$w" <<'PY'
import re, sys
from pathlib import Path
R, w = map(Path, sys.argv[1:3])
n = 'ot_qwen_tp8_pv_wide_ctl_tbf_vrow'
stock = re.search(rf'^module {n} \([\s\S]*?^endmodule\b', (R/'rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv').read_text(), re.M)[0]
cand = (R/f'rtl/hdc/nearhbm/{n}_phase.sv').read_text()
(w/'stock.sv').write_text(stock + '\n')
mut = cand.replace('_phase #', '_mutant #', 1).replace('ISSUE_PHASE[5*wp+:5]};', 'ISSUE_PHASE[5*wp+:5]}+(wp==3);', 1)
assert mut != cand
(w/'mutant.sv').write_text(mut)
PY
cp "$here/tb.sv" "$here/schedules.svh" "$w/"
(cd "$w" && iverilog -g2012 -s tb -o t.vvp stock.sv "$R/rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf_vrow_phase.sv" mutant.sv tb.sv && vvp t.vvp | tee t.log
 test "$(grep -c '^ISSUE_PHASE' t.log)" -eq 16 && ! grep -qi fatal t.log)
echo "PASS kv_vrow_phase"

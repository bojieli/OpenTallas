#!/bin/bash
set -euo pipefail
route=$(pwd)
source "$route/require-fleet.sh"
k="$route/inputs/svc_hi_dsdv_svc_rs__t4"
p="$route/contract"
mkdir "$p"
ln "$k/config.mk" "$p/config.mk"
ln "$route/inputs/candidate-plan.json" "$p/kit_plan.json"
rt=/srv/opentallas-scratch2/claude/rt/193e964c8e2d/tools/autopilot
python3 -I - "$route" <<'PY'
from pathlib import Path
import json,sys
root=Path(sys.argv[1])
cfg=json.loads((root/'generation-inputs.json').read_text())
cfg['gen_env']['OT_S81_SVC_SITE_PACK']='1'
(root/'contract/inputs-with-overlay.json').write_text(json.dumps(cfg,indent=2)+'\n')
PY
python3 -I "$route/provenance.py" "$route/spec/spec.json" "$p" "$p/inputs-with-overlay.json"
python3 -I "$rt/env_provenance.py" check "$p"
python3 -I "$k/kit_preflight.py" "$k" --plan "$p/kit_plan.json" --contract --out "$p/contract_preflight.json"

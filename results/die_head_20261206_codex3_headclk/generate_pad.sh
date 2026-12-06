#!/bin/bash
set -euo pipefail
python3 -I -B prepare_pad.py
python3 -I -B - <<'PY'
import json
import os
import subprocess
import sys
from pathlib import Path
cwd = Path.cwd()
p = cwd.parent.parent
snap = p / 'kw45/snap_s81_head/s81_head_r18w14a_1130'
stage = cwd / 'input/rebind'
os.environ.update(OT_REPO_ROOT=str(snap), OT_PLAN_ROOT=f'{stage}:{snap}', PYTHONDONTWRITEBYTECODE='1')
args = json.loads(Path('pad_argv.json').read_text())
subprocess.run([sys.executable, '-B', str(cwd/'tools/die_trial.py'), *args],
               cwd=snap, check=True)
PY

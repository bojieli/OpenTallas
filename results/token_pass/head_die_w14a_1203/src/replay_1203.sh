#!/bin/bash
set -euo pipefail
d=/srv/opentallas-scratch2/claude/HEAD-FULL-DIE/FUNC/die
lb=${1:?requires a measured and verified calibration LB}
[[ "$lb" =~ ^[0-9]{4}$ ]]
cd "$d"
test -x obj_die/sim
log=$(mktemp -d "$d/replay_1203.XXXXXXXX")
common=(+DIR="$d/img_sk11" +OT_ROM_DIR="$d/img_sk11" +NPOS=2 +GAP=10357 +GO_AT=400 +MAXC=24000 +LB="$lb" +EXP_ROW=21946 +EXP_BITS=4173a558)
./obj_die/sim "${common[@]}" > "$log/golden.log" 2>&1
./obj_die/sim "${common[@]}" +BOOST_ROW0=28160 > "$log/boost_wrong_expected.log" 2>&1
python3 -I - "$log" "$lb" <<'PY'
from pathlib import Path
import hashlib
import json
import re
import sys

directory = Path(sys.argv[1])
paths = [directory / name for name in ("golden.log", "boost_wrong_expected.log")]
positive, negative = [path.read_text() for path in paths]
rows = r"^DIE_SPINE_RESULT pos(\d+) row(\d+) bits([0-9a-fA-F]+) flt(\d+) go_to_result(\d+)$"
result, mutation = [re.findall(rows, text, re.M) for text in (positive, negative)]
assert len(result) == 2 and len(mutation) == 2, (result, mutation, directory)
assert all(row[1:4] == ("21946", "4173a558", "0") for row in result), result
assert all(row[1:4] == ("28167", "7f000000", "0") for row in mutation), mutation
assert re.search(r"^DIE_SPINE PASS positions2$", positive, re.M), directory
assert re.search(r"^DIE_SPINE FAIL results2 of2 bad2$", negative, re.M), directory
assert all(int(row[-1]) > 0 for row in result + mutation), (result, mutation)
receipt = {
    "scope": "W14a landed generated HEAD spine/chain, test-only START-v5, stubbed off-path leaves and one real tile",
    "lb_cycles": int(sys.argv[2]),
    "golden": result,
    "negative_control": mutation,
    "log_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
}
(directory / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
print("HEAD FUNC positive 2/2, negative control caught 2/2", directory, json.dumps(receipt))
PY

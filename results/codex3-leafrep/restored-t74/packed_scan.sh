#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
export KIT="$PWD/kit" THREADS=4
source evidence/common.sh short-packed
python3 - "$audit/short_scan.py" "$out/short_scan_stream.py" <<'PY'
from pathlib import Path
import sys
original, adapted = map(Path, sys.argv[1:])
text = original.read_text()
replacements = (
    ("def collect(block, odb, def_path):", "def collect(block, odb, def_path, record):"),
    ("        layers.setdefault(layer, []).append((box[0], box[1], box[2], box[3], net))",
     "        record(layer, box, net)"),
)
for old, new in replacements:
    if text.count(old) != 1:
        raise SystemExit("unexpected original shape collector")
    text = text.replace(old, new)
adapted.write_text(text)
PY
g++ -std=c++20 -O3 -Wall -Wextra -Werror -static "$audit/short_sweep.cpp" -o "$out/short_sweep"
PYTHONPATH="$audit" python3 - "$out" <<'PY'
from pathlib import Path
import random
import struct
import subprocess
import sys
from short_scan import overlaps

out = Path(sys.argv[1])
data = out / "reference-test.bin"
rng = random.Random(1206)
for scale in ((1, 2), (80, 1), (1, 80), (100, 100)):
    for case in range(24):
        shapes = [(0, 0, 20, 20, 0), (20, 0, 40, 20, 1), (0, 20, 20, 40, 2),
                  (-1, -201, 1, -199, 3), (0, -200, 20, 20, 4), (20, 20, 20, 30, 5)]
        for _ in range(case * 7):
            x, y = rng.randrange(-301, 701), rng.randrange(-351, 751)
            w, h = rng.randrange(-1, 23) * scale[0], rng.randrange(-1, 23) * scale[1]
            shapes.append((x, y, x+w, y+h, rng.randrange(11)))
        data.write_bytes(b"".join(struct.pack("<iiiiI", *shape) for shape in shapes))
        actual = subprocess.check_output([out / "short_sweep", data], text=True).splitlines()
        expected, _ = overlaps(shapes)
        observed = {tuple(map(int, row.split()[:2])) for row in actual[1:]}
        if int(actual[0]) != len(shapes) or observed != expected:
            raise SystemExit(f"sweep parity failed for {scale=} {case=}")
print("PACKED_SCAN 96 reference comparisons passed")
PY
"${run[@]}" -e PYTHONPATH=/out -e SS_DB="/work/run/results/$base/6_final.odb" -e SS_OUT=/out/short_scan.json -e SS_SWEEP=/out/short_sweep "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 4 -python -exit /audit/packed_scan.py' > "$out/short.log" 2>&1
test -s "$out/short_scan.json"
sha256sum "$r/6_final.odb" "$audit/short_scan.py" "$out/short_scan_stream.py" "$audit/packed_scan.py" "$audit/short_sweep.cpp" "$out/short_scan.json" > "$out/sha256"

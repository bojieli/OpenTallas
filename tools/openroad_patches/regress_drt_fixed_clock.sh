#!/bin/bash
# From tools/openroad_patches inside an admitted fleet job:
#   ./build_image.sh /absolute/scratch2/lane/build "$PWD/series_ot7" openroad/orfs:asap7lock-ot7 16
#   ./regress_drt_fixed_clock.sh openroad/orfs:asap7lock-ot7 /absolute/scratch2/lane/replay
# Use OT_KIT_ORFS_IMAGE=openroad/orfs:asap7lock-ot7 OT_ECO2_PRESERVE_FIXED=1 for ECO2.
# Set OT_TEST_OPENROAD to mount a newly linked executable in the image.
set -euo pipefail
image=${1:?patched image}
out=${2:?new output directory}
mkdir "$out"
out=$(cd "$out" && pwd)
here=$(cd "$(dirname "$0")" && pwd)
bin=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
extra=()
if [[ -n ${OT_TEST_OPENROAD:-} ]]; then
  extra+=(--mount "type=bind,src=$OT_TEST_OPENROAD,dst=$bin,readonly")
fi
for mode in 0 1 reseat; do
  knob=$mode
  reseat=0
  if [[ $mode == reseat ]]; then knob=1; reseat=1; fi
  arm=$out/$mode
  mkdir "$arm"
  for stage in route check; do
    docker run --rm --network none --cpus 4 --memory 5g --user "$(id -u):$(id -g)" \
      -v "$here:/fixture:ro" -v "$arm:/out" "${extra[@]}" -e OUT=/out \
      -e "STAGE=$stage" -e "RESEAT=$reseat" -e "OT_DRT_PRESERVE_FIXED=$knob" "$image" \
      "$bin" -threads 4 -no_init -exit /fixture/regress_drt_fixed_clock.tcl >"$arm/$stage.log" 2>&1
  done
  python3 - "$arm" "$mode" <<'CHECK'
import re
import sys
from pathlib import Path

arm = Path(sys.argv[1])
counts = re.findall(r"^ROUTE_DRVS (\d+)$", (arm / "route.log").read_text(), re.M)
assert len(counts) == 1, f"{arm}: expected one router count, got {counts}"
router = int(counts[0])


def read_report(path):
    text = path.read_text()
    blocks = re.split(r"^violation type: ", text, flags=re.M)
    assert not blocks.pop(0).strip(), f"{path}: unrecognized header"
    shorts = set()
    for block in blocks:
        if block.splitlines()[0] == "Short":
            srcs = re.search(r"^\s*srcs: (.*)$", block, re.M)
            bbox = re.search(r"^\s*bbox = (.*)$", block, re.M)
            assert srcs and bbox, f"{path}: malformed Short"
            shorts.add((tuple(sorted(srcs[1].split())), bbox[1]))
    return len(blocks), shorts


n_router, reported = read_report(arm / "router.rpt")
n_fresh, fresh = read_report(arm / "final.rpt")
assert router == n_router, (router, n_router)
print(f"mode={sys.argv[2]} router={router} fresh={n_fresh} fresh_short_sites={len(fresh)}")
if sys.argv[2] == "0":
    assert router == 0 and len(fresh) == 2, "stock false-clean case must reproduce"
elif sys.argv[2] == "reseat":
    assert router == n_fresh == 0, "adjacent-row placement should be clean"
else:
    assert router == n_fresh == len(fresh) == 1 and fresh == reported, (reported, fresh)
CHECK
done

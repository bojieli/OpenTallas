set -eu
s=/dev/shm/CODEX-R
img=openroad/orfs:asap7lock
ord=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
d=(docker run --rm --network none -u "$(id -u):$(id -g)" -v "$s/arm2:/in:ro" -v "$s/arm2g:/out")
"${d[@]}" "$img" "$ord" -python -threads 4 -exit /out/repair_guides.py /in/guided.odb /out/repaired.odb /in/route.log > "$s/arm2g/repair.log"
"${d[@]}" -e X_IN=/out/repaired.odb -e X_OUT=/out/5_2_route.odb -e X_DIR=/out -e X_THREADS=24 "$img" "$ord" -no_init -threads 24 -metrics /out/5_2_route.json -exit /out/route.tcl > "$s/arm2g/route.log"

set -eu
k=/srv/opentallas-scratch2/claude/REDESIGN-SERDES/t1_breg_b/gen/serdes__t1__clb45db5be
b=$k/run/results/asap7/dp_serdes__t1__clb45db5be/base
s=/dev/shm/CODEX-R
o=$s/arm4
src=/srv/opentallas-scratch2/claude/rt/5d91c6065e81/tools/die_plan/post_route_drv

docker run --rm --network none -u "$(id -u):$(id -g)" -v "$s:/out" -v "$b:/in:ro" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -threads 4 -exit /out/seat.py /in/5_2_route.odb /out/arm4/plan.tsv /out/arm4/sites.tsv
python3 -I "$o/build_hooks.py" "$s/arm1" "$o"

d=(docker run --rm --network none -u "$(id -u):$(id -g)" -v "$o:/out" -v "$b:/in:ro" -v "$k:/work:ro" -v "$src:/ro:ro")
img=openroad/orfs:asap7lock
ord=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
"${d[@]}" -e E_IN=/in/5_2_route.odb -e E_OUT=/out/placed.odb -e E_LIST=/out/plan.tsv -e E_DIR=/out -e E_PGDIR=/work -e E_TAPS=/out/taps.txt "$img" "$ord" -no_init -threads 8 -exit /out/insert.tcl > "$o/insert.log"
test -s "$o/placed.odb"
"${d[@]}" "$img" "$ord" -no_init -threads 12 -exit /out/route_changed.tcl > "$o/grt.log"
"${d[@]}" -e X_IN=/out/native_guides.odb -e X_OUT=/out/5_2_route.odb -e X_DIR=/out -e X_THREADS=12 "$img" "$ord" -no_init -threads 12 -metrics /out/5_2_route.json -exit /out/route.tcl > "$o/route.log"

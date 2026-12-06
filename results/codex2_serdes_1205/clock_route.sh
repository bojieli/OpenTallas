set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
o=$d/clock
img=openroad/orfs:asap7lock
ord=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
scripts=/tools/post_route_drv
docker_args=(docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$o:/out" -v "$d/seed:/in:ro" -v "$d/src/tools/die_plan:/tools:ro")
"${docker_args[@]}" -e E_IN=/in/5_2_route.odb -e E_LIST=/out/plan.tsv -e E_OUT=/out/placed.odb -e E_DIR=/out -e E_PGDIR=/in "$img" "$ord" -no_init -threads 6 -exit "$scripts/capskew_eco_insert.tcl" > "$o/insert.log" 2>&1
test -s "$o/placed.odb"
"${docker_args[@]}" "$img" "$ord" -python -exit "$scripts/capskew_eco_guides.py" /out/placed.odb /out/guided.odb /out/moved.txt /out/ripped.txt > "$o/guides.log" 2>&1
"${docker_args[@]}" -e X_IN=/out/guided.odb -e X_OUT=/out/5_2_route.odb -e X_DIR=/out -e X_THREADS=12 "$img" "$ord" -no_init -threads 12 -metrics /out/5_2_route.json -exit "$scripts/capskew_eco_route.tcl" > "$o/route.log" 2>&1
test ! -s "$o/unrouted.txt"


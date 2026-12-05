set -eu
s=/dev/shm/CODEX-R
k=/srv/opentallas-scratch2/claude/REDESIGN-SERDES/t1_breg_b/gen/serdes__t1__clb45db5be
b=$k/run/results/asap7/dp_serdes__t1__clb45db5be/base
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$s:/out" -v "$b:/in:ro" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -threads 4 -exit /out/seat.py /in/5_2_route.odb /out/arm1/plan.tsv /out/arm2/sites.tsv

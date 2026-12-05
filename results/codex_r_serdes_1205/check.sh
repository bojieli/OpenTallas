set -eu
k=/srv/opentallas-scratch2/claude/REDESIGN-SERDES/t1_breg_b/gen/serdes__t1__clb45db5be
b=$k/run/results/asap7/dp_serdes__t1__clb45db5be/base
o=/dev/shm/CODEX-R/seed_drc
printf '%s\n' 'read_db /base/6_final.odb' 'drt::check_drc -output_file /out/check.rpt' > "$o/check.tcl"
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$o:/out" -v "$b:/base:ro" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /out/check.tcl
awk '/^violation type:/{n++} END{print "fresh final-ODB standalone markers",n+0}' "$o/check.rpt"

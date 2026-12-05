#!/bin/bash
set -eu
r=$PWD/run/results/asap7/dp_kv3_hgi/base
mkdir -p "$PWD/fresh"
printf 'read_db /in/6_final.odb\ndrt::check_drc -output_file /out/final.rpt\n' > fresh/run.tcl
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$r:/in:ro" -v "$PWD/fresh:/out" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit -threads 16 /out/run.tcl > fresh/log 2>&1
test -f fresh/final.rpt
sha256sum "$r/6_final.odb" fresh/final.rpt > fresh/source.sha256
awk '/^violation type:/{n++}END{print n+0}' fresh/final.rpt > fresh/markers

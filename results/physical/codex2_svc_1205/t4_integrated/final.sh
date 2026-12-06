#!/bin/bash
set -eu
label=$1
odb=$2
legal=$3
k=$(realpath ../kit)
exec docker run --rm --user "$(id -u):$(id -g)" --cpus 4 --memory 24g --memory-swap 24g -e ECO_DB="/in/$(basename "$odb")" -e RESET_MANIFEST=/code/candidate2/reset-waveforms.tsv -e LEGAL_INPUT="$legal" -e ECO_SDC=/work/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/2_floorplan.sdc -v "$k:/work:ro" -v "$(dirname "$(realpath "$odb")"):/in:ro" -v "$PWD:/code:ro" -v "$PWD/$label:/out" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /code/final.tcl

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$(dirname "$PWD")
kit=$arm/kit
parent=run/results/asap7/dp_ot_s81sl_leaf__t74/base/6_final.def
mkdir -p prewitness
(cd "$kit"; printf '%s  %s\n' bf2d38a320cae21e54f63ca6570064aded0ca2db09c34d800ce868a082b9da56 "$parent" | sha256sum -c)
(cd "$kit"; sha256sum macros/*.lef "$parent") > prewitness/input.sha256
uid=$(id -u)
test "$uid" -ne 0
image=openroad/orfs:asap7lock
docker image inspect "$image" --format '{{.Id}}' > prewitness/image.txt
docker run --rm --user "$uid:$(id -g)" --cpus 3 -e HOME=/tmp \
    -v "$kit:/work:ro" -v "$PWD/prewitness:/out" \
    -v "$PWD/trimmed-witness-parent.tcl:/witness-parent.tcl:ro" "$image" \
    /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 3 -no_init -exit /witness-parent.tcl \
    > prewitness/openroad.log 2>&1
test -s prewitness/witness_parent.odb
(cd prewitness; sha256sum witness_parent.odb) > prewitness/output.sha256

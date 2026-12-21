#!/bin/bash
# netdiff.sh A.odb B.odb "n1|n2" OUT.json
DA=$(dirname $1); DB=$(dirname $2)
docker run --rm --network none --memory 60g --user $(id -u):$(id -g) -v $DA:/a:ro -v $DB:/b:ro -v /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/rip_scripts:/w:ro -v $(dirname $4):/o -e A=/a/$(basename $1) -e B=/b/$(basename $2) -e "NETS=$3" -e OUT=/o/$(basename $4) openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /w/netdiff.py > $4.log 2>&1

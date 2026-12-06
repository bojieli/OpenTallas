#!/bin/bash
set -euo pipefail
cd /w
exec 8>fresh_readback.lock
flock -x 8
dbsum=$(sha256sum routed.odb | cut -d' ' -f1)
if [[ -s fresh_readback_odb.sha256 && -f fresh_readback.rpt && $(cat fresh_readback_odb.sha256) == "$dbsum" ]]; then
    exit 0
fi
/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /w/fresh_from_db.tcl > fresh_independent.log 2>&1
grep -Fxq V2_ACCESS_FRESH_READBACK_DONE fresh_independent.log
test -f fresh_readback.rpt
echo "$dbsum" > fresh_readback_odb.sha256

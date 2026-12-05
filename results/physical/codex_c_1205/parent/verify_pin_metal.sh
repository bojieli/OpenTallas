#!/bin/bash
set -eu
for m in kv3_head_eighth_e2 kv3_head_eighth_e1 kv3_head_eighth_e5; do
    if [ "$m" = kv3_head_eighth_e2 ]; then f=/out/e2_verify/reexport.gds; else f=/out/head_verify/$m.gds; fi
    docker run --rm --network none --user "$(id -u):$(id -g)" -e MASTER="$m" -e REEXPORT="$f" -v "$PWD:/out" -v /srv/opentallas-scratch2/claude/COREGDS-PACK:/pack:ro openroad/orfs:asap7lock klayout -b -r /out/validate_pin_metal.py
done

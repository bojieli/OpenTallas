#!/bin/bash
set -eu
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD:/out" opentallas/orfs:asap7lock-grtoff /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /out/reopened.py
sha256sum run/results/asap7/dp_kv3_hgi/base/5_1_grt.odb > rewritten.sha256

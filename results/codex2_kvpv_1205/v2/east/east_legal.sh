#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -I east_seats.py
exec docker run --rm --user 1000:1000 --cpus=8 -v "$PWD:/work" openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /work/east_legal.tcl

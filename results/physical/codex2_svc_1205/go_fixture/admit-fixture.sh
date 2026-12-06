#!/bin/bash
set -eu
test "$(id -u)" = 1000
test -n "$OT_HEAVY_UNIT"
test "$(command -v docker)" = /usr/local/lib/ot-heavy/bin/docker
echo "$OT_HEAVY_UNIT" >> units
exec docker run --rm --user 1000:1000 -v "$PWD:/work" -v "$(readlink -f tree):/tree:ro" -v "$(readlink -f bind):/bind:ro" -v /usr/bin/iverilog:/diag/iverilog:ro -v /usr/bin/vvp:/diag/vvp:ro -v /usr/lib/x86_64-linux-gnu/ivl:/diag/ivl:ro python:3.14-slim bash /work/fixture.sh

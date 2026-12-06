#!/bin/bash
set -euo pipefail
part=$1
K=$(realpath "$2")
O=$(realpath -m "$3")
C=$(pwd)
B=$(printf '%s\n' "$K"/run/results/asap7/*/base)
test -s "$B/6_final.odb"
mkdir -p "$O"
cp dump_clock_pins.py "$O/"
docker run --rm --network none --user "$(id -u):$(id -g)"   -v "$B/6_final.odb:/input.odb:ro" -v "$O:/out" openroad/orfs:asap7lock bash -c   'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /out/dump_clock_pins.py'   > "$O/pins.log" 2>&1
python3 -I -B bind_extracted.py "$part" "$C/out" "$O/physical_pins.json" "$B/6_final.odb" "$K" "$O/bind"
mkdir -p "$O/kit"
cp -al "$K/." "$O/kit/"
mv "$O/kit/constraint.sdc" "$O/original_constraint.sdc"
mv "$O/kit/core_taps_ff.sdc" "$O/original_core_taps_ff.sdc"
ln "$O/bind/constraint.sdc" "$O/kit/constraint.sdc"
ln "$O/bind/core_taps_ff.sdc" "$O/kit/core_taps_ff.sdc"
exec python3 -I -B "$O/kit/signoff.py" run --run-dir "$O/kit/run" --kit "$O/kit"   --corners TT,FF --out "$O/signoff" --docker "$C/docker_user.sh"

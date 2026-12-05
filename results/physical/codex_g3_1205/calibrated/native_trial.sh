set -eu
d=/dev/shm/CODEX-G3
cd "$d"
stage=$1
mkdir -p "$stage/native"
ln "$stage/legal.odb" "$stage/native/3_place.odb"
ln kit/3_place.sdc "$stage/native/3_place.sdc"
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e OT_TT_SETUP_MEASURE=1 -e OT_POSTPLACE_WORST=1 -e ODB=/out/3_place.odb -v "$d/$stage/native:/out" -v "$d/race_route:/work:ro" openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -threads 8 -exit /work/tt_setup_repair.tcl' > "$stage/native/check.log" 2>&1
grep -E '^OT_TT_SETUP_REPAIR|^OT_POSTPLACE_WORST' "$stage/native/check.log" |tail -5

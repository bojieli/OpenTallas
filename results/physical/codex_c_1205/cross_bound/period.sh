#!/bin/bash
set -eu
kit=$(cd "${1:?kit}" && pwd)
out=$(cd "${2:?out}" && pwd)
src=$(cd "$(dirname "$0")" && pwd)
cp "$src/constraint.sdc" "$out/833.sdc"
sed 's/-period 833/-period 1666/g;s/-max 166.6/-max 333.2/g;s/416.5/833.0/g' "$src/constraint.sdc" > "$out/1666.sdc"
if [ "${3:-legacy}" = nominal ]; then
    for ps in 833 1666; do sed -i 's/-setup 60 /-setup 0 /g;s/-setup 30/-setup 0/g' "$out/$ps.sdc"; done
fi
for ps in 833 1666; do
  docker run --rm --network none -v "$kit:/work:ro" -v "$out:/out:ro" -v "$src:/tools:ro" \
    --user "$(id -u):$(id -g)" -e PERIOD="$ps" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad \
    -no_init -threads 2 -exit /tools/period.tcl > "$out/$ps.log"
  grep -E "Startpoint:|Endpoint:|slack \(" "$out/$ps.log"
done

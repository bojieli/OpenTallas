#!/usr/bin/env bash
# Finish a routed ECO under the invoking UID and bind timing and geometry to its final database.
set -euo pipefail
seed=$(realpath -e "${1:?seed kit}")
out=$(realpath -m "${2:?output directory}")
arm=$(realpath -e "${3:?routed ECO directory}")
seed_signoff=$(realpath -e "${4:?seed sign-off directory}")
tools=$(dirname "$(realpath "$0")")
kit=$out/kit
source_base=("$seed"/run/results/asap7/*/base)
[[ ${#source_base[@]} == 1 && -d ${source_base[0]} ]]
source_base=${source_base[0]}
design=$(basename "$(dirname "$source_base")")
base=$kit/run/results/asap7/$design/base
logs=$kit/run/logs/asap7/$design/base
image=openroad/orfs:asap7lock
[[ -s $arm/5_2_route.odb && -s $arm/5_2_route.json && -f $arm/unrouted.txt && ! -s $arm/unrouted.txt && ! -e $kit ]]
reports=$kit/run/reports/asap7/$design/base
mkdir -p "$base" "$logs" "$reports" "$kit/seed_signoff"
rsync -a --exclude /run --exclude /signoff/ --exclude /*.odb --exclude /merged_gds_drc/ "$seed/" "$kit/"
cp "$seed_signoff/tt/libraries.json" "$kit/seed_signoff/"
cp "$source_base/6_final.sdc" "$base/"
for f in 1_synth.v ot_clock_taps.json; do
    if [[ -f $source_base/$f ]]; then ln "$source_base/$f" "$base/$f"; fi
done
ln "$arm/5_2_route.odb" "$base/5_2_route.odb"
cp "$arm/5_2_route.json" "$logs/"
if [[ -f $arm/5_route_drc.rpt ]]; then cp "$arm/5_route_drc.rpt" "$reports/"; fi
cp "$arm/../route.log" "$logs/5_2_route.log"
cp "$seed/run/logs/asap7/$design/base/5_3_fillcell.log" "$logs/"
python3 -I "$tools/extract.py" "$kit" "$base" > "$out/extract.log" 2>&1
docker_cmd=("$tools/docker_user" run --rm --network none -v "$kit:/work" "$image")
"${docker_cmd[@]}" bash -ec 'source /OpenROAD-flow-scripts/env.sh >/dev/null; cd /OpenROAD-flow-scripts/flow; make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run NUM_CORES=8 do-generate_abstract "CORNERS=tc bc"' > "$out/abstract.log" 2>&1
OT_AUTO_EXPORT=0 SIGNOFF_DOCKER="$tools/docker_user" python3 -I "$kit/signoff.py" run --run-dir "$kit/run" --kit "$kit" --out "$kit/signoff" --image "$image" --corners tt,ff --flow-tag "$(cat "$kit/flow_tag")" > "$out/signoff.log" 2>&1

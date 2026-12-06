set -eu
r=$(dirname "$PWD")
img=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e ODB=/out/input.odb -e OT_TT_SETUP_MEASURE=1 -v "$r/kit:/work:ro" -v "$PWD:/out" "$img" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -threads 8 -no_init -exit /out/polish.tcl' > polish.log 2>&1

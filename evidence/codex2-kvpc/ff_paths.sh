set -eu
r=$(dirname "$PWD")
img=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -e OT_CORNER=FF -e ODB=/work/input.odb -v "$r/kit:/source:ro" -v "$PWD:/work" "$img" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -no_init -threads 8 -exit /work/ff_paths.tcl' >ff.log 2>&1
grep '^FF ' ff.log

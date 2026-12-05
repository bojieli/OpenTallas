set -eu
docker run --rm --user "$(id -u):$(id -g)" -e DB="$1" --cpus=4 --memory=20g -v "$PWD":/work -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -threads 4 -exit /work/hydrate.tcl >/work/$DB-hydrate.log'

set -eu
docker run --rm --cpus=4 --memory=16g --user "$(id -u):$(id -g)" -e DB="$1" -v "$PWD":/work -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -python -exit /work/path_repair.py > /work/$DB-path.log'

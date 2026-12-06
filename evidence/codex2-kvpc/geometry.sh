set -eu
img=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
docker run --rm -u "$(id -u):$(id -g)" -v "$PWD/../seed:/seed:ro" -v "$PWD/../wt/evidence/codex2-kvpc:/scripts:ro" -v "$PWD:/out" "$img" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -exit /scripts/geometry.tcl >geometry.log 2>&1

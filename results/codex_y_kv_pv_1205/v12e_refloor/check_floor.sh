set -eu
cd /dev/shm/CODEX-Y/refloor12
exec docker run --rm --user "$(id -u):$(id -g)" --cpus=2 --memory=9g --memory-swap=9g -v "$PWD:/work" openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -exit -python /work/check_floor.py

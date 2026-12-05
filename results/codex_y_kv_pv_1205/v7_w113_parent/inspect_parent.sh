set -eu
cd /dev/shm/CODEX-Y/ring-parent
cp parent_odb.py physical/parent_odb.py
exec docker run --rm --cpus=3 --memory=10g -v "$PWD/physical:/work" -e HOME=/tmp openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 3 -python /work/parent_odb.py

set -eu
cd /dev/shm/CODEX-Y/refloor12-clock
export PATH="/dev/shm/CODEX-Y/image-runtime/bin:$PATH"
c=/dev/shm/CODEX-Y/coreviews
exec docker run --rm --memory=24g --cpus=3 --user "$(id -u):$(id -g)" -v "$PWD:/w" -v "$PWD/strict2:/out:ro" -v "$PWD/netlist:/pdef:ro" -v "$PWD/strict2/lefs:/lefs:ro" -v "$c:/cores:ro" -v "$c/inner-lefs:/inners:ro" -v "$c/src/kv3_pv_pair:/src:ro" openroad/orfs:asap7lock-ot6 klayout -b -r /w/closeup_clip.py

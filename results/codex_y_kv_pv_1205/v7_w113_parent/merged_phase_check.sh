set -eu
cd /dev/shm/CODEX-Y/ring-child-hub
m=kv_cland_w113_ns_541f9_f17280
k=$PWD/explicit-$1-boundary
test -s "$k/routed.def"
mkdir -p "$k/netlist"
if ! test -s "$k/netlist/routed.def"; then ln "$k/routed.def" "$k/netlist/routed.def" || cp "$k/routed.def" "$k/netlist/routed.def"; fi
gds=$(ls "$PWD"/explicit/run/results/asap7/*/base/6_final.gds)
exec python3 -I explicit/merged_gds_drc.py run --parent-def "$k/netlist/routed.def" --design vp --lef "$PWD/explicit-view/$m/$m.lef" --core "$m=$gds" --allow-empty '^ot_rom_' --image openroad/orfs:asap7lock-ot6 --mem-gb 24 --out "$k/merged-complete"

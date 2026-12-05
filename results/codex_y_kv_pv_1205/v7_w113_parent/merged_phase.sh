set -eu
cd /dev/shm/CODEX-Y/ring-child-hub
m=kv_cland_w113_ns_541f9_f17280
k=$PWD/explicit-$1-boundary
case $1 in shifted) x=371.532; y=1477.452;; grid) x=371.520; y=1477.440;; *) exit 3;; esac
lef=$PWD/explicit-view/$m/$m.lef
gds=$(ls "$PWD"/explicit/run/results/asap7/*/base/6_final.gds)
python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/die_plan/view_probe.py "$lef" "$k" "$x" "$y" MX
cp -p ../v7/inc/make_tracks.tcl "$k/"
cat >>"$k/run.tcl" <<'TCL'
if {![design_is_routed]} {error "unrouted fixture"}
write_def /w/routed.def
write_db /w/routed.odb
TCL
docker run --rm --memory=20g --memory-swap=20g --cpus=6 -v "$k:/w" openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit -threads 6 /w/run.tcl >"$k/route.log" 2>&1
grep -q -E '\+ ROUTED ' "$k/routed.def"
exec python3 -I explicit/merged_gds_drc.py run --parent-def "$k/routed.def" --design vp --lef "$lef" --core "$m=$gds" --allow-empty '^ot_rom_' --image openroad/orfs:asap7lock-ot6 --mem-gb 24 --out "$k/merged"

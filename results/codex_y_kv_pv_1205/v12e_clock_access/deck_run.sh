set -eu
cd /dev/shm/CODEX-Y/refloor12-clock
bash clip.sh
export PATH="/dev/shm/CODEX-Y/image-runtime/bin:$PATH"
docker run --rm --memory=24g --cpus=4 --user "$(id -u):$(id -g)" -v "$PWD:/w" openroad/orfs:asap7lock-ot6 bash -lc '
set -eu
cd /w/local-deck
awk -f /w/strict2/beol.awk /OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc > beol.lydrc
echo "d8b963c69872510159604162dd0c0585d97ea58e51940b2cabffed20fdd50ea9  beol.lydrc" | sha256sum -c -
for name in parent_only macros_only merged; do
  klayout -b -r beol.lydrc -rd in_gds="$name.gds" -rd report_file="$name.lyrdb" > "$name.log" 2>&1
done
klayout -b -r /w/merged_gds_drc_pya.py -rd mode=compare -rd merged=merged.lyrdb -rd parent_only=parent_only.lyrdb -rd macros_only=macros_only.lyrdb -rd cells_json=/w/strict2/parent_cells.json -rd out_file=compare.json
cat compare.json'

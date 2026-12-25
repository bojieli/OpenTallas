set -eu
cd /dev/shm/CODEX-Y/ring-child-hub
m=kv_cland_w113_ns_541f9_f17280
lef=$PWD/explicit-view/$m/$m.lef
db=$(ls "$PWD"/explicit/run/results/asap7/*/base/6_final.odb)
out=/dev/shm/CODEX-Y/ring-parent/coreviews
mkdir -p "$out"
key=$(sha256sum "$lef"|cut -c1-12)
g=$out/${m}__${key}.gds
python3 -I explicit/merged_gds_drc.py core-gds --db "$db" --master "$m" --out "$g" --view-lef "$lef" --image openroad/orfs:asap7lock-ot6 --mem-gb 20
python3 - "$db" "$g" "$lef" <<'PY'
from pathlib import Path
import hashlib,json,sys
db,g,lef=map(Path,sys.argv[1:]);m=json.loads(g.with_suffix('.gds.json').read_bytes())
assert m['db_sha256']==hashlib.sha256(db.read_bytes()).hexdigest()
assert m['view_lef_sha256']==hashlib.sha256(lef.read_bytes()).hexdigest()
assert not m['empty_cells'] and m['pin_shapes_to_drawing']>=243
print(m,flush=True)
PY
for arm in shifted grid; do
 k=$PWD/explicit-$arm-boundary
 while ! test -s "$k/netlist/routed.def"; do sleep 5; done
 python3 -I explicit/merged_gds_drc.py run --parent-def "$k/netlist/routed.def" --design vp --lef "$lef" --core "$m=$g" --allow-empty '^ot_rom_' --image openroad/orfs:asap7lock-ot6 --mem-gb 20 --out "$k/merged-production" || test -f "$k/merged-production/verdict.json"
done

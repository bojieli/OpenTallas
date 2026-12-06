set -eu
cd /dev/shm/CODEX-Y/ring-parent
K=$PWD/physical
PACK=$PWD/coreviews
mkdir -p "$PACK"
rsync -a --include='*.gds' --include='*.gds.json' --exclude='*' epyc7:/dev/shm/CODEX-Y/coreviews/ "$PACK/"
master=kv_cland_w113_ns_541f9_f17280
key=$(sha256sum "$K/macros/$master.lef"|cut -c1-12)
db=$(ls /dev/shm/CODEX-Y/ring-child-hub/explicit/run/results/*/*/base/6_final.odb)
g="$PACK/${master}__${key}.gds"
if ! test -s "$g.json"; then
 python3 -I "$K/merged_gds_drc.py" core-gds --db "$db" --master "$master" --out "$g" --view-lef "$K/macros/$master.lef" --image openroad/orfs:asap7lock-ot6 --mem-gb 20
fi
docker run --rm --memory=96g --memory-swap=96g --cpus=12 -v "$K:/work" -v "$PACK:/coreviews:ro" -e OT_CORE_GDS_PACK=/coreviews -e HOME=/tmp -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock-ot6 bash -lc 'set -e; source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; python3 -I /work/orfs_hold_mm.py /OpenROAD-flow-scripts/flow/scripts --metrics-only; python3 -I /work/partition_ir.py patch /OpenROAD-flow-scripts/flow/scripts; export OT_DEFER_PARTITION_IR=1; /work/stage_make.sh do-finish; /work/stage_make.sh do-generate_abstract "CORNERS=tc bc"'

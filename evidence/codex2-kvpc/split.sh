set -eu
r=$(dirname "$PWD")
img=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
seed="$r/seed"
port=0
if test -f seed/4_cts.odb; then seed="$PWD/seed"; port=1; fi
args=(docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e KVPC_PORT="$port" -v "$PWD:/out" -v "$seed:/seed:ro" -v "$r/kit:/work:ro" -v "$r/wt/evidence/codex2-kvpc:/scripts:ro")
if test -e legalize; then args+=(-e KVPC_RELEGALIZE=1); fi
"${args[@]}" "$img" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /scripts/split_gate.tcl >edit.log 2>&1
"${args[@]}" -e ODB=/out/split.odb -e OT_TT_SETUP_MEASURE=1 -e OT_TT_PATH_N=100 -e OT_TT_PATH_DUMP=/out/split.tsv "$img" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -no_init -threads 8 -exit /work/tt_setup_repair.tcl' >tt.log 2>&1
grep 'OT_TT_SETUP_REPAIR measure' tt.log

set -eu
db=${1:-base}
docker run --rm --user "$(id -u):$(id -g)" --cpus=4 --memory=20g -e DB="$db" -v "$PWD":/work -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c '
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
for corner in tt ff; do
 var=TC_LIB_FILES; [[ $corner = ff ]] && var=BC_LIB_FILES
 raw=$(make -s DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base print-$var | sed -n "s/^$var[:=] *//p")
 libs=""
 for lib in $raw; do
 case $lib in *.gz) out=/tmp/$(basename "$lib" .gz); gzip -dc "$lib" > "$out";; *) out=$lib;; esac
 libs="$libs $out"
 done
 C=$corner LIBS="$libs" openroad -threads 4 -exit /work/timing.tcl > /work/$DB-$corner.log
done'

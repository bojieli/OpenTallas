#!/bin/bash
# master_cuts.sh KIT HOST DB [check]   DB = 3_place | 4_cts | 5_1_grt: add the cut blockages of the proven core views to the masters in KIT's DB.odb
# (master_cuts.py prep must have run).  Keeps the old file as DB.odb.nocuts, keeps the file time, reads the new file back.  No job may use KIT.
set -u
K=$(readlink -f "$1"); H=$2; N=$3; M=${4:-apply}; F=$(dirname "$(readlink -f "$0")"); export PATH=$PATH:$HOME/.local/bin
[ -s "$K/core_master_cuts.txt" ] || { echo "MASTER_CUTS no $K/core_master_cuts.txt: run master_cuts.py prep first"; exit 2; }
B=$(ls -d "$K"/run/results/asap7/*/base 2>/dev/null); [ "$(echo "$B" | wc -l)" = 1 ] && [ -s "$B/$N.odb" ] || { echo "MASTER_CUTS no single $N.odb in $K"; exit 2; }
if [ "$M" = apply ]; then
  docker ps -q | xargs -r docker inspect -f '{{range .Mounts}}{{.Source}}{{"\n"}}{{end}}' | grep -qxF "$K" && { echo "MASTER_CUTS KIT IN USE: nothing changed"; exit 5; }
  [ -e "$B/$N.odb.nocuts" ] && { echo "MASTER_CUTS $N.odb.nocuts exists: the step ran before"; exit 4; }
fi
IMG=$(head -1 "$K/orfs_image" 2>/dev/null || head -1 "$K/../orfs_image"); O=$K/master_cuts_$N; mkdir -p "$O" && cp "$F/master_cuts.tcl" "$O/" || exit 2
G=$(( $(stat -c %s "$B/$N.odb") * 12 / 1000000000 + 6 ))
or(){ # LOG IN [OUT]
  ot-run --hosts "$H" --strict-host --dir "$O" --mem $G --threads 2 -- docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/tmp -e OT_MC_DATA=/k/core_master_cuts.txt \
    -e OT_MC_IN="$2" ${3:+-e OT_MC_OUT=$3} -v "$K:/k:ro" -v "$B:/b:ro" -v "$O:/o" "$IMG" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -exit /o/master_cuts.tcl > "$O/$1" 2>&1 < /dev/null
  local r=$?; grep '^OT_MASTER_CUTS\|rror' "$O/$1" | cut -c1-260; return $r; }
if [ "$M" = check ]; then or check.log "/b/$N.odb"; grep -q '^OT_MASTER_CUTS CHECK OK' "$O/check.log"; exit $?; fi
rm -f "$O/new.odb"; or apply.log "/b/$N.odb" /o/new.odb && grep -q '^OT_MASTER_CUTS DONE' "$O/apply.log" && [ -s "$O/new.odb" ] || { echo "MASTER_CUTS FAILED, $N.odb is unchanged"; exit 3; }
or readback.log /o/new.odb; grep -q '^OT_MASTER_CUTS CHECK OK' "$O/readback.log" || { echo "MASTER_CUTS READ-BACK FAILED, $N.odb is unchanged"; exit 3; }
[ "$(grep '^OT_MASTER_CUTS state' "$O/apply.log")" = "$(grep '^OT_MASTER_CUTS state' "$O/readback.log")" ] || { echo "MASTER_CUTS the read-back differs, $N.odb is unchanged"; exit 3; }
touch -r "$B/$N.odb" "$O/new.odb" && mv "$B/$N.odb" "$B/$N.odb.nocuts" && mv "$O/new.odb" "$B/$N.odb" || { echo "MASTER_CUTS could not exchange the files, look into $B"; exit 3; }
echo "MASTER_CUTS INSTALLED $B/$N.odb $(sha256sum < "$B/$N.odb" | cut -c1-12)"

#!/usr/bin/env bash
# Run under ot-run on the host holding the column kit. Arguments are
# the original kit directory, a fresh private output directory, TT/FF,
# and before-roles/advance-roles. Compare PAIR and VERIFY in stdout.
set -euo pipefail
kit=$(realpath "$1")
out=$(realpath -m "$2")
corner=${3,,}
arm=$4
case $corner in tt|ff) ;; *) exit 2 ;; esac
case $arm in before-roles|advance-roles) ;; *) exit 2 ;; esac
here=$(cd "$(dirname "$0")" && pwd)
tools=$(realpath "$here/../..")
mkdir "$out"
sed '/^read_db /,$d' "$kit/signoff/$corner/session.tcl" > "$out/test.tcl"
cat "$here/measure.tcl" >> "$out/test.tcl"
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -e OT_NOMCAP_DIR=/nomcap -e CORNER=${corner^^} -e ARM="$arm" \
  -v "$kit:/work:ro" -v "$kit/nomcap:/nomcap:ro" \
  -v "$kit/signoff/$corner/sdcdir:/sdc:ro" -v "$out:/out" -v "$tools:/tool:ro" \
  openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad \
  -threads 4 -no_init -exit /out/test.tcl

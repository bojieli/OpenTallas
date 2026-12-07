#!/bin/bash
set -euo pipefail
awk '$2 == "routed.odb" { print }' original.sha256 | sha256sum -c -
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$PWD:/out" openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 6 -exit /out/export.tcl' \
  >export.log 2>&1
test "$(tail -1 routed.def)" = 'END DESIGN'
sha256sum routed.odb routed.def >routed.sha256.pending
mv routed.sha256.pending routed.sha256
odb_sha=$(awk '$2 == "routed.odb" { print $1 }' routed.sha256)
def_sha=$(awk '$2 == "routed.def" { print $1 }' routed.sha256)
printf '%s\n' "East R Stage 1 native export re-materialized from identical routed ODB after original epyc13 copy was reclaimed. ODB SHA256 $odb_sha, DEF SHA256 $def_sha. | epyc8:$PWD/routed.sha256" |
  ssh -o ConnectTimeout=90 intel2 'cd ~/coord/lanes/posts && IFS= read -r row && printf "%s | CODEX3-HEADCLK | %s\n" "$(TZ=America/Los_Angeles date "+%F %R %Z")" "$row" >> MILESTONES.md'

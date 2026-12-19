#!/bin/bash
# usage: eco_run.sh <unitdir> <mem_gb> [minL] [maxL]   ; unitdir has 6_final.odb and nets.txt ; writes <unitdir>/eco_out/
u=$1; m=$2; B=/srv/opentallas-scratch2/claude/QC-DRC-REPAIR2/ref
mkdir -p $u/eco_in $u/eco_out; ln -f $u/6_final.odb $u/eco_in/in.odb 2>/dev/null || cp $u/6_final.odb $u/eco_in/in.odb
cp $u/nets.txt $u/eco_out/nets.txt; cp $B/eco_reroute_blk.tcl $u/eco_out/
exec docker run --rm --network none --memory ${m}g --user $(id -u):$(id -g) -v $u/eco_in:/d:ro -v $u/eco_out:/out -v /srv/opentallas-scratch2/claude/QC-DRC-REPAIR2/tools:/tools:ro \
  -e ECO_MINL=${3:-M2} -e ECO_MAXL=${4:-M7} -e ECO_BLOCK="$ECO_BLOCK" -e ECO_THREADS=8 -e ECO_ALLOW_CLOCK=${ECO_ALLOW_CLOCK:-0} -e ECO_DRT_ARGS="${ECO_DRT_ARGS:-}" -e ECO_CLEAR_KEPT_GUIDES=${ECO_CLEAR_KEPT_GUIDES:-0} openroad/orfs:asap7lock-ot6 \
  /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 8 -no_init -exit /out/eco_reroute_blk.tcl

#!/bin/bash
W=/srv/opentallas-scratch2/claude/QC-NLCORE; mkdir -p $W/eco2
B=$W/orig/codex-qc-ecow3-1107/out_once/i1/run/results/asap7/kq_qfd_tile_nl_a0c_vB2/base
docker run --rm --name qcnl-edit-$$ --cpus=8 --memory=60g --memory-swap=60g -u $(id -u):$(id -g) -v $B:/db:ro -v $W/eco2:/out -v $W/scripts:/scr:ro openroad/orfs:asap7lock bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -threads 8 -exit /scr/edit.tcl > /out/edit.log 2>&1; echo RC $?'
grep QCNL $W/eco2/edit.log

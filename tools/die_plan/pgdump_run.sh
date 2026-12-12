#!/bin/bash
# usage: pgdump_run.sh <odb-in-W> <out.tsv-in-W> [bays-file-in-W]   (W = this dir; HALO=<um> env, default 4.0)
# runs pg_blk_io_dump.tcl read-only on a COPY of an odb inside the orfs image
W=${PGDUMP_DIR:-$PWD}   # dir holding the odb copy, the outputs and pg_blk_io_dump.tcl
docker run --rm --network none --user $(id -u):$(id -g) --memory=24g --memory-swap=24g --cpus=2 -v $W:/w -e ODB=/w/${1:-kv3_pv_3_place.odb} -e OUT=/w/${2:-kv3_pv.pgdump.tsv} -e BAYS=${3:+/w/$3} -e HALO=${HALO:-4.0} openroad/orfs:asap7lock-ot6 bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -exit /w/pg_blk_io_dump.tcl' > $W/${2:-kv3_pv.pgdump.tsv}.log 2>&1
echo rc=$?

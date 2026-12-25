#!/bin/bash
# runone.sh ODB OUTJSON  (on build host; inside container, read-only mount)
ODB=$1; OUT=$2; D=$(dirname $ODB); B=$(basename $ODB); C=/srv/opentallas-scratch2/claude/CHANNEL-AUDIT
docker run --rm --cpus=1 --memory=${MEMG:-12}g --memory-swap=${MEMG:-12}g -v $D:/k:ro -v $C:/c -e OT_ODB=/k/$B -e OT_OUT=/c/out/$OUT openroad/orfs:asap7lock bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -python -exit /c/dump_macros_rows.py; rc=$?; chown $(stat -c %u:%g /c) /c/out/'$OUT' 2>/dev/null; exit $rc'

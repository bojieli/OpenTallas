#!/bin/bash
# usage: run.sh TAG +args...   (binary from build.sh)
W=/srv/opentallas-scratch2/claude/KV-R5F-BENCH; tag=$1; shift
mkdir -p $W/res; cd $W
timeout 3000 $W/build/obj/Vtb "$@" > $W/res/$tag.log 2>&1
grep -E "^(STATS|PASS|FAIL)" $W/res/$tag.log | sed "s/^/$tag: /"

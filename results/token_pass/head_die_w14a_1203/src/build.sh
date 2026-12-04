#!/bin/bash
# build.sh TOP FFILE OBJ  (inside ot-run)
set -u
O=/srv/opentallas-scratch2/claude/HEAD-FULL-DIE/FUNC
rm -rf $O/die/$3
$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator --binary --timing -j 16 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-TIMESCALEMOD -Wno-PINMISSING \
 --x-assign 0 --x-initial 0 --top-module $1 -Mdir $O/die/$3 -o sim --output-split 5000 --output-split-cfuncs 2000 -MAKEFLAGS "OPT_FAST=-O1 OPT_SLOW=-O0 OPT_GLOBAL=-O0" -f $O/die/$2 > $O/die/build_$3.log 2>&1
rc=$?; if [ $rc -ne 0 ]; then grep -m30 "%Error" -A3 $O/die/build_$3.log; tail -5 $O/die/build_$3.log; fi; echo BUILD_$3 rc=$rc; exit $rc

#!/bin/bash
# usage: build.sh NAME [extra verilator flags]  (run in PV-ELASTIC/wt)
N=$1; shift
VL=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
$VL --binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -Wno-WIDTH --build-jobs 16 \
  --hierarchical --top-module tb -CFLAGS -O1 +define+OT_KV_PV_ELASTIC "$@" --Mdir ../out/w_$N rtl/test/kv_pv_elastic_1206/kvpe_bench.vlt -f rtl/test/kv_pv_elastic_1206/files.f > ../out/build_$N.log 2>&1
echo "build $N rc=$?"

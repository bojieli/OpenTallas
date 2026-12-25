#!/bin/bash
# usage: build.sh NAME [extra verilator flags]   (run in the repo root; binary ../out/r_NAME/Vtb)
# KVPE_LC= builds the plain bank tiles (default: the LC bank tiles of the die); KVPE_COPT = C++ optimisation (default -O1).
N=$1; shift
VL=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
D=rtl/test/kv_pv_elastic_1206; VLT=$D/kvpe_bench.vlt; [ -z "${KVPE_LC-x}" ] && VLT=$D/kvpe_bench_plain.vlt
$VL --binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -Wno-WIDTH --build-jobs 16 \
  --hierarchical ${KVPE_VOPT:-} --top-module tb -CFLAGS ${KVPE_COPT:--O1} +define+OT_KV_PV_ELASTIC ${KVPE_LC-+define+LC} "$@" --Mdir ../out/r_$N $VLT -f $D/files.f > ../out/build_$N.log 2>&1
echo "build $N rc=$?"

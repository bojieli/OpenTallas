#!/bin/bash
# KV-CAL2-H: golden RTL playback of the F=5 compute calendar (qfd_tt_ctlm_dv NU 4 OPSEG 1) + ROM / leaf mutants
D=/srv/opentallas-scratch2/claude/KV-CAL2/H; cd $D/wt || exit 9
export PYTHONDONTWRITEBYTECODE=1 VERILATOR=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
export PATH=$(dirname $VERILATOR):$PATH
W=$D/bench; mkdir -p $W/common
git rev-parse HEAD > $W/source_sha.txt; git status --short >> $W/source_sha.txt
# the three binaries once (NU 1 reference, NU 4 OPSEG mut 0 / mut 24); every case then runs in its own work dir
python3 -c "
import sys; sys.path.insert(0,'rtl/test/mu_qwen_seq')
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor as P
import mu_opseg_bench as B
a=[(1,0,0),(4,1,0),(4,1,24)]
list(P(3).map(lambda x: B.build(Path('$W/common'),'$VERILATOR',*x,3), a))
" > $W/build.out 2>&1 || { echo BUILD-FAILED; tail -20 $W/build.out; exit 2; }
run() { out=$1; tag=$2; shift 2; mkdir -p $W/$out
  for b in $W/common/b_*; do ln -sfn $b $W/$out/$(basename $b); done
  python3 -I rtl/test/mu_qwen_seq/mu_opseg_bench.py --work $W/$out --verilator $VERILATOR --jobs 8 --tag $tag "$@" > $W/$out.out 2>&1
  echo "$out rc=$?"; }
run mut_rom_collide _collide --mut 0 --cases kvf5_cand --rom-mut collide &
run mut_rom_late    _late    --mut 0 --cases kvf5 --rom-mut late &
run mut_rom_anchor  _anchor  --mut 0 --cases kvf5 --rom-mut anchor &
run mut_leaf24      _m24     --mut 24 --cases kvf5 &
run pass_record     _rec     --mut 0 --cases kvf5      --full-frames 2 &
run pass_candidate  _cand    --mut 0 --cases kvf5_cand --full-frames 2 &
wait
for f in $W/pass_*.out $W/mut_*.out; do echo "== $f"; grep -m1 '^MU_OPSEG_' $f | cut -c1-900; done
echo RUN-DONE; exit 0

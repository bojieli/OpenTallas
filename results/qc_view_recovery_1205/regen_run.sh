#!/bin/bash
# QC-PUB 12-05: FF/TT ETM regen (FF-LIB-REGEN regen.tcl, unchanged) and detailed abstracts (abstract_detail.py, wave form) from signed DBs
set -uo pipefail
cd "$(dirname "$(readlink -f "$0")")"; W=$PWD
IMG=openroad/orfs:asap7lock; OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
U="--user $(id -u):$(id -g)"
for d in regen/*/; do d=${d%/}; m=$(basename $d)
  [ -f $d/base/6_final.spef ] || zstd -q -d $d/base/6_final.spef.zst -o $d/base/6_final.spef
  for c in TT FF; do docker run --rm --network none $U --name qcpub_rg_${m}_${c} -e OT_C=$c -e OT_MOD=$m -v $W/$d:/r -v $W/regen.tcl:/regen.tcl:ro $IMG $OR -no_init -exit /regen.tcl > $d/regen_$c.log 2>&1
    echo "$m $c rc $? $(grep -c 'OT_REGEN WROTE' $d/regen_$c.log)"; done
done
A=$W/abstract_detail.py
for d in detail/*/; do d=${d%/}; m=$(basename $d); bf=$(cat $d/bf); mkdir -p $d/t $d/out
  python3 -I $A plan --base $W/$d/base.lef > $d/plan.json 2>$d/plan.err
  read layers win top <<<"$(python3 -I -c 'import json,sys;p=json.load(open(sys.argv[1]));w=p.get("pin_window") or {};print(",".join(p.get("layers") or ["M6","M7"]), w.get("margin_um") if w.get("margin_um") is not None else "-", w.get("top_layer") or "-")' $d/plan.json)"
  python3 -I $A tcl --odb /b/6_final.odb --out /o/detail.lef --bloat-factor $bf > $d/t/d.tcl
  W2=""; if [ "$win" != - ] && [ "$top" != - ]; then ex=detail.lef; if [ $bf != 0 ]; then printf 'write_abstract_lef -bloat_factor 0 /o/detail0.lef\n' >> $d/t/d.tcl; ex=detail0.lef; fi; W2="--pin-window-um $win --top-layer $top --window-detail $W/$d/t/$ex"; fi
  printf 'puts OT_DETAIL_DONE\n' >> $d/t/d.tcl
  docker run --rm --network none --memory 16g $U --name qcpub_dt_$m -v $W/$d/b:/b:ro -v $W/$d/t:/o $IMG $OR -no_init -exit /o/d.tcl > $d/t/d.log 2>&1
  grep -q OT_DETAIL_DONE $d/t/d.log || { echo "$m DETAIL odb export FAIL"; continue; }
  python3 -I $A splice --base $W/$d/base.lef --detail $W/$d/t/detail.lef --out $W/$d/out/detail_view.lef --layers $layers --bloat-factor $bf $W2 > $d/out/detail_receipt.json 2>$d/out/splice.err; rc=$?
  echo "$m DETAIL bf $bf layers $layers window $win rc $rc $(sha256sum $d/out/detail_view.lef 2>/dev/null | cut -c1-12)"
done
echo QCPUB_REGEN_DONE

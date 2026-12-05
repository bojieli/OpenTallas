set -eu
root=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/gen/sle_st_a_v2__pv4242de79
k=$root/eco2_20261205_064741_2212769/x1
if [ "$1" = drc ]; then
 b=$(ls -d "$k"/run/results/asap7/*/base)
 mkdir -p drc
 cp check_drc.tcl drc/drc.tcl
 docker run --rm --cpus 10 --user "$(id -u):$(id -g)" -v "$b:/base:ro" -v "$PWD/drc:/out" -w /out openroad/orfs:asap7lock bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 10 -exit /out/drc.tcl' > drc/drc.log 2>&1
 grep CHECK_COMPLETE drc/drc.log
else
 mkdir -p "$1"
 python3 -I measure.py "$k" "$1"
fi

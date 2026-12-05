set -eu
k=/srv/opentallas-scratch2/claude/FLEET-OPS-R5/qcprobe/slw_su_c__cl92142dac/kit
ff=$(awk '$1=="export" && $2=="OT_VCLK_FF"{print $4}' "$k/config.mk" | head -1)
test -n "$ff"
docker run --rm --cpus 12 --user "$(id -u):$(id -g)" -e OT_VCLK_FF="$ff" -e OT_GRT_TRANSITION_MODE=edge_outline -v "$PWD:/out" -v "$k:/kit:ro" -w /out opentallas/orfs:asap7lock-grtoff bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 12 -no_init -exit /out/repair.tcl' > repair.log 2>&1

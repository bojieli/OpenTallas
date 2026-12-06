#!/bin/bash
set -euo pipefail
here=$(dirname "$(readlink -f "$0")")
lane=$(dirname "$here")
tree=${1:-$lane/replay/inherited/clock/fullrefine}
out=${2:-$here/measure}
source="$(dirname "$lane")/CODEX2-QCSEAM/integrate/refined/parts"
pin() {
    local src dest
    src=$(readlink -e "$1")
    dest=$2
    if [[ -e $dest ]]; then
        test "$src" -ef "$dest"
    else
        ln "$src" "$dest"
    fi
}
for part in "$source"/*/; do
    master=$(basename "$part")
    dst="$here/parts/$master"
    mkdir -p "$dst"
    case "$master" in
        sle_fw_v1__clf58b4dfb|tt_ctlm)
            alias_input=( "$lane"/clock_alias/"$master"__ax_* )
            test -s "${alias_input[0]}/restored.json"
            for f in 6_final.v 6_final.spef; do
                pin "${alias_input[0]}/ilm2/$f" "$dst/$f"
            done
            pin "${alias_input[0]}/ilm2/ilm.json" "$dst/source_ilm.json"
            ;;
        *)
            for f in 6_final.v 6_final.spef source_ilm.json; do
                pin "$part/$f" "$dst/$f"
            done
            ;;
    esac
    pin "$part/6_final.sdc" "$dst/6_final.sdc"
done
export PYTHONDONTWRITEBYTECODE=1 QCSEAM_FAST_READOUT=1
export QCSEAM_INPUTS="$(dirname "$lane")/PARENT-HOLD/qc"
export TARGETS="$lane/replay/inherited/integrate/reset125/targets.json"
export ECO_SPEC="$lane/replay/inherited/integrate/reset125/spec.json"
python3 "$here/fast/dual_sta.py" --top "$here/top.v" --tree "$tree" --parts "$here/parts" --out "$out" --setup-uncertainty 0 --threads 4

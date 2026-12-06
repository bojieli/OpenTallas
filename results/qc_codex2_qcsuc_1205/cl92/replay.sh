#!/bin/bash
set -euo pipefail
if [[ $# != 5 ]]; then
    echo "usage: bash replay.sh setup-first|hold-first HOST ORIGINAL_KIT BASE_ODB NEW_DIR" >&2
    exit 2
fi
arm=$1
host=$2
source_kit=$(realpath "$3")
base=$(realpath "$4")
out=$(realpath -m "$5")
src=$(cd -- "$(dirname -- "$0")" && pwd)
case $host in epyc7|epyc8|epyc9|epyc10|epyc13) ;; *) exit 2;; esac
case $out in /srv/opentallas-scratch2/claude/CODEX2-QCSUC/*) ;; *) exit 2;; esac
case $arm in
    setup-first) expected=7555074176050f024f699d05ced85314174ec7abcf53e8c78b12e2dd672882aa ;;
    hold-first) expected=b16279888814e336f4397c3218587e1c536fd6ae8fb3a9c7ad75fdad5d072c4f ;;
    *) exit 2 ;;
esac
test "$(id -u)" -ne 0
test "$(stat -c %d /srv/opentallas-scratch2)" != "$(stat -c %d /)"
test ! -e "$out"
image_id=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["image_id"])' "$src/evidence/source_pins.json")
test "$(docker image inspect opentallas/orfs:asap7lock-grtoff --format '{{.Id}}')" = "$image_id"
printf '%s  %s\n' "$expected" "$base" | sha256sum -c -
(cd "$source_kit" && sha256sum -c "$src/input_files.sha256" >/dev/null)
mkdir -- "$out"
kit() {
    work=$1
    mkdir -- "$work"
    while read -r hash f; do
        mkdir -p "$work/$(dirname "$f")"
        ln "$source_kit/$f" "$work/$f" 2>/dev/null || cp --reflink=auto "$source_kit/$f" "$work/$f"
    done < "$src/input_files.sha256"
    cp "$src"/common/{run_sta.sh,run_ff.sh,ff_eval.tcl,allpins.tcl,branches.py} "$work/"
    for stage in cl92_paths spread logic branches; do
        cat "$src/common/tt_prelude.tcl" "$src/common/$stage.tail.tcl" > "$work/$stage.tcl"
    done
}
run_stage() {
    local label=$1
    shift
    ot-run --hosts "$host" --no-spill --mem 48 --threads 8 --dir "$work" -- bash "$@" > "$work/$label.log" 2>&1
}
kit "$out/first"
cd "$work"
ln "$base" cts_input.odb 2>/dev/null || cp --reflink=auto "$base" cts_input.odb
run_stage probe run_sta.sh cts_input.odb cl92_paths.tcl
if [[ "$arm" == setup-first ]]; then
    cp "$src"/setup_first/{plan.py,plan_logic.py} .
    python3 plan.py pins
    run_stage spread run_sta.sh cts_input.odb spread.tcl
    python3 plan_logic.py pins
    run_stage logic run_sta.sh spread.odb logic.tcl
    run_stage branches run_sta.sh logic.odb branches.tcl
else
    cp "$src/hold_first/select_paths.py" .
    cp "$src/hold_first/macro_boxes.tsv" logic_points.tsv
    python3 select_paths.py
    run_stage branches run_sta.sh cts_input.odb branches.tcl
    kit "$out/joint"
    cd "$work"
    ln "$out/first/branch.odb" input.odb
    cp "$out/first/branch_paths.txt" .
    cp "$src"/hold_joint/{plan_logic.py,joint.tcl,allpins.tcl} .
    cat "$src/common/tt_prelude.tcl" "$src/hold_joint/branches.tail.tcl" > branches.tcl
    : > moves.tcl
    python3 plan_logic.py pins
    run_stage joint run_sta.sh input.odb branches.tcl
    run_stage ff run_ff.sh branch
    run_stage ff_sized run_ff.sh sized
fi

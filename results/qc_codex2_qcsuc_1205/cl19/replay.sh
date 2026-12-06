#!/bin/bash
# Run on an allowed live host, using the generated cl19 kit as immutable input.
set -euo pipefail
if (( $# != 3 )); then
    echo "usage: replay.sh <host> <source-generated-cl19-kit> <new-scratch2-directory>" >&2
    exit 2
fi
lane_host=$1
source_kit=$(realpath "$2")
new_kit=$(realpath -m "$3")
package=$(cd "$(dirname "$0")" && pwd)
case "$lane_host" in epyc7|epyc8|epyc9|epyc10|epyc13) ;; *) exit 2;; esac
case "$new_kit" in /srv/opentallas-scratch2/claude/CODEX2-QCSUC/*) ;; *) exit 2;; esac
if [[ -e "$new_kit" ]]; then echo "Replay requires a new directory: $new_kit" >&2; exit 2; fi
mkdir -p "$new_kit"
while read -r expected rel; do
    [[ "$rel" = base.odb ]] && input=4_cts_pre_tt.odb || input=$rel
    mkdir -p "$new_kit/$(dirname "$rel")"
    ln "$source_kit/$input" "$new_kit/$rel" 2>/dev/null ||
        cp --reflink=auto "$source_kit/$input" "$new_kit/$rel"
done < "$package/inputs.sha256"
cp "$package/"{drive.tcl,line_drive.tcl,lineplan.py,or3.tcl,rd_branch.tcl,core_busy.tcl,core_busy_seats.tsv,verify_or3.py,run_drive.sh,run_line_drive.sh,run_or3.sh,inputs.sha256} "$new_kit/"
cd "$new_kit"
image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock-ot6)
expected_image=$(cat "$package/image.sha256")
if [[ "$image" != "$expected_image" ]]; then echo "Unexpected OpenROAD image $image" >&2; exit 2; fi
ot-run --hosts "$lane_host" --no-spill --dir "$new_kit" --mem 4 --threads 1 -- docker run --rm --user "$(id -u):$(id -g)" -v "$new_kit:/work:ro" -w /work openroad/orfs:asap7lock-ot6 sha256sum -c inputs.sha256 > input-check.log 2>&1
python3 verify_or3.py
for stage in drive line_drive or3; do
    ot-run --hosts "$lane_host" --no-spill --dir "$new_kit" --mem 24 --threads 8 -- bash "run_$stage.sh" > "$stage.log" 2>&1
done
grep -F "OT_TT_SETUP_REPAIR or3" or3.log

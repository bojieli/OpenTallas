#!/bin/bash
set -euo pipefail
if [[ $# != 3 ]]; then echo "usage: replay.sh HOST HISTORIC_GENERATED_KIT NEW_SCRATCH2_KIT" >&2; exit 2; fi
lane_host=$1; src=$(realpath "$2"); dest=$(realpath -m "$3")
pkg=$(cd "$(dirname "$0")" && pwd)
case "$lane_host" in epyc7|epyc8|epyc9|epyc10|epyc13) ;; *) exit 2;; esac
case "$dest" in /srv/opentallas-scratch2/claude/CODEX2-QCSUC/*) ;; *) exit 2;; esac
[[ ! -e "$dest" ]] || { echo "Please specify a fresh scratch2 kit" >&2; exit 2; }
mkdir -p "$dest"
r=run/results/asap7/dp_slw_su_c__cl19bb38ef/base
mkdir -p "$dest/$r"
stage() {
    local from=$1 to=$2
    mkdir -p "$(dirname "$to")"
    ln "$from" "$to" 2>/dev/null || cp --reflink=auto "$from" "$to"
}
# Only named immutable generated inputs are linked; new evidence has separate paths.
while read -r expected rel; do
    case "$rel" in
        "$r/5_1_grt.sdc") from="$src/hat_snap/5_1_grt.sdc";;
        *) from="$src/$rel";;
    esac
    stage "$from" "$dest/$rel"
done <"$pkg/kit-inputs.sha256"
# The generated band-policy helper may load stock Python dependencies.
for f in "$src"/*.py; do
    [[ -e "$dest/$(basename "$f")" ]] || stage "$f" "$dest/$(basename "$f")"
done
for opt in master_slice.json core_clock_comp.json core_latency.json kit_topology.json; do
    [[ ! -f "$src/$opt" || -e "$dest/$opt" ]] || stage "$src/$opt" "$dest/$opt"
done
stage "$src/5_1_grt_pre_hat.odb" "$dest/input.odb"
for f in "$pkg"/*.tcl "$pkg"/*.py "$pkg"/run_*.sh; do cp "$f" "$dest/"; done
# These files are echoed by the runners and regenerated from the initial design.
cp "$pkg/kit-inputs.sha256" "$dest/expected-inputs.sha256"
awk '$2=="historic/input.odb"{print $1," input.odb"}' "$pkg/checkpoints.sha256" >>"$dest/expected-inputs.sha256"
cd "$dest"
image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock-ot6)
[[ "$image" == "$(cat "$pkg/image.sha256")" ]] || { echo "Image digest mismatch" >&2; exit 2; }
ot-run --hosts "$lane_host" --no-spill --dir "$dest" --mem 5 --threads 1 -- docker run --rm --user "$(id -u):$(id -g)" -v "$dest:/work:ro" -w /work openroad/orfs:asap7lock-ot6 sha256sum -c expected-inputs.sha256 >input-check.log 2>&1
for stage in branch_clock route_ff wave2 wave3 ff_wave3; do
    case "$stage" in route_ff|ff_wave3) mem=25;; *) mem=38;; esac
    ot-run --hosts "$lane_host" --no-spill --dir "$dest" --mem "$mem" --threads 12 -- bash "run_$stage.sh" > "$stage.log" 2>&1
done
grep '^CL19_WAVE3 GRT' wave3.log
grep '^CL19_WAVE3_FF' ff_wave3.log

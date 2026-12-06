#!/bin/bash
set -euo pipefail
audit=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
lane=$(dirname "$audit")
kit=${KIT:-$lane/pre_hat/gen/ot_s81sl_leaf__t74}
case "$(realpath "$kit")/" in "$lane"/*) ;; *) echo "KIT outside lane" >&2; exit 2;; esac
base=${JOB_BASE:-asap7/dp_ot_s81sl_leaf__t74/base}
r=$kit/run/results/$base
logs=$kit/run/logs/$base
image=openroad/orfs:asap7lock
threads=${THREADS:-8}
out=$(mktemp -d "$audit/${1:?stage}.XXXXXXXX")
echo "EVIDENCE_OUTPUT=$out"
run=(docker run --rm --user "$(id -u):$(id -g)" --cpus="$threads" -e HOME=/tmp -e "THREADS=$threads" -v "$audit:/audit:ro" -v "$out:/out" -v "$kit:/work:ro" -w /OpenROAD-flow-scripts/flow)

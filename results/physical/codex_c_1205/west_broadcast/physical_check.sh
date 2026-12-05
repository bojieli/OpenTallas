#!/bin/bash
set -euo pipefail
kit=$1
audit=$2
stage=$3
odb=$(echo "$kit"/run/results/asap7/*/base/"$stage".odb)
case "$stage" in
    6_final)
        echo "read_db /kit/${odb#"$kit"/}" > "$audit/check.tcl"
        echo 'drt::check_drc -output_file /audit/fresh.rpt' >> "$audit/check.tcl"
        docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit:/kit:ro" -v "$audit:/audit" openroad/orfs:asap7lock           /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /audit/check.tcl > "$audit/fresh.log"
        python3 - "$kit" "$audit" <<'PY'
import hashlib,json,sys
from pathlib import Path
kit, audit=map(Path,sys.argv[1:])
metric=next(kit.glob("run/logs/asap7/*/base/5_2_route.json"))
report=json.loads(metric.read_text())
d={"router_drc":report["detailedroute__route__drc_errors"],"fresh_drc":sum(l.startswith("violation type:") for l in (audit/"fresh.rpt").open()),"metric_sha256":hashlib.sha256(metric.read_bytes()).hexdigest()}
(audit/"drc.json").write_text(json.dumps(d)+"\n")
PY
        ;;
    *)
        docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit":/kit:ro -v "$audit:/audit" -e ODB="/kit/${odb#"$kit"/}" openroad/orfs:asap7lock           /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /audit/check_odb.py
        ;;
esac

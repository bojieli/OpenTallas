#!/bin/bash
set -euo pipefail
bash route_station_clock.sh
python3 bind_extracted_edges.py > station_clock/bind.log 2>&1

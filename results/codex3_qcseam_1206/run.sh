#!/bin/bash
set -euo pipefail
work=$(cd "$1" && pwd)
cd "$work"
"$HOME/.local/opentallas-tools/bin/sta" -exit replay.tcl > sta.log 2>&1
grep -q 'QC_CPPR_DONE 125' sta.log

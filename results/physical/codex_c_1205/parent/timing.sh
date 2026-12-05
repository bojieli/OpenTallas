#!/bin/bash
set -eu
p=$PWD/postkit
python3 -I "$p/signoff.py" run --run-dir "$PWD/run" --kit "$p" --out "$PWD/timing" --flow-tag "$(head -1 "$p/flow_tag")" --docker docker --corners tt,ff

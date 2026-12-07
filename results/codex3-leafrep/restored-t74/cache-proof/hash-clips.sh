#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
window=$1
[[ $(find "$window" -maxdepth 1 -name 'merged_*.gds' -type f | wc -l) -eq 25 ]]
[[ $(find "$window" -maxdepth 1 -name 'parent_only_*.gds' -type f | wc -l) -eq 25 ]]
(
    for f in "$window"/merged_*.gds "$window"/parent_only_*.gds; do
        digest=$(sha256sum "$f")
        printf '%s  %s\n' "${digest%% *}" "${f##*/}"
    done
) > clips.exact.partial
test "$(wc -l < clips.exact.partial)" = 50
mv clips.exact.partial clips.exact.sha256

#!/bin/bash
# EXPLORER-FABLE-1: list the signed-layout archives on this host (names, paths, sizes only) and hand the index to the explorer service and the hub count.
# Runs on the workstation from explorer-archive-index.service; archive_index_gate.py stands between the listing and both copies (12-25: a failed listing had
# replaced the good one).  OT_ARCHIVE_INDEX_SHORTER_OK="why" once after a real clean-up of the archive.
set -euo pipefail
D="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KEEP="${OT_ARCHIVE_INDEX_KEEP:-$HOME/.local/state/opentallas-explorer/archive_index}"
T=$(mktemp); trap 'rm -f "$T"' EXIT
nice -n 15 python3 -I "$D/archive_index.py" > "$T"
python3 -I "$D/archive_index_gate.py" "$T" "$KEEP" --shorter-ok "${OT_ARCHIVE_INDEX_SHORTER_OK:-}"
push() {   # host, path: copied beside the target, compared, then renamed
    local s; s=$(sha256sum < "$T" | cut -d' ' -f1)
    timeout 60 scp -q -o BatchMode=yes -o ControlPath=none -o ConnectTimeout=10 "$T" "$1:$2.new" &&
        timeout 30 ssh -n -o BatchMode=yes -o ControlPath=none "$1" "[ \"\$(sha256sum < $2.new | cut -d' ' -f1)\" = $s ] && mv $2.new $2"
}
rc=0
push epyc8 /srv/opentallas-scratch2/claude/explorer-fable-1/state/archive_index.json || { echo "push to epyc8 failed" >&2; rc=1; }
push intel2 .local/state/fleet-viz/agidock_archive_index.json || { echo "push to the hub failed" >&2; rc=1; }
exit $rc

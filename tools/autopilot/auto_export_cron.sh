#!/bin/bash
# Archive host wrapper installed as ~/bin/ot-auto-export/cron.sh.
# Use one promoted runtime for the exporter and both dependencies. Keep the
# previous copy if any new file is unavailable or cannot be parsed.
D=/home/ubuntu/bin/ot-auto-export
F=/home/ubuntu/bin/fleet
R=/srv/opentallas-scratch2/claude/rt
python=/usr/bin/python3

mkdir -p "$F" || exit 1
stage=$(mktemp -d "$D/.runtime.XXXXXX") || exit 1
fetch() {
    local snapshot=$1 path=$2 dst=$3
    scp -q -o BatchMode=yes -o ConnectTimeout=15 "intel2:$R/$snapshot/tools/$path" "$stage/$dst" &&
        "$python" -I -c 'import ast, pathlib, sys; ast.parse(pathlib.Path(sys.argv[1]).read_text())' "$stage/$dst"
}

refresh() {
    local snapshot
    snapshot=$(ssh -n -o BatchMode=yes -o ConnectTimeout=15 intel2 "readlink '$R/current'") || return 1
    [[ "$snapshot" =~ ^[0-9a-f]{12}$ ]] || return 1
    fetch "$snapshot" autopilot/signed_compress.py signed_compress.py &&
        fetch "$snapshot" fleet/not_record.py not_record.py &&
        fetch "$snapshot" autopilot/auto_export.py auto_export.py &&
        mv -f -- "$stage/signed_compress.py" "$D/signed_compress.py" &&
        mv -f -- "$stage/not_record.py" "$F/not_record.py" &&
        mv -f -- "$stage/auto_export.py" "$D/auto_export.py"
}

if ! refresh; then
    printf '%s exporter refresh incomplete, using installed copy\n' "$(date -Is)" >&2
fi
rm -f -- "$stage/signed_compress.py" "$stage/not_record.py" "$stage/auto_export.py"
rmdir -- "$stage"

# COORD 11-25 archive reserve. The cron entry holds the existing pull lock.
export OT_RTX_RESERVE_GB=${OT_RTX_RESERVE_GB:-90}
exec /usr/bin/timeout 21000 "$python" -I "$D/auto_export.py" rtx-pull --hub intel2 >>"$D/rtx.log" 2>&1

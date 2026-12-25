#!/bin/bash
# Archive host wrapper installed as ~/bin/ot-auto-export/cron.sh.
# Use one promoted runtime for the exporter and its dependencies. The files are staged in the INSTALLED LAYOUT
# (<stage>/ot-auto-export, <stage>/fleet, <stage>/die_plan: auto_export.py imports ../fleet and ../die_plan), the staged
# exporter must start (--help imports everything) before ANY file is installed, then all are installed together.
# Keep the previous copies if any file is unavailable, cannot be parsed or the staged exporter cannot start.
# EXPORT-GATE 12-11: export_gate.py (tools/die_plan) joined the list (EXPORT-NOW 12-15: codex_lift.py too; GRT-LAYER 12-17: autopilot/grt_layer_table.py beside auto_export.py); a new import of auto_export.py must be added here
# (tools/autopilot/test_auto_export_install_layout_1211.py compares the two).
D=/home/ubuntu/bin/ot-auto-export
F=/home/ubuntu/bin/fleet
P=/home/ubuntu/bin/die_plan
R=/srv/opentallas-scratch2/claude/rt
python=/usr/bin/python3

mkdir -p "$F" "$P" || exit 1
stage=$(mktemp -d "$D/.runtime.XXXXXX") || exit 1
mkdir -p "$stage/ot-auto-export" "$stage/fleet" "$stage/die_plan" || exit 1
fetch() {
    local snapshot=$1 path=$2 dst=$3
    scp -q -o BatchMode=yes -o ConnectTimeout=15 "intel2:$R/$snapshot/tools/$path" "$stage/$dst" &&
        "$python" -I -c 'import ast, pathlib, sys; ast.parse(pathlib.Path(sys.argv[1]).read_text())' "$stage/$dst"
}

refresh() {
    local snapshot
    snapshot=$(ssh -n -o BatchMode=yes -o ConnectTimeout=15 intel2 "readlink '$R/current'") || return 1
    [[ "$snapshot" =~ ^[0-9a-f]{12}$ ]] || return 1
    fetch "$snapshot" autopilot/signed_compress.py ot-auto-export/signed_compress.py &&
        fetch "$snapshot" autopilot/grt_layer_table.py ot-auto-export/grt_layer_table.py &&
        fetch "$snapshot" fleet/not_record.py fleet/not_record.py &&
        fetch "$snapshot" die_plan/export_gate.py die_plan/export_gate.py &&
        fetch "$snapshot" die_plan/routed_tier_check.py die_plan/routed_tier_check.py &&
        fetch "$snapshot" die_plan/codex_lift.py die_plan/codex_lift.py &&
        fetch "$snapshot" autopilot/auto_export.py ot-auto-export/auto_export.py &&
        "$python" -I "$stage/ot-auto-export/auto_export.py" --help >/dev/null 2>"$stage/start.err" || {
            printf '%s staged exporter does not start: %s\n' "$(date -Is)" "$(tail -n 1 "$stage/start.err" 2>/dev/null)" >&2; return 1; }
    mv -f -- "$stage/ot-auto-export/signed_compress.py" "$D/signed_compress.py" &&
        mv -f -- "$stage/ot-auto-export/grt_layer_table.py" "$D/grt_layer_table.py" &&
        mv -f -- "$stage/fleet/not_record.py" "$F/not_record.py" &&
        mv -f -- "$stage/die_plan/export_gate.py" "$P/export_gate.py" &&
        mv -f -- "$stage/die_plan/routed_tier_check.py" "$P/routed_tier_check.py" &&
        mv -f -- "$stage/die_plan/codex_lift.py" "$P/codex_lift.py" &&
        mv -f -- "$stage/ot-auto-export/auto_export.py" "$D/auto_export.py"
}

if ! refresh; then
    printf '%s exporter refresh incomplete, using installed copy\n' "$(date -Is)" >&2
fi
rm -rf -- "$stage"

# COORD 11-25 archive reserve. The cron entry holds the existing pull lock.
export OT_RTX_RESERVE_GB=${OT_RTX_RESERVE_GB:-0}      # OWNER 12-06 (COORD 12-22 approved): export is never blocked by disk (the installed copy had this already)
# DB-ZST 12-24: rtx-pull is what writes the routed databases to AGIdock, so the switch belongs here (the hub drain, where it was set, writes metadata only).
# Needs every reader of the archive to take 6_final.odb.zst, merged_drc_queue.py included.  Old behaviour: OT_EXPORT_DB_ZST=0
export OT_EXPORT_DB_ZST=${OT_EXPORT_DB_ZST:-1}
exec /usr/bin/timeout 21000 "$python" -I "$D/auto_export.py" rtx-pull --hub intel2 >>"$D/rtx.log" 2>&1

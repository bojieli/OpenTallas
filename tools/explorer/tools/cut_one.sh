#!/bin/bash
# cut one layout pack from an archived signed DB on the archive host (EXPLORER-FABLE-1, COORD GO 2026-11-14)
# usage: cut_one.sh <node id> <kind|path>
W=${CUT_W:-/srv/opentallas-scratch/claude/explorer-cut-1114}
node="$1"; kind="${2%%|*}"; src="${2#*|}"
out=$W/cut/$node; mkdir -p "$out"
[ -f "$out/cut.json" ] && grep -q '"verify": "IDENTICAL"' "$out/cut.json" && { echo "$node DONE already"; exit 0; }
# the database: a plain file as it is, or a .zst (DB-ZST: the archive stores 6_final.odb as 6_final.odb.zst) decompressed into a work file first.
# Kinds: closed_archive, signed-export-1114 (rtx-pro copy) and opentallas-signed-1114 (the AGIdock archive of record, when this host can read it).
# A unit that rtx-pro no longer holds is cut from the archive's .odb or .odb.zst by naming the archive path (kind opentallas-signed-1114).
case "$kind" in closed_archive|signed-export-1114|opentallas-signed-1114) ;; *) echo "$node SKIP no local archive copy ($src)"; exit 4;; esac
db="$src"; tmpdb=""
if ! { [ -s "$src" ] && [ "${src%.zst}" = "$src" ]; }; then
  z="$src"; [ "${z%.zst}" = "$z" ] && z="$src.zst"
  [ -s "$z" ] || { echo "$node SKIP no local copy ($src, $z)"; exit 4; }
  mkdir -p "$W/db/$node"; db="$W/db/$node/6_final.odb"; tmpdb=1
  [ -s "$db" ] || nice -n 15 zstd -q -d -f "$z" -o "$db" || { rm -f "$db"; rmdir "$W/db/$node" 2>/dev/null; echo "$node UNZSTD_FAIL"; exit 2; }
fi
size=$(stat -c %s "$db"); mem=$(( size * 16 / 1000000000 + 16 ))   # the tile step (outside the container) peaks well above the extraction
cd $W
ot-heavy --mem $mem -- python3 -I tools/fleet_viz/design_export.py cut --node "$node" --db "$db" --work "$out" --py "$(command -v python3)" --node-bin "$(command -v node)" --db-label "$([ "$kind" = opentallas-signed-1114 ] && echo agidock || echo rtx-pro):$src" --no-timing --drop-raw > "$out/cut.log" 2>&1
rc=$?
[ -n "$tmpdb" ] && { rm -f "$db"; rmdir "$W/db/$node" 2>/dev/null; }
echo "$node rc=$rc $(grep -o '"verify": "[A-Z]*"' "$out/cut.json" 2>/dev/null) $(tail -1 "$out/cut.log" | cut -c1-160)"
exit $rc

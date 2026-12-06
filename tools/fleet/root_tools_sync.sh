#!/bin/bash
# root_tools_sync.sh -- keep the ROOT-installed fleet tools equal to rt/current (FLEET-UTIL 12-06).
# Why: rt promotion (ot-tools-sync catchup, user ubuntu) updates /srv/opentallas-scratch2/claude/rt/<sha> but the admission tools run from root-owned copies in
# /usr/local/bin, which nothing replaced (ot-heavy-reconcile stayed f3697b64a834 for hours after the admission fixes were promoted).  This script, run as ROOT by
# ot-root-tools-sync.timer (every 10 min, systemd/ot-root-tools-sync.{service,timer}), installs each pair when the sha differs:
#     rt/current/tools/fleet/ot-heavy            -> /usr/local/bin/ot-heavy
#     rt/current/tools/fleet/ot-heavy-reconcile  -> /usr/local/bin/ot-heavy-reconcile
#     rt/current/tools/fleet/ot-heavy-stop       -> /usr/local/bin/ot-heavy-stop
#     rt/current/tools/fleet/ot-heavy-exit       -> /usr/local/lib/ot-heavy/ot-heavy-exit
#     rt/current/tools/fleet/ot-docker-relocate.sh -> /usr/local/bin/ot-docker-relocate
# Safety: the source must resolve under RT_ROOT (default /srv/opentallas-scratch2/claude/rt) and be owned by the ubuntu user; a syntax check must pass (bash -n /
# python3 py_compile by shebang); the old file is kept as <dest>.bak-<UTC stamp> (the 3 newest backups are kept); the new file is written beside the destination and
# renamed over it (atomic: a running ot-heavy keeps its old inode).  Each install is one line in /var/log/ot-root-tools-sync.log.  --dry only prints.
# Env for tests: RT_ROOT, DEST_PREFIX (prepended to every destination), SRC_OWNER (default ubuntu; empty = skip the owner check), LOG.
set -u
RT_ROOT=${RT_ROOT:-/srv/opentallas-scratch2/claude/rt}
CUR=${CUR:-$RT_ROOT/current}
DEST_PREFIX=${DEST_PREFIX:-}
SRC_OWNER=${SRC_OWNER-ubuntu}
LOG=${LOG:-/var/log/ot-root-tools-sync.log}
DRY=0; [ "${1:-}" = "--dry" ] && DRY=1
PAIRS="ot-heavy:/usr/local/bin/ot-heavy ot-heavy-reconcile:/usr/local/bin/ot-heavy-reconcile ot-heavy-stop:/usr/local/bin/ot-heavy-stop ot-heavy-exit:/usr/local/lib/ot-heavy/ot-heavy-exit ot-docker-relocate.sh:/usr/local/bin/ot-docker-relocate"
rc=0
cur_real=$(readlink -f "$CUR") || exit 1
case "$cur_real" in "$RT_ROOT"/*) ;; *) echo "root_tools_sync: $CUR resolves outside $RT_ROOT: refused" >&2; exit 2;; esac
for p in $PAIRS; do
  s="$cur_real/tools/fleet/${p%%:*}"; d="$DEST_PREFIX${p#*:}"
  [ -f "$s" ] || { echo "root_tools_sync: no source $s (skipped)"; continue; }
  if [ -n "$SRC_OWNER" ] && [ "$(stat -c %U "$s")" != "$SRC_OWNER" ]; then echo "root_tools_sync: $s not owned by $SRC_OWNER: refused"; rc=3; continue; fi
  a=$(sha256sum "$s" | cut -c1-64); b=$(sha256sum "$d" 2>/dev/null | cut -c1-64)
  [ "$a" = "$b" ] && continue
  first=$(head -c 120 "$s" | head -1)
  case "$first" in
    *python*) python3 -c "import sys;compile(open(sys.argv[1]).read(),sys.argv[1],'exec')" "$s" || { echo "root_tools_sync: $s fails python syntax: refused"; rc=4; continue; };;
    *) bash -n "$s" || { echo "root_tools_sync: $s fails bash -n: refused"; rc=4; continue; };;
  esac
  if [ $DRY = 1 ]; then echo "DRY install $s -> $d (${b:0:12} -> ${a:0:12})"; continue; fi
  mkdir -p "$(dirname "$d")"
  [ -f "$d" ] && cp -p "$d" "$d.bak-$(date -u +%m%d%H%M%S)"
  install -m 0755 "$s" "$d.new.$$" && mv -f "$d.new.$$" "$d"
  ls -1t "$d".bak-* 2>/dev/null | tail -n +4 | xargs -r rm -f
  echo "$(date -u +%FT%TZ) $d ${b:0:12} -> ${a:0:12} from $cur_real" >> "$LOG" 2>/dev/null
  echo "root_tools_sync: installed $d"
done
exit $rc

#!/bin/bash
# usage: install_m11_ledger_push.sh SRC_FLEET_DIR [--write]      (on the hub; SRC_FLEET_DIR = a checkout's tools/fleet)
# Installs the M11 ledger snapshot pusher: m11_ledger_push.py AND ot_m12_hold.py (check imports it) into ~/.local/lib/ot-m11/, the two units into
# ~/.config/systemd/user/, then enables the timer.  DRY by default: it rehearses in a temp copy (push --dry-run against every host, read-only; check) and prints
# what it would write.  --write installs (copy + mv, a .bak-<UTC> of anything replaced) and enables the timer.
# Refuses unless the rt that the hosts run (RT_CURRENT, default the hub's rt/current) already carries the snapshot reader: until it does the hosts ignore the
# snapshot and the timer would only fill disks.  OT_M11_OVERRIDE_RT=1 skips that check (rehearsal only).
set -euo pipefail
SRC=${1:?usage: install_m11_ledger_push.sh SRC_FLEET_DIR [--write]}
MODE=${2:-}
LIB=${OT_M11_LIB:-$HOME/.local/lib/ot-m11}
UNITS=${OT_M11_UNITS:-$HOME/.config/systemd/user}
RT_CURRENT=${RT_CURRENT:-/srv/opentallas-scratch2/claude/rt/current}
TS=$(date -u +%Y%m%dT%H%M%SZ)
# the install is for the hub only: the hostname test is spoofable (see m11_ledger_push.py), so this is a guard against a mistake, not against intent
[ "$(hostname)" = "tolerant-swine" ] && [ -f "$HOME/coord/lanes/M10-M11-EXCEPTIONS.tsv" ] \
  || [ "${OT_M11_ALLOW_OFFHUB:-0}" = 1 ] \
  || { echo "REFUSED: this is not the hub (hostname tolerant-swine with ~/coord/lanes/M10-M11-EXCEPTIONS.tsv): the timer pushes the HUB ledger" >&2; exit 4; }
for f in m11_ledger_push.py ot_m12_hold.py systemd/m11-ledger-push.service systemd/m11-ledger-push.timer; do
  [ -f "$SRC/$f" ] || { echo "missing $SRC/$f" >&2; exit 2; }
done
python3 -I -c "import ast,sys; [ast.parse(open(f).read()) for f in sys.argv[1:]]" "$SRC/m11_ledger_push.py" "$SRC/ot_m12_hold.py"
if [ "${OT_M11_OVERRIDE_RT:-0}" != 1 ]; then
  grep -q 'SNAPSHOT_MAX_AGE_S' "$RT_CURRENT/tools/fleet/ot_m12_hold.py" 2>/dev/null \
    || { echo "REFUSED: $RT_CURRENT/tools/fleet/ot_m12_hold.py has no snapshot reader: promote an rt carrying it first" >&2; exit 3; }
fi
T=$(mktemp -d /tmp/m11-install-rehearsal.XXXXXX)
trap 'rm -rf "$T"' EXIT
cp "$SRC/m11_ledger_push.py" "$SRC/ot_m12_hold.py" "$T/"
echo "== rehearsal in a temp copy (read-only against the hosts)"
python3 -I "$T/m11_ledger_push.py" push --dry-run || echo "(push --dry-run exit $?: 1 = a tamper / host-local ledger reported, 3 = an unreachable host)"
python3 -I "$T/m11_ledger_push.py" check || echo "(check exit $?: 1 = a host has no verifiable snapshot yet: expected before the first push)"
[ "$MODE" = "--write" ] || { echo "== dry: nothing installed; re-run with --write after COORD's go"; exit 0; }
echo "== installing into $LIB and $UNITS (backups .bak-$TS)"
mkdir -p "$LIB" "$UNITS"
inst() { # SRC DST
  [ ! -f "$2" ] || cp -p "$2" "$2.bak-$TS"
  cp "$1" "$2.new.$TS"; mv -T "$2.new.$TS" "$2"
}
inst "$SRC/m11_ledger_push.py" "$LIB/m11_ledger_push.py"
inst "$SRC/ot_m12_hold.py" "$LIB/ot_m12_hold.py"
inst "$SRC/systemd/m11-ledger-push.service" "$UNITS/m11-ledger-push.service"
inst "$SRC/systemd/m11-ledger-push.timer" "$UNITS/m11-ledger-push.timer"
systemctl --user daemon-reload
systemctl --user enable --now m11-ledger-push.timer
echo "enabled: $(systemctl --user is-active m11-ledger-push.timer); first push at the next 10-min mark"
echo "rollback: systemctl --user disable --now m11-ledger-push.timer; for f in m11_ledger_push.py ot_m12_hold.py; do [ -f $LIB/\$f.bak-$TS ] && mv -T $LIB/\$f.bak-$TS $LIB/\$f || rm -f $LIB/\$f; done; for u in service timer; do [ -f $UNITS/m11-ledger-push.\$u.bak-$TS ] && mv -T $UNITS/m11-ledger-push.\$u.bak-$TS $UNITS/m11-ledger-push.\$u || rm -f $UNITS/m11-ledger-push.\$u; done; systemctl --user daemon-reload"

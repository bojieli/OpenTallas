#!/bin/bash
# AUTOLOOP/WIRE guarded collector: waits until rt/current carries the loop (main >= 87524835f3d), then installs autoloop-enqueue.timer with an
# EMPTY per-family auto list (nothing can launch), runs one tick, posts the result and exits.  Gives up after 24 h.  Cancel: systemctl --user stop autoloop-install-wait
RT=/srv/opentallas-scratch2/claude/rt/current
C=$HOME/coord
say() { bash "$C/bin/post.sh" AUTOLOOP "$1" >/dev/null 2>&1; echo "$1"; }
for i in $(seq 1 720); do
  grep -q LEDGER_VISIBLE "$RT/tools/autoloop/autoloop_enqueue.py" 2>/dev/null && break
  [ "$i" = 720 ] && { say "FAIL [AUTOLOOP/WIRE -> AUTOLOOP, DIECOMP] install collector gave up after 24 h: rt/current $(readlink -f $RT) still has no tools/autoloop enqueue; timer NOT installed"; exit 1; }
  sleep 120
done
rel=$(readlink -f $RT)
n=$(python3 -I - <<'PY'
import json, os
p = os.path.expanduser("~/coord/autopilot/autoloop.json")
c = json.load(open(p))
if c.get("mode") == "dry":
    del c["mode"]                     # launching is governed by the per-family "auto" list alone
c.setdefault("auto", [])
open(p + ".tmp", "w").write(json.dumps(c, indent=1) + "\n")
os.replace(p + ".tmp", p)
print(len(c["auto"]) if c.get("mode") != "off" else 0)
PY
) || { say "FAIL [AUTOLOOP/WIRE -> AUTOLOOP] install collector: autoloop.json unreadable; timer NOT installed"; exit 1; }
[ "$n" = 0 ] || { say "FAIL [AUTOLOOP/WIRE -> AUTOLOOP, DIECOMP] install collector: autoloop.json auto list is not empty; timer NOT installed, decide first"; exit 1; }
bash "$RT/tools/autopilot/install_autoloop.sh" || { say "FAIL [AUTOLOOP/WIRE -> AUTOLOOP] install_autoloop.sh failed on $rel"; exit 1; }
systemctl --user start autoloop-enqueue.service; rc=$?
line=$(grep "^autoloop " $HOME/.local/state/autoloop-enqueue.log | tail -1)
rows=$(wc -l < $C/lanes/AUTOLOOP.tsv 2>/dev/null || echo 0)
next=$(systemctl --user list-timers autoloop-enqueue.timer --no-pager | sed -n 2p | awk '{print $1,$2,$3,$4}')
if [ $rc != 0 ] || [ "$rows" -lt 3 ] || ! echo "$line" | grep -q "launched 0"; then
  systemctl --user disable --now autoloop-enqueue.timer
  say "FAIL [AUTOLOOP/WIRE -> AUTOLOOP, DIECOMP] first tick on $rel rc $rc, ledger lines $rows: ${line:-no tick line} | $(tail -3 $HOME/.local/state/autoloop-enqueue.log | tr '\n' ' ' | cut -c1-600). Timer disabled again."
  exit 1
fi
"$C/bin/coord-commit.sh" "AUTOLOOP ledger first tick" lanes/AUTOLOOP.tsv lanes/AUTOLOOP-DRY.tsv autopilot/autoloop.json >/dev/null 2>&1
say "MERGED+INSTALLED [AUTOLOOP/WIRE -> AUTOLOOP, DIECOMP, COORD] autoloop-enqueue.timer enabled on the hub from $rel; auto families none (nothing launches); one tick verified: $line; lanes/AUTOLOOP.tsv $rows lines; next run $next. Note: hub noprog unit runs ~/.local/bin/ot-noprog-watchdog, which this install does not update."

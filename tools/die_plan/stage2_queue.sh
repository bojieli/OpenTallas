#!/bin/bash
# stage2_queue.sh KIT [MEM_GB] [THREADS]  -- AUTO-CLOSE 12-06: start stage 2 (stage2_close.py: automatic setup + hold closure of the routed
# database) for a kit whose stage-1 route was exported.  Called by run_kit.sh after the stage-1 record, in its OWN systemd scope, so
#   * this process holds the kit dir (cwd + command line) after the route unit ends: a routed kit with no live process is deleted
#     within minutes and the export keeps no database, so stage 2 could never start from the archive (KV ec8 / ec9, 12-06);
#   * it is not charged to the route unit, and it YIELDS to stage 1: it asks for memory only while this host has no waiter and admits
#     MEM (ot-heavy-reconcile --free: waiting == 0 and admit_gb >= MEM), then runs through ot-heavy at stage-2 CPU priority.
# No deadline: it waits as long as stage 1 needs the memory (one log line per 30 min); it lets the kit go (exit 4) when the disk of
# the kit is OT_STAGE2_DISK_PCT (85) percent full, so waiting holders never fill a host.  env: OT_STAGE2_POLL_S (120), OT_STAGE2_ARGS.
# Exit = stage2_close's (0 PASS, 1 not closed with reasons in KIT/s2close/S2CLOSE.json, 3 step failed), 2 usage / no routed database,
# 4 disk guard.
set -u
K=$(cd "${1:?kit dir}" && pwd) || exit 2
# own scope when the user manager is reachable (else it stays in the caller's unit, which then lives until this ends)
if [ -z "${OT_S2Q_SCOPED:-}" ] && command -v systemd-run >/dev/null 2>&1 && systemctl --user show-environment >/dev/null 2>&1; then
  export OT_S2Q_SCOPED=1
  exec systemd-run --user --scope -q --unit="s2close-$$-$(date +%s)" -- bash "$0" "$@"
fi
MEM=${2:-}; TH=${3:-16}; POLL=${OT_STAGE2_POLL_S:-120}
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$K" || exit 2
# a holder started from a systemd --user timer can lack the docker group of a login shell (epyc9 12-06: "permission denied while trying to
# connect to the docker API", every step failed in seconds): take the group through sg when that is what is missing
if [ -z "${OT_S2Q_SG:-}" ] && ! docker ps -q >/dev/null 2>&1 && command -v sg >/dev/null 2>&1 && sg docker -c "docker ps -q" >/dev/null 2>&1; then
  export OT_S2Q_SG=1
  exec sg docker -c "$(printf '%q ' bash "$0" "$@")"
fi
B=$(ls -d "$K"/run/results/*/*/base 2>/dev/null | head -1)
if [ -z "$B" ] || { [ ! -f "$B/6_final.odb" ] && [ ! -f "$B/5_route.odb" ]; }; then echo "STAGE2-QUEUE no routed database under $K/run/results"; exit 2; fi
N=$(basename "$(dirname "$B")")
# memory from the size of the routed database (the docker shim enforces the request as a hard cap): the incremental detail route of a
# 2.05 GB database (hd_serdes, 3.96 M instances) peaked at 43.2 GB and was killed under a 40 GB request (12-06).  48 GB floor.
if [ -z "$MEM" ]; then
  DBF="$B/6_final.odb"; [ -f "$DBF" ] || DBF="$B/5_route.odb"
  MEM=$(python3 -I -c 'import os,sys; g=os.path.getsize(sys.argv[1])/2**30; print(int(max(48, 24 + 28*g + 0.999)))' "$DBF" 2>/dev/null); MEM=${MEM:-48}
fi
[ ! -e "$K/s2close/S2CLOSE.json" ] || { echo "STAGE2-QUEUE $K/s2close/S2CLOSE.json exists: this routed database already went through stage 2"; exit 0; }
FS=      # stage2_close picks the newest sign-off record of THIS database by sha256 itself (else it runs a fresh one)
ot_s2_ready() { # 0 = no waiter on this host and MEM is admitted now
  local j; j=$(ot-heavy-reconcile --free 2>/dev/null) || return 1
  python3 -I -c 'import json,sys
j=json.loads(sys.argv[1]); sys.exit(0 if int(j.get("waiting") or 0) == 0 and float(j.get("admit_gb") or 0) >= float(sys.argv[2]) else 1)' "$j" "$MEM" 2>/dev/null
}
# RESERVED SLOT (COORD 12-06: on a host that always has memory waiters the yield rule meant stage 2 never ran): ONE stage-2 job per host may
# start while stage 1 has waiters, when the host really has the memory (MemAvailable >= MEM + OT_STAGE2_SLOT_HEADROOM_GB, default 64).  The
# slot is a host lock held for the whole run; the job still goes through ot-heavy (it is one more waiter there, at stage-2 CPU priority).
# OT_STAGE2_SLOT=0 turns the slot off (pure yield).
SLOT_LOCK="${HOME:-/tmp}/.local/state/ot-stage2/slot.lock"
ot_s2_slot() {
  [ "${OT_STAGE2_SLOT:-1}" != 0 ] || return 1
  local j; j=$(ot-heavy-reconcile --free 2>/dev/null) || return 1
  python3 -I -c 'import json,sys
j=json.loads(sys.argv[1]); sys.exit(0 if float(j.get("avail_gb") or 0) >= float(sys.argv[2]) + float(sys.argv[3]) else 1)' "$j" "$MEM" "${OT_STAGE2_SLOT_HEADROOM_GB:-64}" 2>/dev/null || return 1
  mkdir -p "$(dirname "$SLOT_LOCK")" 2>/dev/null
  exec 9>"$SLOT_LOCK" || return 1
  flock -n 9 && return 0
  exec 9>&-
  return 1
}
t0=$(date +%s); last=0; HOW=free
until ot_s2_ready; do
  if ot_s2_slot; then HOW="the reserved stage-2 slot of this host (stage 1 has waiters)"; break; fi
  now=$(date +%s)
  if [ $((now - last)) -ge 1800 ]; then echo "STAGE2-QUEUE $(date -u +%FT%TZ) $N yields to stage 1 (waiters or < $MEM GB admitted), waited $(( (now - t0) / 60 )) min"; last=$now; fi
  pct=$(df --output=pcent "$K" 2>/dev/null | tail -1 | tr -dc 0-9)
  if [ -n "$pct" ] && [ "$pct" -ge "${OT_STAGE2_DISK_PCT:-85}" ]; then echo "STAGE2-QUEUE $N gives the kit up: disk ${pct}% full, stage 2 not run"; exit 4; fi
  sleep "$POLL"
done
echo "STAGE2-QUEUE $(date -u +%FT%TZ) $N starts after $(( ($(date +%s) - t0) / 60 )) min ($HOW)"
OT_HEAVY_STAGE=2 ot-heavy --mem "$MEM" -- env OT_HEAVY_STAGE=2 python3 -I "$HERE/stage2_close.py" run --kit "$K" --base "$B" --name "$N" --threads "$TH" $FS ${OT_STAGE2_ARGS:-}
rc=$?
echo "STAGE2-QUEUE $(date -u +%FT%TZ) $N stage2_close exit $rc"
# host ledger (one line per run; no tree walk needed to list results)
[ -n "${HOME:-}" ] && mkdir -p "$HOME/.local/state/ot-stage2" 2>/dev/null && printf '%s\t%s\t%s\t%s\n' "$(date -u +%FT%TZ)" "$rc" "$N" "$K" >> "$HOME/.local/state/ot-stage2/results.tsv" 2>/dev/null
# one measured line per block on the hub post (best effort; OT_STAGE2_POST=0 turns it off)
if [ "${OT_STAGE2_POST:-1}" != 0 ] && [ -s "$K/s2close/S2CLOSE.json" ]; then
  LINE=$(python3 -I -c 'import json,sys
r=json.load(open(sys.argv[1]))
print("%s | timed from %s | first %s | final %s | steps: %s" % (r.get("verdict"), r.get("first_signoff"), json.dumps(r.get("first")), json.dumps(r.get("final")), "; ".join("%s -> %s" % (s.get("step"), s.get("result") or s.get("note")) for s in r.get("steps", []))[:900]))' "$K/s2close/S2CLOSE.json" 2>/dev/null)
  printf -- '- %s RESULT [AUTO-CLOSE stage2_queue, %s] %s: %s (%s/s2close/S2CLOSE.json)\n' "$(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M PST')" "$(hostname -s)" "$N" "$LINE" "$K" \
    | timeout 90 ssh -o BatchMode=yes -o ConnectTimeout=30 "$(h=${OT_HUB_HOST:-$(awk '{print $1; exit}' ~/.config/ot-hub/name 2>/dev/null)}; echo "${h:-intel2}")" 'cat >> ~/coord/lanes/posts/AUTO-CLOSE.md' 2>/dev/null || true
fi
exit $rc

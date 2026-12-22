#!/bin/bash
# stage2_queue.sh KIT [MEM_GB] [THREADS]  -- AUTO-CLOSE 12-06: start stage 2 (stage2_close.py: automatic setup + hold closure of the routed
# database) for a kit whose stage-1 route was exported.  Called by run_kit.sh after the stage-1 record, in its OWN systemd scope, so
#   * this process holds the kit dir (cwd + command line) after the route unit ends: a routed kit with no live process is deleted
#     within minutes and the export keeps no database, so stage 2 could never start from the archive (KV ec8 / ec9, 12-06);
#   * it is not charged to the route unit, and it YIELDS to stage 1: it asks for memory only while this host has no waiter and admits
#     MEM (ot-heavy-reconcile --free: waiting == 0 and admit_gb >= MEM), then runs through ot-heavy at stage-2 CPU priority.
# No deadline: it waits as long as stage 1 needs the memory (one log line per 30 min); it lets the kit go (exit 4) only when the filesystem of
# the kit has less than OT_STAGE2_DISK_FREE_GB (40) GB free (a percentage said nothing: 99 % of 3 TB is 30 GB.. or 500 GB), so waiting holders never fill a host.  env: OT_STAGE2_POLL_S (120), OT_STAGE2_ARGS.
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
if [ -e "$K/.no_stage2" ]; then echo "STAGE2-QUEUE $K/.no_stage2: dropped from stage 2"; exit 0; fi
# FLEET 12-12 (OWNER stage-2 decision 03:45 UTC via COORD: S81 and KV stage 2 is outside the Dec 31 scope): kits whose path matches a HOLD line of
# stage2_hold.txt (next to this script, so it follows rt/current to every host) are not queued; a KEEP line (HEAD / QC) always wins.  To release:
# delete the HOLD lines (COORD word only).  The rule only ever stops NEW queueing; running stage-2 drivers are not touched here.
HOLDF="$HERE/stage2_hold.txt"
if [ -f "$HOLDF" ]; then
  held=; keep=
  while read -r kind rx; do
    case "$kind" in
      HOLD) if printf '%s\n' "$K" | grep -Eq -- "$rx"; then held=1; fi;;
      KEEP) if printf '%s\n' "$K" | grep -Eq -- "$rx"; then keep=1; fi;;
    esac
  done < "$HOLDF"
  if [ -n "$held" ] && [ -z "$keep" ]; then echo "STAGE2-QUEUE $K: HELD by $HOLDF (owner stage-2 decision 12-12: S81/KV stage 2 is outside the Dec 31 scope; not queued)"; exit 0; fi
fi
# R17: stage 2 starts on the stage-1 record, never beside it.  While the route / stage-1 record of this kit is still running and no
# record of its database exists, wait (the record's short scan and PG results are then reused, signoff.prior_geometry_results).
# a sealed job folder (<...>/ot-jobs/<job>/work) is deleted when its job ends, which can be while this waits: mirror it on every poll
SNAP=; case "$K" in */ot-jobs/*) SNAP=$(dirname "${K%/ot-jobs/*}/x")/AUTO-CLOSE/snap/$(basename "$(dirname "$K")");; esac
ot_s2_mirror() { [ -n "$SNAP" ] && [ -f "$K/config.mk" ] || return 0; mkdir -p "$SNAP"; cp -aln "$K/." "$SNAP/" 2>/dev/null; cp -an "$K/." "$SNAP/" 2>/dev/null; true; }
ot_s2_has_record() {
  local record
  for record in "$K"/stage1*/signoff.json "$K"/signoff*/signoff.json; do
    if [ -f "$record" ]; then return 0; fi
  done
  return 1
}
s1w=0
while ! ot_s2_has_record &&
      ps -eo args | grep -F -- "$K" | grep -Eq "run_kit[^ ]*\.sh|signoff\.py stage1|stage1_backfill\.py"; do
  [ "$s1w" = 0 ] && echo "STAGE2-QUEUE $(date -u +%FT%TZ) waits for the stage-1 record of $K"
  ot_s2_mirror
  s1w=1; sleep "${OT_STAGE2_POLL_S:-120}"
done
# SEALED-JOB SNAPSHOT (AUTO-CLOSE2 12-07): ot-job deletes a finished job folder whatever holds it, so a stage 2 queued on
# <...>/ot-jobs/<job>/work later found no config.mk / constraint.sdc / database (sle_st_a_v1, leaf t27 at 15:13 UTC).  Take a
# hard-link copy (no disk; the copy is made while the job still runs) and work on that.
ot_s2_mirror
if [ -n "$SNAP" ] && [ -f "$SNAP/config.mk" ]; then echo "STAGE2-QUEUE sealed job dir: working on the snapshot $SNAP"; K=$SNAP; cd "$K" || exit 2; fi
B=$(ls -d "$K"/run/results/*/*/base 2>/dev/null | head -1)
if [ -z "$B" ] || { [ ! -f "$B/6_final.odb" ] && [ ! -f "$B/5_route.odb" ]; }; then echo "STAGE2-QUEUE no routed database under $K/run/results"; exit 2; fi
N=$(basename "$(dirname "$B")")
# memory from the size of the routed database (the docker shim enforces the request as a hard cap): the incremental detail route of a
# 2.05 GB database (hd_serdes, 3.96 M instances) peaked at 43.2 GB and was killed under a 40 GB request (12-06).  48 GB floor.
if [ -z "$MEM" ]; then
  DBF="$B/6_final.odb"; [ -f "$DBF" ] || DBF="$B/5_route.odb"
  MEM=$(python3 -I -c 'import os,sys; g=os.path.getsize(sys.argv[1])/2**30; print(int(max(48, 24 + 28*g + 0.999)))' "$DBF" 2>/dev/null); MEM=${MEM:-48}
fi
ot_s2_needed() {
  if [ -e "$K/.no_stage2" ]; then
    echo "STAGE2-QUEUE $K/.no_stage2: dropped from stage 2"
    exit 0
  fi
  if [ -e "$K/s2close/S2CLOSE.json" ]; then
    echo "STAGE2-QUEUE $K/s2close/S2CLOSE.json exists: this routed database already went through stage 2"
    exit 0
  fi
}
ot_s2_needed
exec {S2_KIT_LOCK}>"$K/.stage2-queue.lock" || exit 2
if ! flock -n "$S2_KIT_LOCK"; then
  echo "STAGE2-QUEUE $K already has a stage-2 holder"
  exit 0
fi
FS=      # stage2_close picks the newest sign-off record of THIS database by sha256 itself (else it runs a fresh one)
# WHEN IT STARTS (12-06, after epyc13 ran out of memory with stage-2 routes on it: ot-heavy charged the class 14 GB, the p90 of its quick
# runs, for jobs that peak at 45-50 GB, and the first rule let any number start while there was no waiter):
#   * at most OT_STAGE2_MAX_PER_HOST (64 since 12-09: memory is the gate) stage-2 jobs per host, each holding one host lock for its whole run;
#   * only when the host REALLY has the memory: MemAvailable >= MEM + OT_STAGE2_SLOT_HEADROOM_GB (64);
#   * while stage 1 has memory waiters only ONE of them (the reserved slot: without it stage 2 never ran on a saturated host);
#     OT_STAGE2_SLOT=0 = none while there are waiters.
# The job still goes through ot-heavy at stage-2 CPU priority.
LOCKDIR="${HOME:-/tmp}/.local/state/ot-stage2"
# R37 T2 / COORD 12-10: Dec 31 sign-off scope is HEAD + QC.  A HEAD / QC kit starts on MemAvailable >= MEM + headroom.  Any other kit (S81, KV, ...) also
# needs OT_STAGE2_LOW_EXTRA_GB more (default 200) WHILE a HEAD / QC kit is waiting on this host, so a waiting HEAD / QC unit wins the polling race and
# S81 / KV run on idle capacity.  With no HEAD / QC waiter the extra does not apply (no starvation): a waiting HEAD / QC kit keeps the marker
# $LOCKDIR/hq-waiting.<pid> until it starts or exits; a marker whose pid is gone is ignored.
LOCKDIR="${HOME:-/tmp}/.local/state/ot-stage2"
mkdir -p "$LOCKDIR" 2>/dev/null
case "$K" in
  *hd_*|*HEAD*|*/qwen_compute/*|*QC-*|*/sle_*|*/slw_*|*/cb[nxfk]_*|*/coll_*|*/su_*|*qfd_qc*|*/crh_*) IS_HQ=1 ;;
  *) IS_HQ=0 ;;
esac
if [ "$IS_HQ" = 1 ]; then HQ_MARK="$LOCKDIR/hq-waiting.$$"; : > "$HQ_MARK"; trap 'rm -f "$HQ_MARK"' EXIT; fi
hq_waiting() { local f p; for f in "$LOCKDIR"/hq-waiting.*; do [ -e "$f" ] || continue; p=${f##*.}; if kill -0 "$p" 2>/dev/null; then return 0; fi; rm -f "$f"; done; return 1; }
kit_free_gb() { df -BG --output=avail "$K" 2>/dev/null | tail -1 | tr -dc 0-9; }
ot_s2_take() { # 0 = a host slot is held on fd 9 and the host has the memory now AND the kit's filesystem has the room; HOW says which rule let it start
  local j w n k extra=0
  if [ "$IS_HQ" = 0 ] && hq_waiting; then extra=${OT_STAGE2_LOW_EXTRA_GB:-200}; fi
  j=$(ot-heavy-reconcile --free 2>/dev/null) || return 1
  w=$(python3 -I -c 'import json,sys
j=json.loads(sys.argv[1])
if float(j.get("avail_gb") or 0) < float(sys.argv[2]) + float(sys.argv[3]) + float(sys.argv[4]): sys.exit(1)
print(int(j.get("waiting") or 0))' "$j" "$MEM" "${OT_STAGE2_SLOT_HEADROOM_GB:-64}" "$extra" 2>/dev/null) || return 1
  n=${OT_STAGE2_MAX_PER_HOST:-64}      # 12-09 COORD R33 (admission = memory only, OWNER 12-03): no per-host count limit by default; MemAvailable >= MEM + headroom is the gate
  if [ "$w" != 0 ] && [ "${OT_STAGE2_SLOT:-1}" = 0 ]; then return 1; fi      # (the old one-slot clamp while stage 1 waits is gone: memory decides)
  mkdir -p "$LOCKDIR" 2>/dev/null
  for k in $(seq 0 $((n - 1))); do
    exec 9>"$LOCKDIR/slot.$k.lock" || continue
    if flock -n 9; then
      # DISK AT THE SLOT 12-22 (COORD, reviewer: s2close folders reach 71 GB (leaf t2) and 48 GB (col_h10)): a kit that has its slot and its memory still needs the room; too little free
      # space = release the slot and keep waiting (no start, no drop; the give-up below is only for a filesystem that is nearly full)
      fr=$(kit_free_gb)
      if [ -n "$fr" ] && [ "$fr" -lt "${OT_STAGE2_DISK_FREE_GB:-80}" ]; then
        exec 9>&-
        DISK_WAIT="$fr GB free on the kit's filesystem < ${OT_STAGE2_DISK_FREE_GB:-80} GB needed to start"
        return 1
      fi
      [ "$IS_HQ" = 1 ] && rm -f "$HQ_MARK"
      HOW="slot $k of this host"; [ "$w" = 0 ] || HOW="the reserved stage-2 slot of this host (stage 1 has $w memory waiter(s))"
      return 0
    fi
    exec 9>&-
  done
  return 1
}
t0=$(date +%s); last=0; HOW=; DISK_WAIT=
until ot_s2_take; do
  ot_s2_needed
  now=$(date +%s)
  if [ $((now - last)) -ge 1800 ]; then echo "STAGE2-QUEUE $(date -u +%FT%TZ) $N waits (no free stage-2 slot or less than $MEM + ${OT_STAGE2_SLOT_HEADROOM_GB:-64} GB really available), waited $(( (now - t0) / 60 )) min${DISK_WAIT:+; STAGE2-QUEUE-DISK-WAIT: slot and memory ok but $DISK_WAIT}"; last=$now; fi
  # DISK GUARD 12-22 (COORD): free space, not a percentage (a 99 %-full 3 TB disk has hundreds of GB free; the 85 % rule dropped every waiting kit on six of seven hosts).
  # A kit STARTS only with OT_STAGE2_DISK_FREE_GB (80) GB free (the s2close folders measured 71 GB and 48 GB; a plain sign-off needs 2-4 GB but stage 2 is the closing run) and is
  # given up only on a nearly full filesystem, below OT_STAGE2_DISK_GIVEUP_GB (20) GB free; the line is named so the log search finds it.
  free=$(kit_free_gb)
  if [ -n "$free" ] && [ "$free" -lt "${OT_STAGE2_DISK_GIVEUP_GB:-20}" ]; then
    echo "STAGE2-QUEUE-DISK-FREE $N gives the kit up: ${free} GB free on the kit's filesystem (< ${OT_STAGE2_DISK_GIVEUP_GB:-20} GB), stage 2 not run"
    # the loss must be visible: a kit given up leaves a row in the host ledger (rc 4, GIVEN-UP-DISK, free GB, floor GB) like every other run
    [ -n "${HOME:-}" ] && mkdir -p "$HOME/.local/state/ot-stage2" 2>/dev/null && printf '%s\t%s\t%s\t%s\tGIVEN-UP-DISK\tfree_gb=%s\tfloor_gb=%s\n' "$(date -u +%FT%TZ)" 4 "$N" "$K" "$free" "${OT_STAGE2_DISK_GIVEUP_GB:-20}" >> "$HOME/.local/state/ot-stage2/results.tsv" 2>/dev/null
    exit 4
  fi
  sleep "$POLL"
done
ot_s2_needed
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

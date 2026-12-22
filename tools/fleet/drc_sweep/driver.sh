#!/bin/bash
# SIGNED-DRC-SWEEP2 driver (repo copy, SIGN-QC-HEAD-R2 12-18, COORD R83) of ~/sweep2/driver.sh merged with its lane variants
# (driver_sqh2.sh, driver_sqh2_retry.sh, driver3.sh).
#   driver.sh HOST TODO.tsv ["LADDER GB ..."]      todo rows: unit <TAB> sha256 [<TAB> ...]
# results.tsv columns: unit sha status real markers iso_time attempt mem final peak host
#
#   * DONE is keyed by UNIT AND SHA (sweep_done.sh).  It was keyed by unit alone, so a repaired database (new sha) of an
#     already-measured unit was never measured (w2104 / w457 / w517 / qfd_dv_s5_ctl_repair4_leaf, COORD R83 P1).
#   * RETRY=1 (the retry variant): only an OK row is done; a database whose ladder failed is tried again, at most
#     MAX_LADDERS (3) ladders per unit+sha, then GIVEN-UP (one results row, status GIVEN-UP) so the loop ends.  A failed
#     ladder also sets the staged copy aside (STAGED.ok -> STAGED.failed-retry).
#   * CLAIM (driver3's guard): before a ladder the driver claims HOST:$B/<unit>/claim.<sha> with mkdir (atomic) and writes
#     owner = "<driver host> <pid> <epoch>" into it.  One claim per unit+sha whatever the mode, so a final-mode and a
#     retry-mode driver never run the same database at once.  A held claim keeps the unit LEFT (the loop waits; it never
#     reports success while claimed units remain); a claim older than CLAIM_TTL_S (28800 s > the 6 h step timeout), or one
#     whose owner pid is dead on this driver host, is stale and taken over; a mkdir that fails for any other reason (ssh
#     drop, full disk) is logged as an ERROR and the unit stays LEFT.  The driver frees each claim after its ladder and all
#     of its own claims on exit (trap).  REVERSE=1 reads the todo bottom-up (tac), so two drivers start at opposite ends.
#     Takeover is atomic (a <claim>.takeover mkdir lock + compare-and-swap of the owner file); unclaim removes a claim only
#     while its owner file still names this driver.  A live owner refreshes its epoch on every admission poll and before
#     every rung, and a same-host owner is judged by pid liveness FIRST (a live same-host owner is never stolen, whatever
#     the age).  Known limits:
#       - liveness uses /proc/<pid>: another user's live pid counts as ALIVE (kill -0 would say EPERM = "dead");
#       - the age of a cross-host claim is driver-host clock minus owner-host clock: clock skew shifts the steal time;
#       - SIGTERM frees this driver's claims, but a measurement already started on HOST (ot-run) keeps running; a takeover
#         then starts a second one: stop the remote unit with ot-heavy-stop before re-running;
#       - the host id is "<hostname -s>-<machine-id prefix>" (SWEEP_HOST_ID overrides): the short name alone is the generic
#         "ubuntu" on some machines, and two driver machines must never look like the same host to the /proc check;
#       - a cross-host owner's refresh is check-then-write (owner_is_me, then mv), not under the .takeover lock: in a narrow
#         window a slow owner's refresh can overwrite a taker's fresh owner (cross-host only, low);
#       - the 600 s expiry of a crashed .takeover lock compares the remote mtime with the driver clock (skew applies);
#       - a claim dir with no owner file (driver died between mkdir and the write) carries the placeholder owner "? ?" and
#         is taken over once its mtime is older than CLAIM_TTL_S: such a unit is blocked for up to CLAIM_TTL_S (8 h), bounded;
#       - row() waits at most ROW_LOCK_WAIT_S (60 s) per try for RESULTS.lock, sleeps ROW_RETRY_SLEEP_S (5 s) after any
#         failed try (never spins), and after ROW_LOCK_TRIES (20, about 20 min with a hung lock holder) writes the row to
#         RESULTS.pending.<host>.<pid>.<ns>.<rand> (one complete file per row, renamed into place) with an ERROR; every pass merges spill files back, and the done check reads the
#         spill files too, so a spilled result is neither lost nor re-measured.  Non-positive / non-numeric values fall back to the defaults with a WARN;
#       - do not share one staging root between hosts over NFS unless it is mounted actimeo=0 (attribute caching breaks
#         mkdir atomicity as seen by another client).
#   * MISMATCH-GIVEN-UP is permanent for that unit+sha: a later correct restage with the SAME sha is never measured.  To
#     clear it, remove the row with the guarded writer:  sweep_clear.sh RESULTS UNIT SHA MISMATCH-GIVEN-UP  (flock, .bak,
#     exact-row match, content check).
#   * SHA-MISMATCH (the staged copy is not the todo sha, e.g. a stager still copying) does not consume the ladder budget:
#     only OK / FAILED-* ladder rows count toward MAX_LADDERS; mismatches are bounded separately (MISMATCH_MAX 30 passes,
#     then one MISMATCH-GIVEN-UP row).
#   * MINFREE is WARN-ONLY (owner 12-13: memory is the only admission limit): below MINFREE GB free the driver logs a
#     warning and goes on; only below the hard floor HARDFLOOR (20 GB) does it wait, so a sweep never fills a disk.
#     A non-numeric MINFREE / HARDFLOOR falls back to the defaults (500 / 20) with a warning.
#   * OT_DRC_TRUTH_TIMEOUT (seconds per drc_truth container step) is passed to every run, default 21600 here (drc_truth's
#     own default is 5400) ON EVERY HOST.  Why: on a saturated host (epyc13 12-18, load 167/96) the OpenROAD DRC step ran
#     past 5400 s and every row ended FAILED-rc1 with subprocess.TimeoutExpired (PEAK_RSS_MB 53 = the wrapper, not
#     memory).  Cost: a hung step holds its memory reservation up to 6 h before it is killed; lower it per host through
#     the environment where hosts are idle.
# Test seams (environment): SWEEP_B (staging root on HOST), SWEEP_R (results), SWEEP_LOG (driver log), SWEEP_PEAK
# (peak.py), SWEEP_T (drc_truth.py), OTRUN_REMOTE (ot-run on HOST), SWEEP_POLL (seconds between passes).
set -u
H=${1:-epyc9}; TODOF=${2:-$HOME/sweep2/todo.tsv}; LADDER=${3:-"64 110 140"}; HOURLY=${HOURLY:-1}
B=${SWEEP_B:-/srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2}; R=${SWEEP_R:-$HOME/sweep2/results.tsv}
LOG=${SWEEP_LOG:-$HOME/sweep2/driver.log}; PEAK=${SWEEP_PEAK:-$HOME/sweep2/peak.py}
T=${SWEEP_T:-/srv/opentallas-scratch2/claude/rt/current/tools/die_plan/drc_truth.py}
OTRUN_REMOTE=${OTRUN_REMOTE:-'~/.local/bin/ot-run'}; POLL=${SWEEP_POLL:-120}
RETRY=${RETRY:-0}; MAX_LADDERS=${MAX_LADDERS:-3}; REVERSE=${REVERSE:-0}; MISMATCH_MAX=${MISMATCH_MAX:-30}; CLAIM_TTL_S=${CLAIM_TTL_S:-28800}; ROW_LOCK_WAIT_S=${ROW_LOCK_WAIT_S:-60}; ROW_LOCK_TRIES=${ROW_LOCK_TRIES:-20}; ROW_RETRY_SLEEP_S=${ROW_RETRY_SLEEP_S:-5}
ME_HOST=${SWEEP_HOST_ID:-$(hostname -s)-$(head -c 8 /etc/machine-id 2>/dev/null || hostname -f)}; MINE=()
DONE="$(cd "$(dirname "$0")" && pwd)/sweep_done.sh"; DRC_TO=${OT_DRC_TRUTH_TIMEOUT:-21600}
MODE=final; [ "$RETRY" = 1 ] && MODE=ok
ROSTER=$HOME/sweep2/roster.tsv
log(){ echo "$(date -Is) $H $*" >> "$LOG"; }
# TOOLFIX 12-21 (REVIEW-R99 Y127): the RETRY driver's default output used to be the master results.tsv, and a lane's retry appended four rows to it by default.  A retry (RETRY=1) now refuses the
# master path unless SWEEP_ALLOW_MASTER=1 names it; the normal sweep keeps its own master.  Point a retry at its own file with SWEEP_R=<file>.
MASTER=$HOME/sweep2/results.tsv
case "$RETRY" in 0|1) ;; *) echo "driver.sh: RETRY='$RETRY' is not 0 or 1 (a retry written as yes/true/01 used to run as a normal sweep and append to the master); refused." >&2; exit 3;; esac
if [ "$RETRY" = 1 ] && [ "${SWEEP_ALLOW_MASTER:-0}" != 1 ] && { [ "$R" -ef "$MASTER" ] || [ "$(realpath -m "$R")" = "$(realpath -m "$MASTER")" ]; }; then
  echo "driver.sh: RETRY=1 would append to the MASTER results file $MASTER; refused. Give the retry its own file (SWEEP_R=<file>) or name the master on purpose (SWEEP_ALLOW_MASTER=1)." >&2
  log "REFUSED RETRY=1 with the master results file $R (set SWEEP_R, or SWEEP_ALLOW_MASTER=1)"
  exit 3
fi
touch "$R"
num(){ case "$1" in ''|*[!0-9]*) return 1;; esac; return 0; }
MINFREE=${MINFREE:-500}; HARDFLOOR=${HARDFLOOR:-20}
num "$MINFREE" || { log "WARN MINFREE '$MINFREE' is not a number: using 500"; MINFREE=500; }
num "$HARDFLOOR" || { log "WARN HARDFLOOR '$HARDFLOOR' is not a number: using 20"; HARDFLOOR=20; }
pos(){ num "$1" && [ "$1" -gt 0 ]; }
pos "$ROW_LOCK_WAIT_S" || { log "WARN ROW_LOCK_WAIT_S '$ROW_LOCK_WAIT_S' is not a positive integer: using 60"; ROW_LOCK_WAIT_S=60; }
pos "$ROW_LOCK_TRIES" || { log "WARN ROW_LOCK_TRIES '$ROW_LOCK_TRIES' is not a positive integer: using 20"; ROW_LOCK_TRIES=20; }
pos "$ROW_RETRY_SLEEP_S" || { log "WARN ROW_RETRY_SLEEP_S '$ROW_RETRY_SLEEP_S' is not a positive integer: using 5"; ROW_RETRY_SLEEP_S=5; }
# disk: unreadable -> retry 5x/20s, then ALERT and go on; below MINFREE -> WARN and go on; below HARDFLOOR -> wait
free_gb(){ local i v; for i in 1 2 3 4 5; do v=$(ssh -n -o ConnectTimeout=20 "$H" "df -BG --output=avail '$B' | tail -1" 2>/dev/null | tr -dc 0-9); [ -n "$v" ] && { echo "$v"; return 0; }; sleep 20; done; return 1; }
guard(){ local g; while :; do
    g=$(free_gb) || { log "ALERT disk-free unreadable on $H after 5 tries; continuing"; return 0; }
    [ "$g" -lt "$HARDFLOOR" ] && { log "disk $g GB < hard floor $HARDFLOOR on $H; waiting"; sleep 600; continue; }
    [ "$g" -lt "$MINFREE" ] && log "WARN disk $g GB < $MINFREE on $H (warn only: memory is the only admission limit)"
    return 0; done; }
admits(){ ot-run --status 2>&1 | tr '|' '\n' | sed -n "s/^ *$H admits \([0-9]*\) GB.*/\1/p" | head -1; }
row(){ # append under RESULTS.lock (the lock sweep_clear.sh holds).  Each try waits at most ROW_LOCK_WAIT_S for the lock; ANY
  # failed try (lock busy, lock file unopenable, write error) is logged and followed by ROW_RETRY_SLEEP_S of sleep, so a
  # driver never spins; after ROW_LOCK_TRIES failed tries the row goes to the spill file $R.pending.<host>.<pid> with a loud
  # ERROR (the result is not lost) and the driver continues.  merge_pending() appends spill files at the start of every pass.
  local i=0 line; line=$(printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s" "$@")
  while [ "$i" -lt "$ROW_LOCK_TRIES" ]; do
    ( flock -w "$ROW_LOCK_WAIT_S" 9 || exit 75; ensure_nl "$R" && printf '%s\n' "$line" >> "$R" ) 9>>"$R.lock" 2>/dev/null && return 0
    i=$((i+1)); log "WARN results append of $1 $2 $3 failed (try $i/$ROW_LOCK_TRIES: lock $R.lock busy > ${ROW_LOCK_WAIT_S} s or unusable); sleeping ${ROW_RETRY_SLEEP_S} s"
    sleep "$ROW_RETRY_SLEEP_S"
  done
  # one spill FILE per row, written to a temp name and renamed complete: a concurrent merge (cat + rm of a whole file) can
  # never see a half-written row or drop a row appended after its cat
  local spill="$R.pending.$ME_HOST.$$.$(date +%s%N).$RANDOM" tmp
  if tmp=$(mktemp "$R.spilltmp.XXXXXX" 2>/dev/null) && printf '%s\n' "$line" > "$tmp" 2>/dev/null && mv "$tmp" "$spill" 2>/dev/null; then
    log "ERROR results append of $1 $2 $3 failed $ROW_LOCK_TRIES times: row SPILLED to $spill (merged into $R by a later pass; the done check reads it meanwhile)"
  else
    [ -n "${tmp:-}" ] && rm -f "$tmp"
    log "CRITICAL results append AND spill of $1 $2 $3 failed (disk full?): ROW KEPT ONLY IN THIS LOG: $line"
  fi
}
ensure_nl(){ # a file whose last byte is not a newline ends in a row cut mid-write (ENOSPC, a killed driver): that fragment is MOVED
  # to $1.fragments (with the time) and the file is truncated back to its last newline, so a cut row is never read as a row
  # (a 4-column 'u sha OK 12' fragment would otherwise count as an OK row) and the next row never glues onto it
  [ -s "$1" ] || return 0; [ -z "$(tail -c1 "$1")" ] && return 0
  python3 -I - "$1" <<'PY'
import os, sys, time
p = sys.argv[1]
with open(p, "rb+") as f:
    data = f.read()
    cut = data.rfind(b"\n") + 1
    frag = data[cut:]
    with open(p + ".fragments", "ab") as g:
        g.write(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()).encode() + b"\t" + frag.replace(b"\t", b"\\t") + b"\n")
    f.truncate(cut)
PY
}
is_done(){ # unit sha: a finished row in RESULTS or in a not-yet-merged spill file of it
  local f; bash "$DONE" "$R" "$1" "$2" "$MODE" && return 0
  for f in "$R".pending.*; do [ -f "$f" ] && bash "$DONE" "$f" "$1" "$2" "$MODE" && return 0; done; return 1; }
merge_pending(){ # append spill files into RESULTS under the lock (one try, no wait loop); a file is removed only after its rows landed
  local f
  for f in "$R".pending.*; do
    [ -f "$f" ] || continue
    ( flock -w "$ROW_LOCK_WAIT_S" 9 || exit 75; ensure_nl "$R" && cat "$f" >> "$R" && rm -f "$f" ) 9>>"$R.lock" 2>/dev/null \
      && log "merged spilled rows of $f into $R" || log "WARN could not merge $f yet"
  done
}
attempt(){ # unit sha mem  -> prints status;real;markers;peak
  local u=$1 sha=$2 mem=$3 d="$B/$1" a
  ssh -n "$H" "mkdir -p '$d/work'"; scp -q "$PEAK" "$H:$d/peak.py"
  while :; do refresh_claim "$u" "$sha"; a=$(admits); [ -n "$a" ] && [ "$a" -ge "$mem" ] && break; log "$u waiting admission: $H admits '${a:-?}' GB, need $mem"; sleep "$POLL"; done
  ssh -n "$H" "cd '$d' && $OTRUN_REMOTE --die --mem $mem --threads 8 --hosts $H --dir '$d' -- env OT_DRC_TRUTH_TIMEOUT=$DRC_TO python3 -I '$d/peak.py' python3 -I '$T' --odb '$d/6_final.odb' --threads 8 --mem $((mem*3/4)) --work '$d/work' --out '$d/result.json' > '$d/run.log' 2>&1; echo \$? > '$d/rc'"
  local line rc mk rl pk
  line=$(ssh -n "$H" "grep -E 'DRC_TRUTH' '$d/run.log' | tail -1"); rc=$(ssh -n "$H" "cat '$d/rc'")
  mk=$(echo "$line" | sed -n 's/.*markers \([0-9]*\).*/\1/p'); rl=$(echo "$line" | sed -n 's/.*real \([0-9]*\).*/\1/p')
  pk=$(ssh -n "$H" "grep -h PEAK_RSS_MB '$d/run.log' | tail -1 | awk '{print \$2}'")
  if [ -n "$rl" ]; then echo "OK;$rl;$mk;$pk"; else echo "FAILED-rc$rc;;;$pk"; fi
}
hourly(){ # per die summary post (unchanged from ~/sweep2/driver.sh)
  python3 - <<'P' > ~/sweep2/hourly.txt
import collections
die={l.split('\t')[1]:l.split('\t')[0] for l in open('/home/ubuntu/sweep2/roster.tsv')}
todo=collections.Counter(); fin={}
for l in open('/home/ubuntu/sweep2/roster.tsv'):
    f=l.rstrip('\n').split('\t')
    if f[6]=='TODO': todo[f[0]]+=1
for l in open('/home/ubuntu/sweep2/results.tsv'):
    f=l.rstrip('\n').split('\t')
    if len(f)<9: continue
    if f[2]=='OK' or f[8]=='final': fin[f[0]]=f
newest=max([f[5] for f in fin.values()],default='none')
out=[]
for d in ('HEAD','QC'):
    rs=[f for u,f in fin.items() if die.get(u)==d]
    z=sum(1 for f in rs if f[2]=='OK' and f[3]=='0'); p=[f[0] for f in rs if f[2]=='OK' and f[3]!='0']; fl=sum(1 for f in rs if f[2]!='OK')
    out.append(f"{d}: to-run {todo[d]}, done {len(rs)}, real 0 {z}, real>0 {len(p)} {p}, failed {fl}")
print("HOURLY; newest result row "+newest+"; "+"; ".join(out))
P
  ssh -n -T intel2 "~/coord/bin/post.sh SIGNED-DRC-SWEEP2 \"STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] $(tr '"' "'" < ~/sweep2/hourly.txt)\"" >/dev/null 2>&1 </dev/null
}
claim_path(){ echo "$B/$1/claim.$2"; }
claim(){ # unit sha -> prints CLAIMED | HELD <owner> <age_s> | ERR
  local c; c=$(claim_path "$1" "$2"); local now; now=$(date +%s)
  ssh -n "$H" "if mkdir '$c' 2>/dev/null; then echo '$ME_HOST $$ $now' > '$c/owner' && echo CLAIMED || echo ERR;
    elif [ -d '$c' ]; then o=\$(cat '$c/owner' 2>/dev/null); t=\$(echo \"\$o\" | awk '{print \$3}'); [ -n \"\$t\" ] || t=\$(stat -c %Y '$c');
      echo \"HELD \${o:-? ? \$t} \$(( $now - t ))\"
    else echo ERR; fi" 2>/dev/null || echo ERR
}
# take over a stale claim ATOMICALLY: one driver wins mkdir <claim>.takeover; the winner re-reads the owner and replaces it
# only if it is still the stale owner it saw (compare-and-swap through mv of a temp file); a crashed takeover lock older
# than 600 s is removed.  Two drivers racing on one stale claim: exactly one owns it afterwards.
takeover(){ # unit sha expected_owner -> CLAIMED | HELD
  local c; c=$(claim_path "$1" "$2"); local now; now=$(date +%s)
  ssh -n "$H" "if mkdir '$c.takeover' 2>/dev/null; then
      o=\$(cat '$c/owner' 2>/dev/null)
      if [ \"\$o\" = '$3' ] || { [ -z \"\$o\" ] && [ '${3%% *}' = '?' ]; }; then echo '$ME_HOST $$ $now' > '$c/owner.$$' && mv '$c/owner.$$' '$c/owner' && echo CLAIMED || echo HELD; else echo HELD; fi
      rmdir '$c.takeover'
    else [ -d '$c.takeover' ] && [ \$(( $now - \$(stat -c %Y '$c.takeover') )) -gt 600 ] && rmdir '$c.takeover'; echo HELD; fi" 2>/dev/null || echo HELD
}
owner_is_me(){ echo "[ \"\$(awk '{print \$1\" \"\$2}' '$1/owner' 2>/dev/null)\" = '$ME_HOST $$' ]"; }
unclaim(){ # only if the owner file still names this driver (a claim taken over by another driver is left alone)
  local c; c=$(claim_path "$1" "$2"); ssh -n "$H" "$(owner_is_me "$c") && rm -rf '$c'" 2>/dev/null; }
refresh_claim(){ # keep a live owner's claim young: rewrite the epoch (only our own claim)
  local c; c=$(claim_path "$1" "$2"); ssh -n "$H" ": refresh; $(owner_is_me "$c") && echo '$ME_HOST $$ $(date +%s)' > '$c/owner.$$' && mv '$c/owner.$$' '$c/owner'" 2>/dev/null; }
release_mine(){ local x; for x in "${MINE[@]}"; do [ -n "$x" ] && unclaim ${x%% *} ${x##* }; done; }
trap release_mine EXIT
trap 'exit 143' TERM INT
alive_here(){ [ -n "$1" ] && [ -d "/proc/$1" ]; }    # /proc, not kill -0: another user's live pid (EPERM) is ALIVE
take_claim(){ # unit sha -> 0 when this driver now owns the claim
  local r o_host o_pid o_t age; r=$(claim "$1" "$2")
  case "$r" in
    CLAIMED) MINE+=("$1 $2"); return 0;;
    HELD*) read -r _ o_host o_pid o_t age <<<"$r"
           if [ "$o_host" = "$ME_HOST" ]; then          # same host: pid liveness decides, age never steals from a live owner
             if alive_here "$o_pid"; then log "$1 $2 claimed by live driver $o_host:$o_pid: waiting"; return 1; fi
             log "$1 $2 claim of dead driver $o_host:$o_pid: taking over"
           elif [ "${age:-0}" -gt "$CLAIM_TTL_S" ]; then
             log "$1 $2 stale claim ($o_host:$o_pid, ${age} s > $CLAIM_TTL_S s, no refresh): taking over"
           else log "$1 $2 claimed by another driver ($o_host:$o_pid): waiting"; return 1; fi
           [ "$(takeover "$1" "$2" "$o_host $o_pid $o_t")" = CLAIMED ] && { MINE+=("$1 $2"); return 0; }
           log "$1 $2 takeover lost to another driver: waiting"; return 1;;
    *) log "ERROR claim of $1 $2 on $H failed (ssh / disk): retry later"; return 1;;
  esac
}
todo(){ if [ "$REVERSE" = 1 ]; then tac "$TODOF"; else cat "$TODOF"; fi; }
last=0
while :; do
  merge_pending
  left=0
  staged=$(ssh -n -o ConnectTimeout=30 "$H" "ls '$B'/*/STAGED.ok '$B'/*/STAGED.failed-retry 2>/dev/null")
  while IFS=$'\t' read -r u sha _; do
    [ -n "$u" ] && [ -n "$sha" ] || continue
    is_done "$u" "$sha" && continue
    if [ "$RETRY" = 1 ]; then          # bounded retry: MAX_LADDERS final rows on this unit+sha -> GIVEN-UP, done
      n=$(awk -F'\t' -v u="$u" -v s="$sha" '$1==u && $2==s && $9=="final" && ($3=="OK" || $3 ~ /^FAILED/)' "$R" | wc -l)
      if [ "$n" -ge "$MAX_LADDERS" ]; then
        row "$u" "$sha" GIVEN-UP "" "" "$(date -Is)" "$n" "" final "" "$H"; log "$u $sha GIVEN-UP after $n ladders"; continue
      fi
    fi
    [ "$HOURLY" = 1 ] && [ $(( $(date +%s) - last )) -ge 3600 ] && { hourly; last=$(date +%s); }
    if ! grep -q "/$u/STAGED.ok" <<<"$staged"; then
      # set aside after a failed ladder: nothing to wait for in this run (re-staging starts the next ladder)
      grep -q "/$u/STAGED.failed-retry" <<<"$staged" || left=1      # not staged yet: wait for the stager
      continue
    fi
    left=1
    take_claim "$u" "$sha" || continue
    # under the claim: another driver may have finished this database since the pass began (its STAGED.ok is gone)
    if is_done "$u" "$sha"; then unclaim "$u" "$sha"; MINE=("${MINE[@]/"$u $sha"/}"); continue; fi
    got=$(ssh -n "$H" "sha256sum '$B/$u/6_final.odb' | cut -c1-64")
    if [ "$got" != "$sha" ]; then    # not a ladder: bounded on its own
      m=$(awk -F'\t' -v u="$u" -v s="$sha" '$1==u && $2==s && $3=="SHA-MISMATCH"' "$R" | wc -l)
      if [ "$m" -ge "$MISMATCH_MAX" ]; then row "$u" "$sha" MISMATCH-GIVEN-UP "" "" "$(date -Is)" "$m" "" final "" "$H"; log "$u $sha MISMATCH-GIVEN-UP after $m passes"
      else row "$u" "$sha" SHA-MISMATCH "" "" "$(date -Is)" 0 "" "" "" "$H"; fi
      unclaim "$u" "$sha"; MINE=("${MINE[@]/"$u $sha"/}"); continue
    fi
    guard
    n=0; set -- $LADDER; lastmem=${!#}; st=""
    for mem in $LADDER; do
      n=$((n+1)); refresh_claim "$u" "$sha"; r=$(attempt "$u" "$sha" "$mem"); IFS=';' read -r st rl mk pk <<<"$r"
      fin=""; { [ "$st" = OK ] || [ "$mem" = "$lastmem" ]; } && fin=final
      row "$u" "$sha" "$st" "$rl" "$mk" "$(date -Is)" "$n" "$mem" "$fin" "$pk" "$H"
      [ "$st" = OK ] && break
    done
    if [ "$st" = OK ]; then ssh -n "$H" "rm -f '$B/$u/6_final.odb' '$B/$u/STAGED.ok'"
    elif [ "$RETRY" = 1 ]; then ssh -n "$H" "mv '$B/$u/STAGED.ok' '$B/$u/STAGED.failed-retry'"   # retry: set aside
    fi
    unclaim "$u" "$sha"; MINE=("${MINE[@]/"$u $sha"/}")    # ladder over: free the claim (a re-staged copy can be claimed again)
  done < <(todo)
  [ "$left" = 0 ] && break
  sleep "$POLL"
done
[ "$HOURLY" = 1 ] && hourly; log "all units have final rows"

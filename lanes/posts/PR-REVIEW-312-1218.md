# PR-REVIEW-312-1218: drc_sweep drivers, skip keyed by unit+sha

Head reviewed: 197c3f2da30ad9d31c95d81ffd0eb0a6c4c55e6d ("drc_sweep: repo copy of the SIGNED-DRC-SWEEP2 driver; skip keyed by unit+sha, drc_truth timeout raised"). Files: tools/fleet/drc_sweep/{driver.sh,sweep_done.sh,test_sweep_done.py}. Read-only: git archive of that path only, synthetic fixtures, no real sweep run, no hub writes.

VERDICT on 197c3f2: REQUEST-CHANGES (small; the core fix is correct and can merge once items 1-4 are done or explicitly waived by the owner).

## Answers

(1) sweep_done.sh semantics. Exact awk string compare on $1==unit, $2==sha (full 64 hex, case-sensitive), then $3=="OK", or (mode final and $9=="final"). Checked on fixtures: prefix sha arg -> not done; uppercase sha -> not done; CRLF after the sha column -> not done (safe direction); OK row with <9 columns -> done (OK needs no col 9); empty sha column row vs real sha -> not done; non-final FAILED -> not done; FAILED+final -> done in final mode, not in ok mode; SHA-MISMATCH+final -> done in final mode (counts as "finished"), not in ok mode; multiple rows per unit -> any matching row wins. 8-column old-format FAILED rows are not "final" so they are re-measured once, then bounded by the new rows. So it cannot skip a unit never measured on THIS sha, except the one by-design case: a FAILED/SHA-MISMATCH final row on the same sha (final mode only). Edge: an empty sha argument matches an empty-sha row (empty-vs-empty exit 0); the driver cannot produce an empty-sha row, but the script is not guarded. Re-measure loops: final mode is bounded (last ladder rung writes final). RETRY=1 is NOT bounded in the driver loop, see finding 1/2. DIED rows: this driver never writes one; any status other than OK counts only via col 9.

(2) driver.sh.
- Quoting: $u, $sha, $R, $B, $d, $H are unquoted everywhere, including into ssh remote command strings and the `bash "$DONE" $R $u $sha ...` line. Unit names come from todo.tsv (tab-split, so no tabs, but spaces, `;`, `$()` would be executed remotely). Trusted-input assumption only; same as the original. A todo row with a missing sha makes the unquoted empty arg vanish and shifts args (mode becomes the sha slot): result is "not done", harmless but then the SHA-MISMATCH row is appended with an empty sha every pass.
- set -e/pipefail: neither set (driver is a long-lived loop; arguably right). sweep_done.sh has `set -u` only.
- flock: none. The results append is one printf with O_APPEND of a line well under PIPE_BUF, atomic on a local fs; hub file concurrent drivers rely on that. Nothing prevents two drivers (or driver + driver3) launching the same unit on different hosts, see (3).
- MINFREE: `guard` is a pre-launch WAIT, not a warning: below the floor it logs and sleeps 600 s in a loop until space returns (default 500 GB; if the df read fails 5x it logs ALERT and goes on). It is a non-memory gate, in tension with the memory-only admission rule (admission-memory-only 12-03). It was in the original driver, so not new, but the PR now makes the floor env-tunable without noting this; the owner should decide. A non-numeric MINFREE makes `[ -ge ]` error and the guard loops forever.
- Timeout: OT_DRC_TRUTH_TIMEOUT is read by drc_truth.py:318 (TIMEOUT_S, default 5400), applied per docker container step via subprocess timeout. `env VAR=... python3` passes it through ot-run to the process. --memory is independent (timeout is wall time; docker memory is set elsewhere), so no interplay beyond a longer run holding its admitted memory for up to 6 h per step. The 21600 default now applies to every host, including idle ones where a hang is also held 6 h; the header says "raise per host" but the default itself is raised. Also the retry variant did NOT have the env before; now it does (good).
- Process stopping calls: none. grep for kill/pkill/killall: zero hits. Mutating remote calls: `rm -f $B/$u/6_final.odb $B/$u/STAGED.ok` (after OK) and `mv STAGED.ok STAGED.failed-retry` (RETRY=1, failed ladder). `sleep` only.

(3) Merge fidelity. Diffed local ~/sweep2 driver.sh, driver_sqh2.sh, driver_sqh2_retry.sh against the PR driver.sh. Retained: MINFREE env, timeout env (sqh2), retry mv (retry), sha-keyed skip (sqh2). Behaviour changes: (a) retry variant's skip was unit-only OK; PR makes it unit+sha OK, so an old-sha OK no longer suppresses a retry (intended, but undocumented). (b) retry variant lacked the timeout env; PR adds it. (c) Third lane variant ~/sweep2/driver3.sh is not merged and its two behaviours are dropped: the "already started" guard (`ls $B/*/run.log` then skip units with a run.log, which stops two drivers launching the same unit) and reversed todo order (`tac`, so two drivers meet in the middle). driver3 also logs to driver3.$1.log. Whoever runs several drivers on one todo.tsv loses duplicate-launch protection when switching to the PR driver. driver2.sh not examined for merge claims.

(4) Verification. pytest is absent on this host; ran the 8 test functions through a plain runner on the extracted head: 8 passed. `bash -n driver.sh` OK. shellcheck -S warning: no errors; warnings SC2155 (x4), SC2046, SC2088, unused LOGF/ROSTER/i (LOGF uses $1 not $H, dead). Mutants (9 own): M1 drop sha condition: killed. M2 prefix(8) sha compare: SURVIVED (test shas differ in the first 8 chars; no prefix-collision test). M3 FAILED counted as done: killed (2 tests). M4 empty sha row counted as done: SURVIVED. M5 timeout default back to 5400: killed (text pin). M6 final/ok collapsed to always-done: killed. M7 retry guard dropped so mv runs in non-retry mode: SURVIVED. M8 driver ignores RETRY (always final mode): SURVIVED. M9 retry mv removed: SURVIVED. So 5 killed / 4 survived. The driver test is a source-text regex; nothing exercises RETRY wiring or the mv.

(5) Result format. Printf of the 11-column row is byte-identical to the original driver (unit sha status real markers iso_time attempt mem final peak host). tools/autopilot/tally_marks.py:_sweep_rows reads columns 1,2,3,4 and later (full 64-hex sha, status OK, real digits); unchanged and compatible. Note: hourly() in the driver still keys `fin` by unit (last row wins), so its per-die done/failed counts mix shas of one unit; summary only, not tally.

## Findings (numbered)

1. RETRY=1 driver never terminates and appends forever: a unit whose ladder failed is moved to STAGED.failed-retry, but it stays "not done" in ok mode, so `left=1` every pass and the outer loop sleeps 120 s forever; the "all units final" line is never reached. Also in ok mode a SHA-MISMATCH row (written with final, which ok mode ignores) is re-appended every 120 s pass, growing results.tsv unboundedly. Fix: in ok mode count STAGED.failed-retry / SHA-MISMATCH units as not-left, or skip the append when a mismatch row for unit+sha already exists.
2. Tests do not pin RETRY wiring (M7, M8, M9 survive) nor prefix/empty-sha matching (M2, M4). Add: prefix and empty-sha fixtures; a dry-run of the driver call with RETRY=1 via a stub ssh asserting `ok` is passed and mv is issued only for RETRY=1.
3. Document or restore driver3's run.log "already started" guard before the sweep owner deploys this as the shared driver; otherwise concurrent drivers can double-launch a unit.
4. MINFREE is a launch-blocking disk wait (non-memory gate). State it in the header and let the owner confirm; guard non-numeric MINFREE.
5. Minor: 21600 s default for every host (hung steps hold admitted memory 6 h); quote variables; LOGF dead; hourly() unit-keyed counts.

---
# DELTA on head 2afd9a0ec5acbedb4317247ce3a22bc46d94abca (gh-verified full sha; previous review head 197c3f2d)

VERDICT on 2afd9a0: REQUEST-CHANGES (two real defects, both small; everything else claimed is verified).

Verified: (1) RETRY bounded: MAX_LADDERS=3 final rows on unit+sha -> one GIVEN-UP row, done in sweep_done (both modes); a failed ladder sets the unit aside and the loop ends (stub run: FAILED rows, STAGED.failed-retry, rc 0). (2) 19 tests pass under pytest; the stubbed-ssh driver runs in a tmp HOME (no hub, no ledger). shellcheck: 5 warnings, no errors. (3) claim = mkdir claim.<sha>.<mode> on the host, atomic; REVERSE=1 = tac. (4) MINFREE warn-only; only below HARDFLOOR (20) it waits; non-numeric falls back. (5) quoting done, LOGF gone, timeout documented. GIVEN-UP row: 11 columns, status GIVEN-UP, so tally _sweep_rows (needs c[2]=="OK" and digit count) rejects it; not read as OK; the 11-column parse is intact. hourly() counts it as a failed-final unit (summary only).

Mutants (14, delta suite): killed 12: unit-only skip, prefix compare, FAILED as done, empty-sha as done, timeout 5400, unbounded retry (MAX_LADDERS huge), claim removed, MINFREE blocking (HARDFLOOR->MINFREE), mv-aside without RETRY, GIVEN-UP not done, SHA-MISMATCH/left=1 liveness, non-numeric MINFREE check removed. SURVIVED 2: M10 REVERSE ignored (tac never tested), M13 the `rmdir claim` after a failed retry ladder removed (no test that the next ladder can re-claim).

Defects:
D1. Stale claim blocks a unit forever, silently, and the driver reports success. The claim dir is never expired or cleaned except by the retry-failure rmdir. A driver that crashes, is stopped, or loses ssh between mkdir and the ladder end leaves claim.<sha>.<mode>; every later driver logs "claimed by another driver: skip", does not count the unit as left, and exits with "all units have final rows" with ZERO rows written. Reproduced in both modes (final: claim.<sha>.final; retry: claim.<sha>.ok): 0 rows, rc 0. In final mode the claim is also never removed after a normal finish (harmless there, the unit is done). Also any mkdir failure (ssh drop, ENOSPC, missing unit dir) is reported as "claimed". Fix: write owner (host:pid:time) into the claim and expire it by age (> OT_DRC_TRUTH_TIMEOUT x ladder rungs + margin), or remove the claim on EXIT/trap and on driver start for claims of this driver's own mode; distinguish mkdir "exists" from other errors; never print "all units have final rows" when claimed units remain, log them as skipped-claimed.
D2. SHA-MISMATCH rows consume the retry budget: in RETRY mode the 3 mismatch rows (final, one per 120 s pass) reach MAX_LADDERS and the unit gets GIVEN-UP with no ladder ever run (reproduced: SHA-MISMATCH x3 then GIVEN-UP n=3). A stager still copying (or a restaged db of the same sha arriving after 6 minutes) is then done forever. The n count should include only rows with status OK/FAILED-*, not SHA-MISMATCH. Note also the mismatch path still sets left=1, so the claim that it no longer keeps the loop alive is only true because of the GIVEN-UP bound (3 passes), not because of the mismatch branch; in final mode one SHA-MISMATCH final row ends it at once.

Concurrency notes: mkdir claim is atomic per HOST (claims live on the host's staging dir), so two drivers on one host cannot both run a unit+sha; the sha256sum of the whole odb runs BEFORE the claim check, so a second driver rehashes a big db every pass for a unit another driver is measuring (cost, not a bug). Results append has no flock: one short printf >> per row, atomic on a local fs. Two drivers racing in different modes (final vs ok) use different claim names and can both run the same unit+sha: claim key includes mode.

Required: D1 and D2; add tests for stale claim and mismatch-not-counted; add REVERSE and re-claim-after-failure tests (M10, M13).

---
# DELTA 2 on head 68db563b1e1c928c0149fdf5c3d93cee32b44913 (gh-verified full sha; previous 2afd9a0e)

VERDICT on 68db563: REQUEST-CHANGES (one real takeover race plus one live-owner steal; D1/D2 of the previous round are otherwise fixed).

Verified on stubbed runs (tmp HOME, local fake ssh, no hub): 24 tests pass; shellcheck 5 warnings, no errors. A fresh foreign claim keeps the unit LEFT and no success line is printed. A claim older than TTL 28800 s is taken over (log "stale claim"). A same-host dead-pid claim is taken over. One claim per unit+sha (claim.<sha>, no mode). Claim freed after each ladder. SHA-MISMATCH rows are non-final (final column empty), do not count toward MAX_LADDERS (count = OK/FAILED-* final rows only), and are bounded at MISMATCH_MAX 30 then one MISMATCH-GIVEN-UP row.
Tally: MISMATCH-GIVEN-UP (and GIVEN-UP, SHA-MISMATCH) rows have 11 columns and status != OK; _sweep_rows requires c[2]=="OK", so they are skipped, never read as OK, and the parse is intact.

Mutants (20 = the 14 earlier ones re-expressed for the new code + 6 new): 18 killed, 2 survived.
 - SURVIVED M19: sweep_done.sh no longer counts MISMATCH-GIVEN-UP as done: all 24 tests still pass (the bound test checks only that the driver ends).
 - SURVIVED M20: `trap release_mine EXIT` removed: 24 pass (no test exercises exit-time release).
 - Killed: unit-only skip, prefix compare, FAILED as done, empty sha, timeout 5400, unbounded ladders, claim removed, MINFREE blocking, mv-aside without RETRY, REVERSE ignored, GIVEN-UP not done, mismatch rows counted as ladders, unclaim-after-ladder removed, non-numeric MINFREE, MISMATCH_MAX unbounded, TTL steal removed (needs a truly infinite TTL: my first mutant, 999999999, was equivalent because the test epoch is 1000), dead-pid check removed, mismatch left=1 removed.

Attacks and findings:
E1 (real race): takeover is not atomic. STALE and dead-pid takeover do `unclaim` (rm -rf claim.<sha>) then a fresh `mkdir`. Two drivers that both read the same stale/dead claim: A rm -rf, A mkdir wins, B (decision already made) rm -rf deletes A's fresh claim, B mkdir wins: both own the unit and both run a ladder. The same hole at ladder end: `unclaim` is an unconditional rm -rf, not owner-checked, so a driver whose claim was taken over deletes the new owner's claim. Fix: take over by atomic rename of the stale dir to a unique name (only the mv winner proceeds), then mkdir; unclaim only if the owner file still names this driver.
E2 (live owner stolen): STALE is decided before the pid check, so a LIVE owner on the same host older than 28800 s is stolen. A ladder can legitimately run longer: the claim is taken BEFORE guard and the admission wait (hours on a saturated host), then up to 3 rungs, each with container steps up to OT_DRC_TRUTH_TIMEOUT 21600 s. Reproduced: owner = this host + my live pid + epoch 40000 s old -> "stale claim ... taking over". No heartbeat refreshes the owner epoch. Fix: refresh the owner epoch each admission poll and rung, or set TTL above ladders x timeout plus wait, or check pid liveness first on the same host.
E3 other-host pid: kill -0 is only tried when the owner host equals this driver's host; for a claim owned by another driver machine it is TTL only, so a crashed remote driver blocks the unit up to 8 h while the unit stays LEFT (no false success). Acceptable; state it in the header. Recycled pid on the same host: kill -0 succeeds on the recycled pid, the dead owner is not taken over until TTL: safe direction, delay <= 8 h. kill -0 on another user's pid returns EPERM and is treated as dead (steals a live claim of a different user's driver on the same host). kill -0 is signal 0 only: nothing is stopped; no kill/pkill of processes anywhere in the driver.
E4 clock skew: the owner epoch is written with the owner driver's clock and compared with the reading driver's clock (the remote host's clock is not used). Skew shifts the steal time by exactly the skew; reproduced: owner clock 8.3 h behind -> immediately stolen; 8.3 h ahead -> keeps waiting. Requires NTP-synced driver machines; or stamp/compare with `date +%s` run on $H.
E5 SIGTERM vs ssh drop: SIGTERM to the driver (exact pid) ends it at once (rc -15) and the EXIT trap frees the claim (verified: claim present during the ladder, gone after). But the in-flight remote ot-run/drc_truth keeps running, so the claim is released while a measurement is still running and a second driver can start a duplicate. An ssh drop or SIGKILL leaves the claim (TTL/dead-pid takeover applies); the trap's rm over a dead ssh fails silently (stderr to /dev/null), unlogged.
E6 NFS-like shared storage: claims are created on $H through ssh, so atomicity is that filesystem's; mkdir is atomic on NFS v3/v4, but the `[ -d ]` / owner read can see cached attributes (stale HELD with empty owner, or a missed claim). Do not share one $B between hosts without actimeo=0.
E7 MISMATCH-GIVEN-UP is permanent and keyed by sha: a stager that delivered a corrupt/partial copy for 30 passes (~1 h at POLL 120 s) makes unit+sha done in both modes; a later correct restage of the SAME sha is never measured. Make it expire when the staged file is newer than the row, or document that the stager must change the sha.

Required before approve: E1 and E2, with tests (two takeovers racing; live old owner not stolen), plus tests for M19 and M20. E3-E7: header notes.

---
# DELTA 3 on head 7b657302b4616939d0d05283c56aec3edfa03852 (gh-verified full sha; previous 68db563b)

VERDICT on 7b65730: REQUEST-CHANGES (two small real defects: F1 stuck empty-owner claim, F2 sweep_clear can drop driver rows and delete any status; plus test gaps). E1-E7 are otherwise fixed as claimed.

Verified on stubbed runs (tmp HOME, fake ssh, no hub): 34 tests pass (26 s); shellcheck 5 warnings, no errors.
E1 CAS: a harness that sources the real claim/takeover/unclaim functions from driver.sh and races THREE contenders on one stale claim, 200 rounds with random 0-40 ms delays: 200/200 rounds exactly one CLAIMED, the owner file always names the winner, no takeover lock left behind. A crashed .takeover lock: older than 600 s it is removed and the next pass takes over (stubbed run finished, 1 row); a fresh one (< 600 s) makes the driver wait (expected, bounded 10 min, not forever). A garbage epoch in the owner file is treated as stale cross-host and taken over (stubbed run finished).
E2: same-host liveness is checked first through /proc (EPERM-safe); a live same-host owner is never stolen by age; age decides only cross-host.
Done re-check under the claim: present (M24 red).
Tally: unchanged format; GIVEN-UP / MISMATCH-GIVEN-UP / SHA-MISMATCH have status != OK and are skipped by _sweep_rows.

Mutants: 28 (my 20 re-expressed + 8 new): 23 killed, 5 survived.
 - Killed (new): CAS compare removed, takeover mkdir lock removed, unclaim without owner check, done re-check under claim removed, same-host /proc liveness removed, plus all earlier ones including M19 (MISMATCH-GIVEN-UP done) and M20 (trap release), now red.
 - SURVIVED M22: refresh_claim before every rung removed (34 pass).
 - SURVIVED M23: refresh_claim in the admission poll removed (34 pass). So the E2 claim "refreshed every poll and rung" is not pinned by any test.
 - SURVIVED M25: the 600 s expiry of a crashed .takeover lock removed (34 pass).
 - SURVIVED M27: refresh without the owner check (a taken-over driver would overwrite the new owner's epoch) (34 pass).
 - SURVIVED M28: `trap 'exit 143' TERM INT` removed (34 pass; the EXIT trap still fires, so only the exit status changes).

Findings:
F1 (real, rare): a claim dir with NO owner file (driver died between `mkdir` and the owner write) is never taken over. claim() reports "HELD ? ? <dir mtime> <age>"; once older than the TTL the driver tries takeover with expected owner "? ? <mtime>", but the CAS reads the owner file (empty) and compares it to that string: never equal, so every pass logs "takeover lost to another driver: waiting" and the unit stays LEFT forever. Reproduced (claim dir 40000 s old, no owner: still waiting, 0 rows). Fix: in takeover treat an empty/missing owner as matching the "? ? t" expectation (or compare the directory mtime), or write the owner inside the mkdir step (mkdir a temp dir containing owner, then rename).
F2 (sweep_clear.sh, real): (a) it takes `flock R.lock`, but driver.sh `row()` is a plain `>> results.tsv` with no flock, so a row appended between clear's copy/awk and the final `mv` is lost (the mv replaces the inode). The lock protects nothing against the drivers it is meant to coexist with. Put the same flock around every driver append (and around the done-check/count reads), or have sweep_clear refuse while any driver runs. (b) the STATUS argument is not restricted: `sweep_clear.sh R u <sha> OK` removes the OK row (and `FAILED-rc1` rows too): verified, backup is made but the guarded tool can erase a measured result; whitelist GIVEN-UP, MISMATCH-GIVEN-UP, SHA-MISMATCH only. (c) the backup name has one-second resolution, two clears in the same second overwrite the first backup (verified: one backup file for two clears); use nanoseconds or mktemp. (d) fixed tmp name R.tmp-clear. What is right: exact full-string match on unit, sha and status (prefix sha refused, other unit's row and other sha's row untouched, verified), refuses when nothing matches, content-count check aborts (a file without a final newline is refused), writes via tmp+mv.
F3 (note): ME_HOST is `hostname -s`; this workstation's short name is the generic "ubuntu". Two driver machines with the same short hostname would be judged "same host" and checked against the wrong /proc: use a host id that is unique per machine (hostname -f or machine-id).
F4 (note): the cross-host refresh is check-then-write (owner_is_me, then mv) and not under the .takeover lock, so an owner's refresh can overwrite a taker's fresh owner in a narrow window; only reachable cross-host where the owner is slow; low.
F5 (note): the 600 s expiry of a .takeover lock compares the remote mtime with the local clock (skew applies).

Required before approve: F1 and F2(a,b) with tests; test pins for M22, M23, M25, M27 (an assertion that the owner epoch advances between rungs and during an admission wait, and that a crashed takeover lock is cleared after 600 s).

---
# DELTA 4 on head 8cf4ac5ec773fbeb79b2af83b6d3adbb704f3072 (gh-verified full sha; previous 7b657302)

VERDICT on 8cf4ac5: APPROVE with non-blocking test follow-ups (the F1/F2/F3 defects are fixed and verified; the remaining survivors are test pins, not behaviour bugs I could demonstrate).

Verified on stubbed runs (tmp HOME, fake ssh, no hub, no real ledger): 43 tests pass (32 s); shellcheck 5 warnings, no errors.
F1 ownerless claim: the CAS accepts an empty owner only when the expected owner is the "? ? <mtime>" placeholder. Stubbed driver runs, ownerless claim dir by age: 1 s old -> waits; 1 h -> waits; 7.8 h (< TTL 28800) -> waits; 8.05 h (> TTL) -> taken over, 1 row; with CLAIM_TTL_S=0 a 1 s old one is taken (config, as expected). So a taker cannot steal a claim in the mkdir->owner-write window: the dir mtime is fresh there and a claim is only taken after TTL; a driver that dies in that window blocks that unit up to 8 h (no pid is known): bounded, acceptable, note it in the header.
F2 row() flock: `( flock 9; printf >> R ) 9>>R.lock`. A holder that is alive blocks row() (it has no -w timeout: a hung sweep_clear would stall every driver append, rc 124 in my test); once the holder is killed (exact pid) the next row() proceeds at once: the kernel releases flock on process death. A leftover empty R.lock file with no holder never blocks (verified). Caveat for any test harness: killing only `flock` and not its child leaves the child holding the inherited fd, and the lock stays held.
sweep_clear vs row() race: the real row() extracted from driver.sh against the real sweep_clear.sh, 200 rounds, each: 25 appended rows in one process while a second process alternately appends and clears a GIVEN-UP row 15 times: 0 rounds with a lost row, 3000 clears succeeded.
sweep_clear whitelist: statuses OK, FAILED-rc1, ok, final and empty all exit 2 and write nothing; SHA-MISMATCH is cleared and other rows kept. Backup name <ns>-<pid>, mktemp tmp.
F3: ME_HOST = ${SWEEP_HOST_ID:-<hostname -s>-<machine-id first 8>} (here ubuntu-6176db94): no longer the bare generic name.
Tally: unchanged; no new status values in this round.

Mutants: 37 (my 28 + 9 new): 31 killed, 6 survived.
 - M22, M23, M27, M29 (ownerless CAS placeholder), M30 (row flock), M31 (whitelist), M33 (ns backup name) now killed. M25 killed with a proper mutant (-gt 99999999999; my first one, 99999999, was equivalent because the test uses mtime 1000).
 - SURVIVED M28: `trap 'exit 143' TERM INT` removed (exit status only).
 - SURVIVED M32: sweep_clear without `flock 9` (the lock line removed): 43 pass, so the sweep_clear side of the lock is not pinned (the 200x race above is not a test).
 - SURVIVED M34: the sweep_clear content-count check removed.
 - SURVIVED M35: the machine-id part of the host id removed.
 - SURVIVED M36: mktemp replaced by the fixed name R.tmp-clear.
 - SURVIVED M37: sweep_clear matching on unit+status only (the sha condition removed from the filter, so it would delete the rows of OTHER shas of the same unit): 43 pass. This is the exact-row-match property the owner asked for and it is unpinned; add a test with two shas of one unit.
Requested (non-blocking, one small PR before the sweep owner deploys): tests for M37 (other sha of the same unit untouched), M32 (a concurrent row() cannot be lost: run my race loop at 20 rounds), M35, M34/M36; add -w to row()'s flock (e.g. flock -w 60, log and retry) so a hung clear cannot freeze every driver.

---
# PR #321 on head 905cb3f4977d579a5f11e688875d58d56cf97c23 (gh-verified full sha; follow-up to #312, merged at 44b1643c)

VERDICT on 905cb3f: REQUEST-CHANGES (one small defect in the new row() retry: hot spin / log flood, never gives up; everything else claimed is verified).

Verified on stubbed runs (no hub, no real ledger): 49 tests pass (42 s); shellcheck 5 warnings, no errors.
sweep_clear with awk NR (file variants, exact row removed each time, other rows and other unit/sha rows untouched): no trailing newline with the matched row last: removed, rc 0; no trailing newline with a kept row last: kept row preserved, rc 0; CRLF file (status not the last field): matched row removed, CRLF on kept rows preserved; empty last line and blank middle line: kept; two matching rows: both removed; other sha / other unit with the same status: untouched. One limit: a CRLF file where the status is the LAST field (3-column line) is not matched because the CR is part of the field: rc 1, nothing written (fail-safe; the real 11-column rows are not affected).
row() with a live holder: the append waits ROW_LOCK_WAIT_S, logs a WARN each period and returns once the holder exits (holder 6 s, wait 1 s: 5 WARNs, then the row is written, rc 0).

Defect R1 (real): the retry loop `while :; do ( flock -w W 9 || exit 75; printf >> R ) 9>>R.lock && return 0; log WARN; done` has no sleep and no bound. The wait inside flock only paces the case "lock held". Every other failure returns at once and spins hot: R.lock not openable (a directory in my test; same for permission or full disk), the printf append failing (ENOSPC), ROW_LOCK_WAIT_S=0 or non-numeric (flock exits immediately). Measured in 2 s each: 6269 WARN lines (R.lock a directory), 2240 (WAIT=0 with a live holder), 2283 (WAIT=abc), plus a stderr error per iteration; the loop never gives up (rc 124 from my timeout), so a disk-full or permission problem turns a driver into a 100% CPU log-flooder that blocks the whole sweep in row(). With a live hung clear holding the lock the loop is bounded in log rate (one WARN per 60 s) but infinite: it never gives up and only warns. Fix: sleep (e.g. 5 s) after a non-lock failure (or after every WARN), validate ROW_LOCK_WAIT_S as a positive integer at start (like MINFREE), and give up after N tries (log ERROR and exit non-zero or park the unit) rather than spin forever.

Mutants: 43 (the earlier 37 re-expressed, plus awk NR / row() flock variants): 39 killed, 4 survived.
 - Now killed: M37 (sweep_clear unit+sha+status match), M32/M31 (clear waits for the lock), M36/M35 (fixed temp path), M35-host (machine-id), row() flock without -w, row() lock removed, wc -l counting of `before` (the no-newline test), the WARN log removed.
 - Survived M28: `trap 'exit 143' TERM INT` removed (exit status only).
 - Survived M33: the content-count check removed: documented equivalent (under the lock the filter removes exactly the matched lines), agreed.
 - Survived M40: `after` counted with wc -l (equivalent: the filtered temp file always ends with a newline).
 - Survived M43: row() returning 1 after a successful append (no caller checks the status; equivalent today).
Header note on the ownerless claim present (blocks a unit up to CLAIM_TTL_S, bounded).

Required: R1 (sleep and bound in the retry; validate ROW_LOCK_WAIT_S) with a test where R.lock is unopenable and the log stays small.

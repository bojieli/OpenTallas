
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

---
# PR #321 round 2 on head 5404785bea9abc42cc5142e1b694236c2bbf93be (gh-verified full sha; previous 905cb3f4)

VERDICT on 5404785: APPROVE (R1 is fixed and verified; the spill path has two low-probability edges and two unpinned validations, listed as non-blocking follow-ups).

Verified on stubbed runs (tmp HOME, fake ssh, no hub, no real ledger): 52 tests pass (47 s); shellcheck 4 warnings, no errors.

R1 re-measured. Unopenable R.lock (a directory), defaults (sleep 5 s): 1 WARN line in 2 s (was 6269). With tries 3, sleep 1: exactly 3 WARN, 1 ERROR, one spill file, row() returns 0 and the driver continues. Setting validation by the real driver at startup: ROW_LOCK_WAIT_S / ROW_LOCK_TRIES / ROW_RETRY_SLEEP_S = 0, abc, -3 each log 3 "not a positive integer" WARNs and fall back to 60 / 20 / 5; an empty value takes the default silently. WAIT=0 and WAIT=abc therefore no longer spin (they never reach row()).

Spill attacks:
 - Three drivers merging ONE spill file concurrently, 150 rounds (5 rows each): 0 duplicates, 0 lost rows, spill file always removed. The loser's `cat` fails on the removed file and short-circuits (no second append).
 - Spilled OK row for a unit with a FAILED row in RESULTS: is_done sees the spilled OK before the merge; after the merge RESULTS holds FAILED then OK, the spill file is gone: no duplicate row.
 - Spill file left by a killed driver: the name is <host>.<pid>; a later driver with a reused pid appends (>>) to the same file, never overwrites it; any driver's merge_pending picks up every RESULTS.pending.* file, so a dead driver's rows are merged by the next driver pass or start.
 - Merge while the lock is held by a live holder: merge_pending waits ROW_LOCK_WAIT_S per spill file in sequence, then moves on, nothing lost (3 spill files, wait 2 s: 6 s, 0 rows merged, 3 spill files kept). At the default 60 s a hung lock holder stalls each pass by 60 s x number of spill files. Bounded, not infinite.

Findings (non-blocking):
S1: the spill file is appended WITHOUT any lock, while another driver's merge (cat; rm) can run on it: a row appended between the foreign `cat` and `rm` is deleted with the file. Reproduced: 3 of 100 racing runs lost the appended row. It needs the merger to get the results lock while the spiller could not for ROW_LOCK_TRIES x ROW_LOCK_WAIT_S, so it is rare, but the fix is cheap: take a per-spill flock around the append and the merge, or write each spilled row to its own file (RESULTS.pending.<host>.<pid>.<n>).
S2: a partial write (ENOSPC) in the results append leaves a truncated line without a newline; the retry then appends the full row after it, so the next valid row is glued to the fragment. Check/repair the missing final newline before appending (or write to the spill on the first write failure).
S3: sweep_clear.sh only edits RESULTS: a cleared MISMATCH-GIVEN-UP / GIVEN-UP row still sitting in a spill file is merged back later and keeps counting as done through is_done; have sweep_clear refuse (or warn) while RESULTS.pending.* exist.
S4: the retry counts (MAX_LADDERS) and mismatch counts read RESULTS only, so a spilled final row counts after the pass-start merge, not in the same pass; harmless because the merge runs at the top of every pass.

Mutants: 53 distinct (the 43 earlier ones re-expressed + 10 for row/spill/merge/is_done/validation): 48 killed, 5 survived. Killed include: row flock removed, flock without -w, sleep removed, spill bound removed, spill file not removed after merge (would duplicate every pass), is_done not reading spill files, merge_pending call removed, is_done replaced by the plain check at the loop head and under the claim, ROW_LOCK_WAIT_S validation removed, shared spill name, spill write removed, WARN log removed.
 - Survived M28: `trap 'exit 143' TERM INT` removed (exit status only).
 - Survived M33: sweep_clear content-count check removed (documented equivalent, agreed).
 - Survived M53: row() returning 1 after a successful append (no caller checks, equivalent today).
 - Survived M48: the ROW_LOCK_TRIES validation removed (52 pass).
 - Survived M49: the ROW_RETRY_SLEEP_S validation removed (52 pass): with sleep=abc `sleep` errors and the loop would spin; the claimed "three settings validated" test covers only ROW_LOCK_WAIT_S.
Follow-up: add tests for M48 and M49 (set TRIES=0/abc and SLEEP=abc/0 and check the startup WARN and the fallback), and S1-S3.

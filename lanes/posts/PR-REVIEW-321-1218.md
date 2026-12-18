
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

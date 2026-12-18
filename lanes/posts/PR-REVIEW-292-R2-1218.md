# Review R2: #292 waiver_append, new head (12-18)

Read-only; the hub ledger was only READ over ssh (live bytes unchanged at 9177 bytes during this review); scratch dir deleted at the end; no process was killed except my own test subprocess by its PID.

Head a6e4334c7b7549ed37e648b16dc35ff2676558e0 (gh + forced fetch; OPEN; files waiver_append.py +311, test_waiver_append.py +434). VERDICT: APPROVE. Both of my MEDIUM findings and the three LOW ones I raised are fixed and tested; what remains is low.

## Re-run
- The author's tests: 84 passed.
- Replay of commit 420729dbee81 (the two w457/w517 rows appended with --write onto a temp copy of the ledger as of the commit before): the result equals the live ledger byte for byte (9177 bytes, sha256 1e71c9852c29...), no temp or stray file left. (sdc_path and drc_truth files exist only on epyc hosts: for the replay I stubbed just those existence/hash lookups.) Re-appending each of the 15 live rows (3 of them the 12-17 rows) is refused as a duplicate, 15 of 15.
- Crash injection with a real SIGKILL of a subprocess (by its PID) at two points: killed BEFORE os.replace: ledger byte-identical to the old one, .bak present, an orphan `<ledger>.tmp.<pid>` is left behind (cannot be cleaned by a killed process); killed AFTER the rename, before/inside verify: the ledger is the complete NEW file (old bytes + the row, ends with newline), no orphan, .bak present. Never half a row at either point.
- Permissions: modes 664, 640, 600, 644 are preserved across the rename (also with umask 077); uid/gid unchanged for the same user (a different user running the tool would own the new file: the rename creates it).
- Symlinked ledger: through the CLI the path is resolved with realpath, the link stays a symlink and the real file gets the row; through the API (append() called with the link path) os.replace replaces the symlink with a regular file and the real file is not updated (low: only direct callers).
- .bak name collision: the name carries time to the second plus the pid, so separate CLI runs never collide; two append() calls in the SAME process within one second reuse the name and the second .bak (state after the first append) overwrites the first (the original). Low; irrelevant for the CLI.
- CLI: --write without --ledger is a usage error (exit 2); --write outside ~/coord/lanes is refused unless --i-mean-it; the dry run works on any path; "LEDGER <path>" goes to stderr first and "LEDGER <resolved> sha256 ... (9177 bytes) before the append" is printed under the lock before anything is written; a failed coord-commit.sh after a good append gives "ROWS APPENDED AND VERIFIED, but the commit FAILED" and exit 3 with the row in the ledger. Ledgers without a final newline, with CRLF, non-UTF-8, empty, or missing: clean REFUSED (exit 2), ledger untouched, only a .lock file created.
- Numbers: 5.00, 5, -5.00, 4.999999999, -0, 05.00 accepted; 5.01, -5.01, 5.000000001, nan, inf, 1e2, 1e-1, +5.0, 0_5, the Arabic-Indic digit, "5." and ".5" refused. Dates: ASCII YYYY-MM-DD only (impossible dates, full-width digits, 2026-1-8 refused; a future date such as 2099-01-01 is accepted).

## Mutants (40 of mine, adapted to the new code): 39 killed, 1 survived
Killed: threshold >= / without abs / 5.5; the number regex accepting nan, an exponent, unicode digits, underscore or a plus sign; the date check removed; duplicate key ignoring the odb sha, ledger-duplicate and batch-duplicate checks removed; sdc sha mismatch accepted; odb sha length relaxed; truth file not required; header check removed; restore-from-.bak removed; restore only for Refused (so KeyboardInterrupt / OSError not restored); verify's old-bytes, appended-bytes and diff checks removed; final-newline, CR (ledger and rows file) checks removed; flock removed; --commit without --write; --write without --ledger; the outside-lanes guard; the LEDGER/sha line before the write; commit failure exit 2 instead of 3; re-validation under the lock; dry run writing a .bak; fsync dropped; mode copy dropped; temp file surviving a failure; append in place instead of rename; whitespace allowed; column count; relative sdc_path. Survivor: the date regex using \d, equivalent (date.fromisoformat rejects non-ASCII digits as the author said).

## Remaining findings (all low)
1. append() itself does not resolve a symlinked ledger (only main() does): add `ledger = Path(os.path.realpath(ledger))` in append().
2. A SIGKILL between writing the temp file and the rename leaves `<ledger>.tmp.<pid>` behind and nothing removes stale ones; a no-sync of the directory after the rename means a power loss could still lose the rename (not a process-kill concern).
3. Same-process same-second .bak collision; .lock and .bak-waiver-* files accumulate in the ledger's directory; a different user running the tool changes the ledger's owner; hard links to the ledger are broken by the rename.
4. Future dates and leading-zero numbers ("05.00", "-0") are accepted.

## Verdict
#292 a6e4334c7b7549ed37e648b16dc35ff2676558e0: APPROVE.

# Glance review: #254 (12-18)

Read-only; synthetic data; nothing merged, pushed, commented or published.

## Head (gh + forced fetch)
#254 b8f782691d811e3b07546e89112024ea0558f23e (OPEN, base = main 7c1ac026bc9afdf517e19041ea167b7ae91276f9; files tally_marks.py, test_tally_marks.py only).

## What it does (verified in the diff)
ensure_bytes_gone_file(lanes, wait_s=None, _hook=None): non-blocking flock (LOCK_EX|LOCK_NB) retried every 50 ms until HEADER_LOCK_WAIT_S = 30 s, then returns False and logs "header upgrade skipped" to stderr; after locking, compares (st_ino, st_dev) of the locked fd with os.stat(path) and returns False on mismatch (or if the stat fails); reads under the lock; upgrades only if the text is an old header and st_size equals the read length; writes in place; test seam `_hook`. No row written, no count change.

## What ran
- Combined tally_marks + stage1_tally on the head: 146 passed.
- Real S.write (the publish path) with a thread holding LOCK_EX on the file for 36 s: the publish COMPLETED, wall 30.0 s, CPU 0.03 s, rows returned, PUBLISHED-COUNT.txt written, file still the old header, "header upgrade skipped" on stderr; the next publish (lock free) upgraded it. So a 30 s+ holder costs exactly one skipped upgrade and a 30 s delay in that publish, never a hang. Loop cost: 50 ms sleeps, about 600 iterations over 30 s, 0.03 s CPU.
- 16 mutants (6 survivors of #253 + 10 new).

## Mutants
- The six #253 survivors: ALL NOW RED, except as noted: size check dropped (red), read before lock (red), shared lock (red), unlock before write (red), inode check dropped (red), no timeout / blocking flock: the mutant HANGS the test run (killed only by my 45 s outer timeout), it does not go red on its own.
- New: dev-compare dropped (survives, equivalent on one filesystem, untestable); ino-compare dropped (red); timeout returns True (red); timeout not logged (red); wait ignores wait_s (red); default wait 0 (red); deadline never reached (HANGS, same note); no sleep / busy loop (survives: no test can see CPU burn; cost is CPU only); default wait 3600 (survives: every test passes wait_s explicitly, so the 30 s constant itself is untested); stat error continues (survives, near-equivalent).

## Findings, ranked (none blocking)
1. (low) The two "no timeout" mutants hang instead of failing. The PR text says an outer 40 s timeout kills them, but that timeout is not in the repo (no pytest-timeout is installed here and no pytest.ini/setup.cfg exists), so a regression would hang CI rather than go red. Wrap the held-lock test in a thread join with a deadline (or run the call in a thread and assert it finishes within a few seconds) so the failure is a red assertion.
2. (low) HEADER_LOCK_WAIT_S is untested: add `assert 0 < M.HEADER_LOCK_WAIT_S <= 60` (kills "default 3600"; "default 0" is already red).
3. (info) Busy-loop and st_dev survivors are not observable by tests; accepted. Deadline uses time.time() (a wall-clock jump can shorten or lengthen the wait; time.monotonic() would be more correct).
4. (info) Behaviour to know: when a holder is present, THAT publish is delayed by the full 30 s while it holds .tally.lock; acceptable for a rare event, and the stderr line names the cause.

## Verdict
#254 b8f782691d811e3b07546e89112024ea0558f23e: APPROVE (findings 1-2 are small test hardening, not blockers).

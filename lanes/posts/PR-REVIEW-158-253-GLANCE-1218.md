# Glance review: #158 (re-rebased) and #253 (12-18)

Read-only; synthetic data; nothing merged, pushed, commented or published.

## Heads (gh + forced fetch; main = 64bd0879, includes #251)
- #158 b06cbadbf552e385e0dce213c0c3b4b7f44652f6
- #253 89ff9e7971d640ae7b46cdd26bc9a034ce8a3ccd (base = main)

## #158 -- APPROVE (pure rebase), head b06cbadbf552e385e0dce213c0c3b4b7f44652f6
Patch of the approved head a50ca177 (diff 47f04bd..a50ca177, tools/autopilot) vs patch of b06cbadb (diff 64bd0879..b06cbadb): both 140 lines, every added/removed line identical. Approval carries over (not re-run on the new main).

## #253 -- APPROVE with one recommended follow-up, head 89ff9e7971d640ae7b46cdd26bc9a034ce8a3ccd
Diff (tally_marks.py +3/-2, test_tally_marks.py +41): file opened r+ with encoding utf-8, flock LOCK_EX on that fd, read under the lock, upgrade only if the text is an old header AND st_size equals the byte length of what was read, then write in place (seek 0, write, truncate, fsync); `except (OSError, UnicodeDecodeError)` leaves the file alone. No row written, no count change. Tests on the head: tally_marks + stage1_tally 136 passed.

Attacks (direct, synthetic):
- Writer blocked by a lock held forever (subprocess, 3 s timeout): the writer BLOCKS, with no timeout. ensure_bytes_gone_file is called from _write_locked, i.e. while write() holds .tally.lock, so one stuck lock holder on the evidence file hangs every publish. The upgrade is cosmetic (the reader skips header lines), so this is a disproportionate failure mode. Lock ordering itself is fine: the only other lock on this path is .tally.lock (stage1_tally.py:862), always taken first; the file lock is a leaf; no file-then-tally ordering exists in tools/autopilot, so no deadlock. A holder that dies releases flock automatically; only a live hung holder blocks. Recommend LOCK_NB with a bounded retry (e.g. 30 s) then skip the upgrade and log; not a regression versus #251 (which had the same blocking flock), but #253 now documents the lane as a lock holder.
- r+ vs a+: flock is per open file description, so the lock excludes an appender opened "a" or "a+" equally; the test uses "a". Fine.
- 12 concurrent upgraders: exactly one True, content correct.
- File replaced (tmp + os.replace by a lane) between open and flock: the writer locks and writes the orphaned inode, returns True although the live file kept its old header and its rows (no data loss; the next publish retries). Low: add an os.stat(path).st_ino == os.fstat(fd).st_ino check and return False. This is the inode-swap hazard the PR text mentions; it is why "no temp+rename" matters for the WRITER, but a lane that renames still defeats the lock.
- Unlocked appender landing between the read and the size check: the size check refuses, the row survives (ret False). Better than #251, where the row was clobbered.
- CRLF 4-column header: now left untouched (size differs from the normalised text); the #251 normalisation is gone. Non-UTF-8 file: untouched, no exception. Read-only file: untouched, no exception.

Mutants (12): KILLED no flock; UnicodeDecodeError uncaught; size check inverted; replace anything; no seek; returns False after replace. SURVIVED: (a) size check dropped (real test gap: the unlocked-append guard I showed working above has no test); (b) read before lock (masked by the size check, defence in depth); (c) shared instead of exclusive lock (the appender holds EX so the test cannot tell; matters only against another shared holder); (d) lock released before the write (test cannot see it); (e) latin-1 encoding and (f) chars-vs-bytes size (equivalent on ASCII headers).
Findings, ranked: 1 no timeout on the file lock (publish hang); 2 no inode check (false True); 3 add one test: row appended without the lock after the read, assert the size guard keeps it.

## Verdicts
- #158 b06cbadbf552e385e0dce213c0c3b4b7f44652f6: APPROVE
- #253 89ff9e7971d640ae7b46cdd26bc9a034ce8a3ccd: APPROVE (findings 1-3 are follow-ups; 1 is the one worth doing before the disk lane starts writing)

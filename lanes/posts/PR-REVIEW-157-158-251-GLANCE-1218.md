# Glance review: #157, #158 (rebased), #251 (12-18)

Read-only; synthetic data; nothing merged, pushed, commented or published.

## Heads (gh + forced fetch)
- #157 99f65b44d90b18351b7b69ce96d433781418b2b6
- #158 a13a33715b32500934b1c8b64b3715fc9eeb3a00
- #251 38498668e0534be03650eb6950fbf2061366e100 (base main 848a771a46542cdee6ca98c6fc00bade5e49ea85, includes #250)

## (1) #157 and #158 are pure rebases
Compared the PR file patches (tools/autopilot), not merge bases: old head patch = diff(47f04bd..old), new = diff(new merge-base..new).
- #157: c861bd6d vs 99f65b44: both 70-line patches; every added/removed line identical.
- #158: a50ca177 vs a13a3371: both 140-line patches; every added/removed line identical.
My approvals carry over: #157 APPROVE at 99f65b44d90b18351b7b69ce96d433781418b2b6; #158 APPROVE at a13a33715b32500934b1c8b64b3715fc9eeb3a00. (Not re-run on the new main; the combined suite was green on 47f04bd and the patches are line-identical.)

## (2) #251 -- APPROVE (head 38498668e0534be03650eb6950fbf2061366e100), low findings only
Diff: tally_marks.py (+19: BYTES_GONE_OLD_HEADERS, in-place upgrade branch under flock in ensure_bytes_gone_file), test_tally_marks.py (+13). No row is ever written; counts untouched. Header written == BYTES_GONE_HEADER == the #250 column list (verified: header split equals BYTES_GONE_COLUMNS, and the reader skips header lines by the "die\t" prefix).

What ran: tally_marks + stage1_tally tests on the head: 132 passed. Three extra tests of mine through the REAL publish path (S.write via _publish): 4-column header file -> 7-column header, no mark; 6-column header -> 7-column and the reader returns {}; old header + a real 7-column row -> file untouched and the row still marks the unit. All pass. 12 mutants.

Attacks (direct calls on temp files):
- trailing space in header, BOM, header + blank line, header without final newline, already-7-column: all left untouched (ret False).
- exact 4- and 6-column headers: replaced; idempotent.
- CRLF 4-column header: REPLACED (text-mode read normalises CRLF to LF, so it equals the old header); result is the LF 7-column header. Harmless (header-only file), but it is not "exact bytes" matching as the comments imply.
- symlink at the path to an old-header file: written THROUGH the link (target upgraded, link stays a symlink). Dangling symlink: replaced by a regular file (pre-existing create path).
- 16 concurrent writers (threads): exactly one True, final content correct.
- lane appends a row under the same file flock while the writer waits: row kept, file untouched (writer sees header+row).
- Non-UTF-8 bytes in the file: UnicodeDecodeError escapes (only OSError is caught) and would abort the publish. The reader's read_text() has the same pre-existing behaviour, so this is not new, but the new branch runs first on every publish.
- Lane appending WITHOUT taking the file flock, landing between the writer's read and write: the 7-column header is written at offset 0 over the start of the appended row and the row is lost (reproduced with an interleaving hook). The window is microseconds on a file that holds no rows today.

Mutants (12): replace anything, 4-col header dropped, 6-col header dropped, strip-tolerant compare, startswith compare, no seek (append), returns False after replace, writes old header, new file gets 6-col header, branch removed: all KILLED. SURVIVED: (a) "no flock" (no test can see it; also the lock is on the file itself, not the writers' .tally.lock, despite the PR text "under the writers' flock"; real serialisation of publishes comes from .tally.lock held by write()); (b) "no truncate": equivalent, the new header is longer than both old ones.

Findings, ranked (none blocking):
1. (low) Race with an unlocked row-appender (above). Mitigation: the disk lane takes flock on the same file when appending, or writes via tmp + os.replace; say so in the lane handover for the 7-column format.
2. (low) Non-UTF-8 content aborts the publish; catch ValueError next to OSError in the new branch (and ideally the reader).
3. (info) A symlink target is modified in place; CRLF header-only is normalised to LF. Test only calls ensure_bytes_gone_file directly; no S.write test (my three pass, worth adding).

## Verdicts
- #157 99f65b44d90b18351b7b69ce96d433781418b2b6: APPROVE (pure rebase)
- #158 a13a33715b32500934b1c8b64b3715fc9eeb3a00: APPROVE (pure rebase)
- #251 38498668e0534be03650eb6950fbf2061366e100: APPROVE (low findings 1-3 non-blocking)

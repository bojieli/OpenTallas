# PR-REVIEW-331-1218: drc_sweep #321 follow-up

Head reviewed: 142a45185599aab3b7c5bf7d0f34ef4c45b46a05 (gh-verified full sha). Title: "drc_sweep: #321 follow-up (M48/M49 tests, one file per spilled row, newline guard, clear sees spills)". Read-only: git archive of tools/fleet/drc_sweep/ only, stubbed runs in a scratch dir (deleted), no hub or ledger writes, no process killed by pattern, not merged.

VERDICT on 142a451: APPROVE, with one non-blocking follow-up (F1).

Checks: 59 tests pass (79 s); shellcheck 6 warnings (SC2155-class), no errors.

## S1 (one file per spilled row): fixed
Real row()/merge_pending() extracted from driver.sh; 3 spillers (ROW_LOCK_WAIT_S=0, TRIES=1, so every busy lock spills) plus 2 foreign mergers looping, 60 rounds, 75 rows per round: 0 rounds with a lost row, 0 with a duplicate (27 spills exercised). Before: 3 of 100 racing runs lost a row. Spill rows are written to a mktemp name and renamed whole, with a unique name <host>.<pid>.<ns>.<RANDOM>, so a merge can never see a half row or drop a row appended after its cat.

## S2 (newline guard): works for gluing, leaves the fragment
A results file whose last row is cut mid-line ("u<TAB>sha<TAB>OK<TAB>12", no newline): row() now ends it with a newline first, the next row v is on its own line (3 lines); the merge path the same (a spill row x lands on its own line after a cut file). So a valid row is no longer glued onto the fragment.
F1 (non-blocking, pre-existing in kind): the fragment itself stays in results.tsv, and the tally reader accepts it: tools/autopilot/tally_marks.py _sweep_rows needs only len(c)>3, a 64-hex sha, c[2]=="OK" and c[3].isdigit(), so the 4-column fragment "u sha OK 12" is read as an OK row with count 12 (the real value may be 123 or 0), and sweep_done.sh also counts it as done. Cut-line ENOSPC needs a short write of a ~150-byte line, so it is rare, but the safer repair is to truncate the file back to the last newline (or move the fragment aside to a .torn file with a log line) instead of terminating it, and to require 11 columns in _sweep_rows / sweep_done.

## S3 (sweep_clear sees spills): fixed
Cleared one MISMATCH-GIVEN-UP in RESULTS and two spill files (one spill held only that row, the other also a non-matching OK row): all three cleared; the all-cleared spill file was removed; the other spill kept with only its OK row; after merge_pending RESULTS = k:OK, w:OK and the cleared row did not come back; is_done for the cleared unit is false. Backups are named RESULTS.bak-clear-<stamp>.<file basename>, outside the RESULTS.pending.* glob, so a backup is never merged back (verified by mutant).

## Mutants (16 targeted at the fixes + M48/M49/M40): 15 killed, 1 survived
Killed (suite goes red): S2 ensure_nl removed from row(); removed from merge; ensure_nl never adds a newline; ensure_nl skipping non-empty files; S1 spill name not unique; S1 old single-file append spill; S1 spill copied instead of renamed; S1 mktemp branch forced to CRITICAL (spill never written); S3 clear ignores spill files; S3 empty spill kept; S3 backup inside the pending glob (would be merged back); S3 total-match check removed; M48 (ROW_LOCK_TRIES validation); M49 (ROW_RETRY_SLEEP_S validation); M40 (ROW_LOCK_WAIT_S validation).
Survived: M13 the per-file content-count check in sweep_clear (59 pass): equivalent under the lock (the filter removes exactly the matched lines), as already agreed for #312/#321.
The earlier equivalent survivors (trap 'exit 143', row() return value) were not re-run; unchanged code.

## Notes
- The author's "S2 applied by hand" is now confirmed red as mutants M1-M4 in my run (four S2 mutants all fail the suite).
- sweep_clear stops at the first file whose content check fails and keeps the backups (documented); not a data-loss path.

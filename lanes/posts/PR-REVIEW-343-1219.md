# PR-REVIEW-343-1219: a results row cut mid-write is never read as a result (#331 F1)

Head: c90ce1ed3f6584e61c7c51990747c71608b788aa (gh-verified). Read-only, path-limited git archive, stubbed runs, scratch deleted, nothing killed, not merged.

VERDICT on c90ce1e: APPROVE with two non-blocking follow-ups (N1, N2).

Checks: sweep suite 61 pass, shellcheck 6 warnings no errors. tally_marks tests not runnable in my partial extraction (64 collection errors, missing sibling modules), so the tally guard was verified by direct behaviour, see below.

End to end, real driver, stubbed ssh: results = valid row k + cut "u sha OK 12": unit u is MEASURED (rows k, u both 11 cols), fragment moved to results.tsv.fragments (tabs escaped, timestamped), results ends with a newline. Cut after "final" of a FAILED row (9 cols, would count as done): measured too. Tally on the same file: only the complete row is yielded.
Locked writers (6 x 30 rows, cuts planted before and during the run, 40 rounds): 0 lost, 0 duplicate, 0 glued rows. Repair vs locked row() appends, 15 rounds: 0 lost.
Fragments growth: one line per cut (300 cuts = 300 lines, ~30 KB), never rotated: negligible. Unwritable fragments path: results left untouched (python fails before truncate), row() then retries and spills: no data loss.

Mutants (3 guards, 4 variants + tally): sweep_done last-line guard removed: red; ensure_nl truncate removed: red; ensure_nl back to appending a newline: red; fragments write removed: red; tally _sweep_rows guard removed: behaviour changes ([3] -> [3, 12], the fragment is bound as OK) and the new test asserts the count 1, so red by inspection (suite itself not runnable here). 0 survivors.

N1 (truncation race with UNLOCKED appenders): the repair is safe under the lock only against writers that take the lock. A legacy driver appending without the lock (old ~/sweep2 drivers) racing the repair: 12 rounds, no row id was ever absent from results+fragments, but 21 complete rows total were displaced into the fragments file or glued, so a complete row can be mis-filed as a fragment and its unit re-measured. Rare; goes away once all drivers run the repo driver. Deploy note: retire the old drivers first.
N2: a COMPLETE row without a trailing newline (hand-edited evidence file) is now dropped by both sweep_done and tally and, in the driver, moved to fragments and re-measured (verified). Safe direction; no 11-column floor, as the author states.

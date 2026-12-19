# PR #364 review, head 344002842476f790e15e1f120e0201c8741cb0b0 -- APPROVE (3 small test gaps)

14 tests pass (path-limited archive; diff vs main is harvest.py and test_harvest.py only). Hub read-only.

## Questions
1. UNFETCHABLE mistaken for harvested? Consumers of results_markers.tsv: repo grep finds only harvest.py itself; credit_repair/evidence_for/tally never read it (evidence_for reads markers/<unit>[/<sha12>]/result.json; the UNFETCHABLE pair has no hub markers dir because the local res/ dir is not pushed); a grep over the hub (intel2 ~, py/sh/md) finds no reader either. The row is explicit: column 3 (real count) = UNFETCHABLE, reason and "(n tries)" in the last column. Risk: a future reader that parses column 3 as an int, or counts rows as "harvested", would trip; harvest.harvested() itself treats it as done (by design).
2. Try counter: file res/<unit>/<sha12>/tries, persists across passes and restarts (replay: pass 1-4 failed, pass 5 -> UNFETCHABLE, 6+ silent). Only fetch/readable/sha failures count; push failures do not (retried indefinitely, still makes --once exit 1). Each `--once` invocation counts as a try. The counter is never reset on success (irrelevant, the pair is then recorded).
3. Hash re-find with duplicates: the first row with the hash is found, so a duplicated identical row can resolve to the earlier copy (index 1 vs the true last 3 when not compacted: the index check at the stored position matches first, so no change in the uncompacted case; replay gave 3). After a compaction that drops the duplicate: index 2, correct. A row that is gone gives -1 (any present row newer): an older pair can then take the unit file; replay: after A's row vanished, B became the unit file. Acceptable and documented ("any present row is newer").
4. Reappearing host result: NOT automatic: the UNFETCHABLE row makes the pair "done", so a reappeared result is never fetched (replay: harvested 0). It is explicit-manual: delete the UNFETCHABLE row from results_markers.tsv and the next pass harvests it (replay: harvested 1, row recorded normally). Caveat: the tries file stays at 5, so if the fetch fails again the pair is UNFETCHABLE on its very first failure; delete res/<unit>/<sha12>/tries too to get 5 fresh tries. Neither step is documented in the code or PR; add a line to the docstring.

## Other observations
- main() ignores harvest_once.unfetchable (a function attribute used as a side channel); `--once` exits 0 when pairs became UNFETCHABLE (visible only in the log and the pushed results_markers.tsv). Intended per the docstring; consider logging a summary.
- _tries writes into res/<unit>/<sha12>/ which fetch also writes; a concurrent run would race the counter (single loop per home assumed).

## Mutants (10 run)
RED: max-tries raised, max-tries lowered, counter not persisted, hash check dropped, UNFETCHABLE row content, sha-mismatch not counted, row hash not saved in latest.json.
SURVIVORS: (i) the re-find-by-hash loop (replace with no-op): the compaction path is untested; (ii) "row gone -> index -1" untested; (iii) the unreadable-result.json path not routed through _fail is untested (it would retry forever). Add one test per item.

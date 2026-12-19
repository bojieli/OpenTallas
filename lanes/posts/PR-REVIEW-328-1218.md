# PR #328 review (R84 I2/K6: die_bound.py DIE-BOUND writer), 1218
Head reviewed: 9ee86cc72d1a1a9911cce5d491a5f87bc7ab9ba4. VERDICT: APPROVE, with should-fix items below (none lets a wrong row in).
Method: archive into /tmp/r327/b; 4 tests pass; probes on private copies of the live DIE-BOUND.tsv and the live archive index (read over ssh); no --write against the hub.

## Findings, ranked
1. MEDIUM (rollback loss). The backup is named by the UTC second. remove then add inside one second (the documented "remove first as its own step" sequence, if scripted) makes the second copy overwrite the first: measured, the .bak after the add holds the post-remove file, so the original with the old row is gone. Fix: make the name unique (counter/pid) or create it exclusively.
2. MEDIUM (spec gap). Evidence is free text >= 20 chars: no path is required and none is opened (25 x's accepted in a dry run). The assignment asked for text with a path; #327 now opens the file for SWAP-ALLOWED, DIE-BOUND does not. Not a wrong-write risk for the pin itself (record and database are checked against the index) but the evidence is unverifiable.
3. LOW. Untested paths (mutants survive): flock in add, torn-row refusal in remove, the default author (tests always pass one), the CLI main() (forcing write=True passes all 4 tests). Concurrency probed by hand: 8 threads adding the same unit gave 1 row, 7 refused (flock works).
4. LOW. add with index=None skips the archive check (API only; the CLI always passes an index and a missing one is refused, confirmed). A dry run still creates lanes/ and the .die-bound.lock file. File mode stayed 0664 on rewrite.
5. INFO. The duplicate key is (die, unit), the same key the tally reads (dict, last wins); the body says one per unit. Live DIE-BOUND has 4 duplicated (die, unit) keys (hd_mesh_e, hd_serdes, hd_st_m, coll_ft__cl78c7b300), all 4-column; remove clears every row of a unit and left all other rows byte-identical in the probe.

## Refusals verified on a live copy
kv3_pv_v2e already has a row (fb1910d6) -> refused; wrong die (QC for a KV unit) refused; record of another database refused; fake record refused; missing index refused; newline in unit refused. Format: old 4-column rows still read by stage1_tally (columns 0-2 only); new rows have 7 columns (record, author, UTC).

## Mutation (bytecode off)
KILLED: duplicate allowed, no record, no db match, no index record, index check skipped, archive die accepted, short evidence, dry run writes, no backup, torn add, remove any die, non-atomic write, time column dropped, remove of a unit with no row.
SURVIVED: no flock (add), default author blank, torn row in remove, CLI --write forced true.

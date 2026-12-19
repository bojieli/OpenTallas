# PR #329 review (credit_repair.py plan, stacked on #327), 1218
Head reviewed: 0b672ad4c0dc19b4ffc111c99c10333c9e76ad38. VERDICT: APPROVE as a read-only planner, with one MEDIUM design finding to fix before COORD relies on the row it prints.
Method: archive of the head; 4 tests pass; CLI run on a private tree; no hub write.

## Read-only
- plan() and the CLI write nothing: run on an empty private coord (with lanes/, a missing index) the tree afterwards holds only lanes/ (nothing created); swap_allowed.append(write=False) no longer mkdirs or takes the lock (mutant "dry run takes lock/mkdir" RED). Without lanes/ the run stops at hub_coord.resolve and creates nothing.

## Findings
1. MEDIUM (evidence not tied to the database). The dry swap row always cites lanes/evidence/SIGNED-DRC-SWEEP2/markers/<unit>/result.json, whatever the sweep source was, and the writer only checks that this file exists and is non-empty. On the hub that file is a per-unit marker summary (report_markers / class counts) with no database sha, so for a unit with a newer repaired database the cited file may be the old database's result. For rows whose sweep came from S81-DRC-SWEEP-RESULTS.tsv or results-s81-other-lane.tsv a marker file may not exist: the plan then says "refused by the writer", which is safe but unhelpful. Cite the sweep results file itself (it carries the db sha and real count), or check the marker names the database.
2. LOW. A missing or unreadable --index is silently treated as no index: every unit then shows ENQUEUE (even already-indexed ones) and no row can be ready. Mutant survives. Say so in the message.
3. LOW. Only OK rows count: a FAILED-rcN row for the same database after an OK real-0 row is ignored (live results.tsv has 128 FAILED-* rows), so a later failed re-sweep does not stop the plan.
4. LOW. CoordError from hub_coord.resolve (a non-hub tree, no lanes/) is outside the try: a traceback with exit 1 instead of the one-line "credit_repair:" error.
5. LOW. Surviving mutants: "worse count wins" (test file order lets first-wins pass, put the worse row in the later file), sweep key not hex-checked, enqueue flags dropped from the printed command. The other 12 of 15 mutants are RED (current not skipped, stop ignored, unswept ok, non-OK rows, row before sweep, row before index, row-exists ignored, enqueue when indexed, tally db compare, malformed row skipped, dry run lock).
6. INFO. Enqueue command matches auto_export's CLI (enqueue SIGNOFF [--die] [--element]); --regate-supersede flags come from the wave file.

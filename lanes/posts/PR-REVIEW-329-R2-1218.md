# PR #329 round-2 review, 1218
Head reviewed: be5610aa6f43e4551fde37e5080db51b8260ed01 (stacked on #327 de796b1d). VERDICT: APPROVE (medium finding fixed; one surviving mutant left as a low).
7 tests pass. Private trees only.

## Verified fixed
- Evidence: markers/<unit>/result.json is cited only when its odb_sha256 equals the database; another database's result is refused (mutant RED). The live result.json files all carry odb_sha256 (208 of 208 on the hub), so the check will not over-refuse. With no marker file (S81 results-file sweeps) the cited path is the results file the sweep row came from (mutant "always the marker path" RED).
- Missing/unreadable index: now an error, exit 2, "refusing to plan" (run with --index /nonexist: rc=2; mutant RED).
- A non-OK latest sweep row stops the plan (the last row per database per file; failed-row-ignored and first-row-instead-of-last mutants RED).
- Hub-tree refusal: one clean line "credit_repair: NOT PUBLISHED -- the coord tree has no lanes/ directory", rc=2, no traceback (mutant RED). Nothing created in the coord tree.
- Still read-only: the dry swap row creates no lanes dir or lock.
- Previously surviving mutants: "sweep key not hex checked" RED, "enqueue flags dropped" RED.

## Remaining
- LOW: "worse count wins" still SURVIVES (first row wins passes): the test puts the worse count (3) in the file read first, so first-wins gives the same answer. Put the worse row in a later file (SWEEP_FILES order is other-lane, results, S81).
- Other mutants RED: current not skipped, stop ignored, row before sweep, malformed wave row skipped.

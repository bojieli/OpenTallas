# PR #359 round 2, head 4cd893ea00c5a5fa789b652e35f7ee4c6f27cd98 -- APPROVE (with follow-ups)

9 tests pass (path-limited archive; credit_repair taken from merged main for the #361 check). Hub read-only (scripts piped to python3 on intel2 via stdin).

## Replays (all fixed)
- [A real 8, B real 0]: pass 2 harvests B (real 0), res/<unit>/result.json and latest.json move to B. Was the round-1 blocker.
- Rows A,B,A: unit file ends on A (last row index), per-sha files for both.
- Failed push: not recorded (no results_markers.tsv), returned in `failed`, retried next pass and then recorded.
- An older pair retried after a newer one was harvested does not regress the unit file (A push fails first, B filed, A retried: latest stays B).
- real_first / repeated pair keeps its LAST row (lastrow mutant red).

## Layout vs merged #361 evidence_for
Fed a harvested tree (push replaced by a local copy of the same layout markers/<unit>/<sha12>/ + markers/<unit>/): evidence_for cites markers/u/<sha12>/result.json for the latest real-0 database B, for the older database A (which the unit file no longer names, previously REFUSED) and for a second unit sharing sha A. Layout and the odb_sha256 check match exactly (sha[:12] lower hex).

## Live hub replay (results.tsv 546 rows, 385 complete OK pairs, 350 units)
- 32 stale unit files (16 with a real-0 latest row), hosts epyc14 13, epyc7 10, epyc8 4, epyc10 3, epyc13 2; all latest rows have the host column.
- None of the 32 latest pairs is in results_markers.tsv, so all 32 would be fetched on the first pass (134 of 385 pairs are unharvested in total). They are fixed iff the host still holds that result.json (SHA MISMATCH otherwise). I cannot verify the host dirs (no outward ssh from the hub); expect that to decide the final count. Pairs already recorded keep no per-sha dir (backfill is not done); evidence_for falls back to the unit file, which is right whenever the unit file names it.

## Findings (non-blocking)
1. Permanent failures: a pair whose host result is gone or re-staged (fetch fails / SHA MISMATCH, e.g. the older of two databases on one host dir; S9 replay: host holds only B, A fails every pass) or an S81 results-file sweep with no host dir is retried every 120 s and makes `--once` exit 1 forever. Suggest a bounded retry or an explicit "unfetchable" record (with a tsv note) so a real failure is distinguishable.
2. latest.json stores a row index into results.tsv: if results.tsv is ever compacted or rewritten, stored indices become incomparable (a new latest may be treated as older). Store the row's timestamp column too, or recompute latest from results.tsv every pass.
3. A first pass pushes unit-level for every pair whose idx exceeds the (missing) latest.json, i.e. also units whose latest recorded pair is already on the hub; harmless (same content or newer).

## Mutants (13 run)
RED: unit-level always, real-0 skip, scp rc check, last-row-wins, per-sha push, unit-file copy, record file, sha check.
SURVIVORS: (i) `idx >=` instead of `>` (equivalent in practice); (ii) the ssh mkdir rc unchecked (tests cover scp rc only); (iii) the sorted() row order (the idx rule makes it behaviour-neutral); (iv) main() `--once` returning 1 on failure is untested (changed to 0 stays green); (v) the final results.tsv scp rc unchecked. Items (ii), (iv), (v) are claims in the PR text without a test: add three small cases.

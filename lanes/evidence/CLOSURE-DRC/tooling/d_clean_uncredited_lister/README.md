# PR (d): lister "clean (drc_truth real 0, short 0) but not credited"

Why: on 12-19, 16 repaired databases were at real 0 with 0 credited; 7 had waited since 12-13 with no table naming them
(hub lanes/evidence/CLOSURE-DRC/CLEAN-UNCREDITED-1219.tsv was built by hand from lane logs).
credit_repair.py cannot list them: its wave file needs a signoff.json and a record sha, which exist only after the re-sign.

## What to add: tools/autopilot/repair_ledger.py (read-only on the tally; ONE append-only file lanes/REPAIRED-CANDIDATES.tsv written only through the tool)
- `add --die D --unit U --db SHA256 --base SHA256 --host H --path P --truth RESULT.json --short SHORT.json --lane L`:
  refuses unless RESULT.json names odb_sha256 == --db and real_candidates == 0, SHORT.json has shorts 0, and --base equals the unit's
  counted sha in STAGE1-TALLY.tsv col 9 at that moment. Stores the sha256 of both evidence files and the image id.
- `list`: every row whose unit is still counted on --base (not credited): unit, db, age in days, and the furthest step proven from files:
  restored / gate5 / drc_truth / short / route_bind receipt (route_binding.json entry whose odb_sha256 == db) / signoff.json / exported (archive index) /
  sweep row (results.tsv judged) / SWAP-ALLOWED row. Rows whose unit now counts --db are CREDITED and drop out; rows whose base is no longer the
  counted sha are STALE (the unit moved on): shown apart, never silently dropped.
- `list --older-than 2d` exits 1 when any row exists: for the hourly write-up.
- stage1_tally prints one line: `REPAIRED, NOT CREDITED: N (oldest D days)`.

## Tests and mutations
1. add refuses real_candidates 1; refuses a result naming another sha; refuses shorts 1; refuses a base that is not the counted sha.
   MUTATION: drop each check -> its test red.
2. list: fixture with one credited (tally counts db), one stale (tally counts a third sha), one waiting 6 days -> the waiting row in the main table,
   the stale one under STALE, the credited one nowhere. MUTATION: compare against the wrong tally column -> red.
3. The denominator is checked: the fixture has 3 rows and the test asserts 1 + 1 + 1 (not only "waiting == 1").
4. Full publish path with one row (fleet rule 12-16: a PR adding a mark class runs the whole stage1_tally publish with a row of that class).

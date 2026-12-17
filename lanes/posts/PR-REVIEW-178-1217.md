# REVIEW-178 (Sonnet) -- PR #178 "record_drc mark", head cb3dabe3d3381e22fd73e02406f8e04e9347327f

VERDICT: REQUEST-CHANGES (small; the count is safe, the prose/numbers and two guards are not).

## What I ran
- Tests (PR tree, path-limited git archive): test_routed_tier + test_stage1_tally + test_tally_marks = 141 passed. NOT run: count/tally files beyond those three (the claimed 224).
- Hub dry run on a PRIVATE copy (intel2 /srv/opentallas-scratch2/claude/review-178; live ~/coord/lanes never written): lanes top-level files + autopilot/kit_wave*.json + the plan cache/index/tier_record_cache, run through the real routed_tier.py (all ~2,100 records) then stage1_tally.py, once with the PR tree, once with the same tree with the 3 PR files reverted to cb3dabe~1. COUNT_COORD_ALLOW_NONHUB=1 used.
- LIMITS of the copy: lanes/evidence, handoff, posts were not copied, so my base reads routed 754 / unscanned 754 instead of the live 818 / 85 (sweep files missing). Signed 413 and every signed split match live. The with/without comparison is exact (same inputs); absolute numbers are not the live ones.
- 11 source mutations (list below).

## (2) Does the count change? NO.
Normalized diff of the two published trees:
- STAGE1-TALLY.tsv: same 1078 rows, every pre-existing column identical on every row; only the new record_drc column differs.
- PUBLISHED-COUNT.txt: identical except run id, TOOLS shas, and the clean-routed line: "CLEAN ROUTED, NO MARK 263 -> 243 of 754 routed; UNMARKED SIGNED 230 -> 229 of 413" (HEADLINE repeats 263 -> 243). SIGNED OFF 413 (S81 118/HEAD 29/QC 177/KV 89), ROUTED 754, the alternative signed totals, the 191-type DRC FAIL lines, three-number table: all identical.
- COUNT-CHANGES.tsv identical after stripping the run id (writer unaffected).
- STAGE1-SUMMARY.txt and MARKS-TO-CLEAR(-SUMMARY/-PROGRESS) gain the new class; "SIGNED, NO MARK" 230 -> 229, "SLOT NOT CHECKED ... clean routed" 261 -> 241.

## Findings
F1 (claim wrong): "expected live effect 187 fewer clean routed, no mark". Measured: 20 fewer (263 -> 243), not 187. 220 rows carry the mark (S81 163, KV 34, QC 21, HEAD 2) but 200 of them ALREADY carry another mark (140 die_obligation, rest router_drc/others), so only 20 are newly marked (14 real-candidate, 6 NOT MEASURED; 19 of 20 are unsigned). Signed units with the new mark: 19 (17 also carry die_obligation); unmarked-signed moves by 1. The PR text and the test comment should say ~20, and that the mark is mostly redundant with die_obligation (103 of 144 "real" rows have it). (Caveat: my copy lacked evidence/, which feeds some marks, so the live number could be somewhat different but cannot approach 187 unless 167 existing marks vanish.)

F2 (the 497 no-section records): NOT marked. All 220 marked rows have a drc_truth section; none of the others carry the mark (no row outside stage1=yes has it; test covers no section / non-dict). Good.

F3 (mislabel, NOT MEASURED): 48 of the 220 rows (S81 37, QC 7, KV 3, HEAD 1) read "record DRC rule FAIL: NOT MEASURED (absolute DRC count did not run: CalledProcessError / PermissionError ...)". These come from count_rule holding a "NOT MEASURED ..." string, so they take the FAIL branch and the class name "record-DRC-rule FAIL", up to 313 chars with a docker command line inside. The PR's own "record DRC rule NOT MEASURED" branch (no count_rule) matched 0 live rows, and the test pins only that unreachable text. Marks-to-clear then says "real DRC candidates" in the fix text for rows that are infrastructure failures (rerun, not repair). Fix: classify count_rule startswith "NOT MEASURED" into the NOT MEASURED text (or its own class "record-DRC-rule NOT MEASURED", re-run route), shorten the error, and add a test using the live string. Also 28 rows are "router DRC N of ? markers" (duplicates router_drc column).

F4 (double counting): per-class MARKS-TO-CLEAR counts a unit once per class by design, so a unit with record_drc + die_obligation is in both rows (220 new + the 338 die-obligation); the total-of-classes rises by 220 while distinct marked units rise by 20. The 191 "signed with DRC FAIL" / STRICT-DRC / alternative totals do not read the new column (identical in my diff), so no double count there. Make the PR text say so.

F5 (inert guards, mutation survivors): 
- stage1_tally.apply_aliases `record_drc=rep.get(...)` removed: 141 tests still pass (no alias test). Live run had 0 ALIAS rows so I could not exercise it either. Reading is correct by inspection (record/odb come from rep, so rep's record_drc is the right one) but unguarded.
- routed_tier.COLS "record_drc" removed: 141 still pass. The live --rate-row path hands dicts straight to stage1_tally.write, so only the `stage1_tally.py --tiers` CLI/TSV route loses the column (that route I did run, it carried the column). Add a to_tsv round-trip assertion.
Both are cheap to add.

F6 (minor): is_marked now includes record_drc, so every "clean routed" variant (slot-strict, old-basis, signed-no-mark) moves; the PR says "only clean routed no mark moves". True of the headline but not of those lines.

## (3) Disarm check
No other gate reads record_drc: tiers, signed, routed(viewable), count-changes writer, alternative signed totals, 191 counts, die_obligation all byte-identical. tally_marks.apply resets COLS then restores record_drc only for stage1==yes rows (no marks on unrouted rows: 0 found). The reset fix is real: removing it fails a test (M6).

## Mutations (tests = the 3 files, -x)
M1 mark always -> red; M2 routed_tier no record_drc field -> red; M4 tally row copy removed -> red; M6 apply keeps field removed -> red; M7 MARK_COLS entry removed -> red; M8 mark_classes branch removed -> red; M9 fix-route key renamed -> red; M10 FAIL-text branch removed -> red. SURVIVED: M3 COLS entry in routed_tier, M5 alias copy (F5). (M1b "truthy instead of is True" is equivalent on the fixtures: no test with count_rule_ok=1 or "yes".)

## Not done
Live publish / live lanes run (forbidden); evidence/ dirs not in the copy (so sweep-based lines differ from live in absolute terms); the 224-test claim; a live alias row. Private copy left at intel2:/srv/opentallas-scratch2/claude/review-178 (about 20 GB of partial coord/autopilot from a mistaken rsync I killed by exact pid; ot-delete refuses for 15 min after write, delete after that).

---
# ROUND 2 (REVIEW-178, Sonnet) -- delta cb3dabe3 -> f71debc7391db570bf892e97535200973a336352

VERDICT #178: APPROVE (count unchanged; the five round-1 findings are addressed; remaining notes are non-blocking).

Method: path-limited git archive of the 7 autopilot files at f71debc / 915946f; private scratch intel2:/srv/opentallas-scratch2/claude/review-178b (659 MB: lanes top-level files + the 52 evidence top-level files (7.7 MB) + plan cache/index; NO autopilot/ rsync; live ~/coord untouched). Real routed_tier.py over all records, then stage1_tally.py: BASE (cb3dabe~1) vs f71debc. Tests: 149 passed (routed_tier, stage1_tally, tally_marks, stage1_alias). NOT run: the full 224-file suite; a live publish.

Dry run (same inputs, with/without):
- Every pre-existing STAGE1-TALLY column identical on all 1078 rows; only record_drc is new. PUBLISHED-COUNT.txt differs only in run id/tools line and the clean-routed line (263 -> 243 of 754; UNMARKED SIGNED 230 -> 229; headline repeats). Signed 413, routed 754, three-number table, alternative totals, DRC-FAIL lines identical.
- Classes: 'router DRC N' rows now unmarked (0 left, F3 fixed). NOT MEASURED is its own class record-DRC-NOT-MEASURED (check-only), 48 rows, text <= 43 chars, no docker line (TimeoutExpired 19, PermissionError 15, CalledProcessError 14).
- My copy: 192 rows carry the column (144 FAIL + 48 NOT MEASURED); newly marked 20 (14 + 6), 1 of them signed. The author's live figures (164 carry, 17 newly, 0 signed) do NOT reproduce exactly on my snapshot (index from 22:05, no evidence/ subdirs): 14 vs 11 FAIL-newly, 1 newly signed vs 0. Same order of magnitude and the same direction; I cannot confirm "17" or "0 signed" exactly. Please state the live numbers as measured by the real publish, not as a promise.

Guards (round-1 survivors) now caught:
- apply_aliases record_drc copy removed -> red (test_an_alias_member_carries_its_representatives_record_drc_mark). 0 live ALIAS rows, so unit test only.
- routed_tier COLS entry removed -> red (to_tsv round-trip).
- router-DRC suppression removed -> red; NOT MEASURED prefix branch removed -> red; prefix-strip removed -> red; class split removed -> red.
- SURVIVOR: the [:60] truncation of the exception text (set to [:600]) -> still green. Harmless (live max 43) but unguarded; add a test with a long exception name.

Non-blocking: record_drc is still redundant with die_obligation for most rows (130 of 144 FAIL rows already marked), so the marks-to-clear class total (+192) overstates distinct units (+20).

---
# ROUND 2 -- #183 (915946f8b641b2c19001e5422e9cd120d8533814, one commit on top of #178 f71debc)
See PR-REVIEW-183-1217.md.

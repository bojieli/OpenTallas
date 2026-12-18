# Delta review: #259 (fixes) and #261 (makes main green) (12-18)

Read-only; synthetic data; nothing merged, pushed, commented or published.

## Heads (gh + forced fetch)
- #259 827cad17f8007ffa5648edce0478de1d8292ab31 (OPEN; base 3149c289, which still equals origin/main for tools/autopilot: main is 468d3ac, one unrelated dsdv_rebuild_kit commit)
- #261 8b8403af29aad6d069eeeb585fc8ed726548e0ed (OPEN; same base; files count_inputs.py, hub_coord.py, test_stage1_tally.py)

## What ran
Path-limited archives (tools/autopilot + deps) of main, base, and both heads, scratch dir only (deleted). 3-way diff3 merges onto main: #259 alone, #261 alone, both. 0 textual conflicts in any file.
- main (before): test_hub_coord::test_every_published_input_is_required is RED (reproduced last review).
- #259 alone: 398 passed, 1 failed = that same main failure (not #259's).
- #261 alone: 399 passed, 0 failed. The test that was red on main is now green on the head.
- #259 + #261 merged on main: 407 passed, 0 failed (test_stage1_tally, test_tally_marks, test_hub_coord, test_count_alarm, test_count_hourly, test_routed_tier, test_stage1_alias).
- Extra tests of mine (real S.write, merged tree): 5 passed (below). 34 mutants.

## #261 -- APPROVE, head 8b8403af29aad6d069eeeb585fc8ed726548e0ed
- UNIT-LEFT-ACK.tsv and evidence/COUNTED-BYTES-GONE.tsv are in REQUIRED_LEDGERS, count_inputs.INPUTS and SHRINK_EXEMPT, each exempt entry with a reason string (the "every optional/exempt has a reason" tests pass).
- Hub publish with either file absent (real S.write on a seeded tree, one file unlinked at a time): CoordError "NOT PUBLISHED -- 1 required count ledger(s) missing", WHICH: the file name, WHERE: the lanes path, EXPECTED: the full path to exist; PUBLISHED-COUNT.txt is not written. Clear. The files must exist on the hub before promotion, as the PR says (the author creates lanes/UNIT-LEFT-ACK.tsv; evidence/COUNTED-BYTES-GONE.tsv exists header-only).
- Zero-byte, comment-only and header-only files pass Gate A and, being SHRINK_EXEMPT, do not trip the collapse gate when they shrink from 5 rows to 0 (tested through two consecutive publishes). SHRINK_EXEMPT is right for both: acks are deleted when the plan id is restored; the gone-list is header-only by design.
- Mutants (8): one of each removal from REQUIRED, INPUTS, SHRINK_EXEMPT for both files, plus Gate A disabled: all KILLED (by the partition/exempt/missing-ledger tests).
- Notes (non-blocking): (a) the test edit replaces the publish-path assertion "writer creates the file header-only" with "seeded file untouched"; because the file is now required, the create branch in ensure_bytes_gone_file can no longer be reached from a publish (Gate A refuses first). It is still tested directly in test_tally_marks; consider noting the create branch is now belt-and-braces. (b) Publishing on a hub where UNIT-LEFT-ACK.tsv is not yet created will refuse: promotion order matters, as the PR states.

## #259 -- APPROVE, head 827cad17f8007ffa5648edce0478de1d8292ab31
My seven findings from the first review:
1. HIGH malformed db_sha12 wildcard: FIXED. Only blank and '-' are wildcards; anything else (6 shapes tested: 'abc', 11 chars, upper-case, non-hex, 16 chars, spaced) refuses the row and logs "1 refused row(s)"; the unit stays marked. Mutants "lax regex", "upper-case accepted", "not logged": all red.
2. MEDIUM counted column: FIXED. Only rows whose column starts with `counted` (regex `counted\b`) except; 'arm (not counted)', 'unrouted', 'not the cited database', '' and 'not counted' except nothing; the live values you listed ('counted (baseline route)', 'counted at stage 1 (cited db)', 'counted') all except. Mutants "column ignored" and "search instead of match": red.
3. MEDIUM die '-' / short rows: FIXED. die '-' or blank is a wildcard; rows under six columns are refused (and logged when their layer is M10/M11); mutants red.
4. LOW NET line below M10/unparseable: answered by COORD as intended; now pinned by test (rows at 'M9' and '-' owe no reroute; the grant takes an excepted unit out of the NET subtraction).
5. LOW NET-line test: FIXED; "net_line not on shared reader" is now red.
6. LOW DRC-PROVEN-SERIES.tsv: now in count_inputs.INPUTS and hub_coord OPTIONAL_LEDGERS (reason given); the partition test passes; mutant dropping it from INPUTS is red.
7. Main red test: handled by #261 (this PR alone still shows main's failure; both together are green).
Re-run of my 18 mutants + 8 new: 25 of 26 killed. The one survivor, "header row 'unit' read as a row", is equivalent (a bare 'unit' row has a non-numeric layer and is skipped anyway; the real header is a comment).
Remaining notes (info): the ARM rows written by m11_exception.py never except now (by design: they are not counted); per-day lines still do not flag day gaps; per-day lines in PUBLISHED-COUNT.txt sit at the end of the file (as before); out-of-repo readers of STAGE1-SUMMARY line positions were not checked.

## Combined
No conflicts; merge order free. Merge #261 first (or both together) so main is green; #259 alone leaves main's pre-existing red test.

## Verdicts
- #259 827cad17f8007ffa5648edce0478de1d8292ab31: APPROVE
- #261 8b8403af29aad6d069eeeb585fc8ed726548e0ed: APPROVE (create the hub UNIT-LEFT-ACK.tsv before promotion)

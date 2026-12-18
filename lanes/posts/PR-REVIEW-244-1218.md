# PR #244 review (independent, read-only) 2026-12-18
Head ad493428a934a73caccddde116eb12992a9fcca3, state OPEN. Files: tally_marks.py, stage1_tally.py, test_tally_marks.py.

## VERDICT: APPROVE (with 3 non-blocking follow-ups)

## Attack 1: does (c) change live DRC proven 122?
No. I loaded the live STAGE1-TALLY.tsv (1078 rows, copied from intel2 lanes) plus the 4 live sweep files and ran set_sweep and drc_state with the router rule on and off.
Active signed rows (410): rule on = rule off = proven 122 / unknown 81 / fail 207. All stage1=yes rows: 122/583/220 both ways.
No row has sweep real=0 with an unbound router (zero "UNBOUND" rows). Signed rows: drc_router '0.0' on 442, '' on 62; the 62 blanks all have no real=0 sweep hit, so none lose proven.
In the live path items come from a TSV (csv.DictReader), so drc_router is a string ('0.0'), and router_bound's string compare is right.
Trap, not live: router_bound uses `(v or "") in ("0","0.0")`. Numeric 0, 0.0 or False gives UNKNOWN (falsy -> ""); I confirmed it. If any caller feeds numeric rows (in-memory records from routed_tier / record_meta carry int 0), every proven unit silently drops to unknown. It is dormant today. A COUNT-CHANGES row would not explain it. Suggest `str(v).strip() in ("0","0.0","0.00")` or float() parse.
Sign-off definition (timing pass + DRC 0 + routed export): requiring router DRC 0 matches it; the old rule (sweep 0 alone) was the looser one. Fixtures: the only edit is drc_router='0.0' in row() and two dicts, which mirrors the live shape; M8 (rule off) turns a test red, so the rule is tested. Not hiding a regression: no live unit is proven by drc_truth real=0 with a missing drc_router.

## Attack 2: caveat column parse (probe3 on synthetic files)
- caveat in col 5+ exact match: advisory, fam_drc set, drc_state unknown. OK. CRLF OK (splitlines). Header/comment rows ignored (sha not 64 hex).
- caveat in column 4 (count slot) is not a row at all; harmless.
- Row with token AND a judged row for the same sha in another file: judged wins; with equal counts no conflict, state proven, fam_drc still shown. Defensible but note it: a caveated tool row never vetoes a judged row.
- Token only matches as a whole tab column. "foo,caveat=UNJUDGED_EOL" or a trailing-space column is NOT caveated and counts as judged (state proven). Fragile, low.
- Live data: zero rows carry the token in any live file (FAM file is advisory by name; its col 10 is free text). Feature is dormant live.
- Caveat row with count>0 and no judged row gives unknown, not fail. Fine.

## Attack 3: conflict detection
- Equal counts in two files: no warning. OK. Different counts: warns, line in PUBLISHED-COUNT. OK.
- Formatting 0 vs 00: compared as ints, no warning (fine).
- GAP (medium): duplicates with different counts INSIDE one file are not detected (`seen[sha][name]` is overwritten; later row silently wins; I confirmed 0 vs 7 in results.tsv gives no conflict, SWEEP=7). Live has 27 repeated shas in results.tsv, all agreeing today, so no live effect, but the original silent-later-wins hazard remains per file.
- Warning text says "the later file wins" but a judged file always beats a caveat/FAM file, and file order is other-lane, results, S81 (S81 beats results.tsv, opposite of the code comment "prefer main over mirror"; pre-existing).
- A FAM (advisory) 0 vs judged 3 raises a conflict warning though the FAM value cannot win; noisy but harmless and arguably useful.

## Attack 4: publish path / stderr
Ran the real S.write (test helper _publish) on synthetic rows: caveat-0 row, router 3.0 row, router '' row, sweep 0 vs 4 conflict row. Warning went to stderr, PUBLISHED-COUNT.txt contains the SWEEP CONFLICTS (EXTRACTED) line and the FAM-RECORD-DRC UNJUDGED line, STAGE1-SUMMARY written, no exception. The 122 tests in test_tally_marks.py + test_stage1_tally.py pass (needs tools/explorer/tools, tools/die_plan, tools/fleet on the path).

## Attack 5: mutants (my own, 13 valid)
RED: M1 token ignored; M3 only col 5; M4 caveat also into _SWEEP; M5 FAM-by-name removed; M6 conflict detection off; M8 router rule off; M9 empty router accepted; M10 db_verified PASS ignored; M11 conflict line not published; M12 conflicts not cleared on reload; M13 fam_drc disabled.
SURVIVED: M7 (stderr warning print removed): the stderr claim in (b) is untested. M2 (search c[3:]) is equivalent (c[3] must be digits). My M14 was invalid (NameError), disregard.

## Ranked findings
1. (low-med, latent) router_bound false for numeric 0 / 0.0: harden against non-string.
2. (medium, non-blocking) same-file duplicate shas with different counts not reported.
3. (low) stderr warning untested (M7 survives); add capsys assertion.
4. (low) caveat match is exact-column only.
5. (nit) "later file wins" message / order comment inaccurate.

## Ran vs not
Ran: live-copy count comparison, parse/conflict probes, S.write synthetic publish, 122 tests, 13 mutants. Not run: the full live publish on intel2 (read-only copies only), no push/merge/comment. Scratch dir deleted.

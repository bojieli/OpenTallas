# MUTATION-CHECK 1221 (lane MUTATION-CHECK, COORD)

Method: PR squash commit exported with `git archive` from the hub repo copy (intel2 ~/OpenTallas, origin/main de608a3882e) into a private scratch dir, tools/die_plan + tools/autopilot + tools/fleet + the few support dirs the tests import. Baseline = the PR's own tests. One minimal mutation per guard condition in the SOURCE (drop/invert), tests rerun, file restored via `git checkout`. RED = tested, GREEN = INERT. No host or docker needed. Nothing pushed, no live tree touched. Mutants are single-clause; a few GREEN ones may be semantically equivalent (marked "maybe equiv").

| PR | Commit | Guards mutated | RED (tested) | GREEN (inert) |
|---|---|---|---|---|
| #452 signoff stale PG extractor / pre-RECT scanner | 6058e69e4fd | 16 | 14 | 2 |
| #427 m11_exception --final-host | ecebb6c8ee5 | 23 | 12 | 11 |
| #431 m11_exception legacy-M12 arm | 970d804b208 | 33 | 15 (+0 for whole-L1) | 18 |
| #289 ot_delete_guard fd scan / -xdev | af884c684e5 | 4 | 4 | 0 |
| #414 plan_gate_pre reader-hop gate >405 um | 8dde0fd9c41 | 21 | 16 | 5 |
| #428 die_fit_row candidate check | bda3a013a3b | 9 | 7 | 2 |

Baselines: #452 365 pass (4 tests in test_stage2_close.py fail on this workstation because the disk is 96% full, unrelated, deselected); #427 158 pass; #431 185 pass; #289 61 pass; #414 60 pass; #428 48 pass.

## #452 (signoff.py:~L? PG pin, short_scan_tool, current_short_scan)
RED: SHORT_SCAN_SCANNER_VERSION 3->2 (14 fail); tcl sha pin check dropped (5); stale verdict always FAIL (3); stale die_obligation_only=False dropped (3); reason text (2); short_scan_tool literal-version check -> True (2); override-only candidate list (8); current_short_scan int-type check (1); version compare (7); fresh-run boundary check dropped (7); stored-scan reuse version check dropped (11); PG reuse odb_sha256 check dropped (2); PG reuse tcl_sha256 check dropped (2); odb_short_scan SCANNER_VERSION 3->2 (17); pg_connectivity tcl_sha256 stamp dropped (3).
GREEN: (a) `stale["verdict"] = "FAIL" if blocking or result verdict FAIL else "NOT RUN"` replaced by always "NOT RUN": a measured blocking defect is silently downgraded to NOT RUN and no test notices. (b) `stale.pop("finding_verdict")` dropped: a stale-extractor result keeps its finding_verdict.

## #427 (m11_exception.py relay_final, counted_args, main)
RED: digest mismatch between hosts (8 fail); file set 4_cts/5_1_grt (3); unique hub row (1); hub stage1 == yes (1); record sha == hub record (1); record stage==1 / name / max_layer M11 / kit / odb (1 each); dst.sha256(final)==db (1); relay_db used for counted hash (1).
GREEN: unit == basename(kit); dst.host non-empty; dst.host != src.host (relay to the SAME host accepted); missing source digest (None == None accepted, maybe equiv only if both missing); missing raw/tally check (maybe equiv, later parse raises Refused); inputs.odb_sha256 == db; db 64-hex fullmatch (maybe equiv); `--final-host` requires --counted; `--final-host` refuses --provisional; only-M11 layer check; hub tally comment-line filter (maybe equiv).

## #431 (m11_exception.py legacy_m12_arm and CLI)
RED: one historical hit (L2a); row layer is M12 (L2c); counted text (L2d); db sha prefix matches pin (L2f); unbound row (L2g); duplicate token check (2); OLD-STACK exact candidate (L4a); expiry validity / expired / extended (L5b,d,e); byte-exact dry-run binding (L5f, 2); --reviewed-row required with --write (L6c); same-type check (L6e); `also=()` clear (12); note added to row (L8).
GREEN: the ENTIRE first validation clause (the `raise Refused("LEGACY", "need a full OLD-STACK SHA256 ...")` was replaced by `pass` and 185 tests still pass): pin 64-hex, row[1]=="M11", provisional text, die non-empty, no --db, row[0]==arm, arm!=typ, unit_tokens, normpath, all 9 clauses; also len(hits[0])==len(COLUMNS), die equality in cited-db row (hits[0][5]==row[5]), OLD-STACK `or r[2]==typ` second selector, missing reviewed expiry, expiry round-trip format check, CLI --provisional required, CLI --db refused, CLI write+dry_run, `--reviewed-row` without `--legacy-m12-sha256`.

## #289 (tools/fleet/ot_delete_guard.py kit_consumer_refusal)
RED all four: fd-scan holder inside target (1 fail), fd-scan holder above target (1), `-xdev` in find -inum (1), fd scan run whether or not the walk was cut off (1). The PR text claim (mutants turn tests red) holds.

## #414 (adv_c2_reach.reader_gate / reader_hops, plan_gate_pre, gate_policy, ot_build)
RED: over-limit-only skip; worsened-hop = FAIL and new-hop = FAIL (P2,P3,P3b); unchanged-type skip; scope filter in reader_gate; non-finite hop raise; 405 um threshold (2x limit turns 9 red); origin chain; stage hops; ADV-C2-REACH in BLOCKING_ADV (6); keep_identical; baseline precedence; implicit base resolution; baseline passed to gate (9); ot_build OT_PLAN_REMAP_BASE env into bind.py.
GREEN: non-finite BASELINE hop check; fail-closed `except Exception` appending FAIL ADV-C2-REACH-UNCHECKED (replaced by pass: a crash in the gate lets the plan through); `if how.startswith("FAIL "): raise` after implicit-base resolution; `$OT_PLAN_REMAP_BASE` as reach base (dropped); `_SCOPE` passed to reader_gate from plan_gate_pre (replaced by None). Note: results/reader_reach_1220/baseline.tsv content (2728 rows) not validated by these tests.

## #428 (die_fit_row.py fit_verdict, is_candidate)
RED: interior-pins regex fullmatch (3 fail); isinstance(e,str) (1); row field count (2); status whitelist (3); db/rtx_db present (1); key sha256 for fleet schema (1); exact fleet header equality (2).
GREEN: duplicate-header refusal; "sha256 column present but header not the exact fleet schema" refusal (maybe equiv unless a header holds both sha256 and odb_sha256).

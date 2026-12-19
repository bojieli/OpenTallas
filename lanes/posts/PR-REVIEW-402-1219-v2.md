# PR-REVIEW-402 (1219) -- m11_exception: same congestion iterations (P20) + #398 nits
Round 2. Head reviewed: c1d55bee1c7f4b06505db9a711c1765e28796d2a (round 1: 518567bb00d3, REQUEST CHANGES). Merge-base with main 39cd645b9424; vs merge-base the PR is exactly 2 files (m11_exception.py, test_m9_run_receipt.py).

VERDICT: APPROVE at c1d55bee1c7f.

Round-1 findings, all fixed:
- `log11` is now a required positional parameter of check_m9_same_base, and `if not log11` refuses (M9-PAIR) on every path; the check no longer silently skips.
- Callers: build_row waiver path (m9_stop_cite), build_row fail path (m9_fail_cite) and strict_status all pass the M11 log; grep over tools/ (py, sh) finds no other caller of check_m9_same_base / m11_exception.build_row (stack13_postgen, tally_marks, ot_m12_hold, gen_phys only read the ledger or constants). No caller is newly refused.
- Mutation, 15 mutants on the new code against test_m9_run_receipt.py: 15/15 RED. Includes the previously surviving ones: waiver path with log11="" (RED, the earlier claim is now real), waiver path with the wrong log (M9 cite as log11, RED), loosened `startswith("global_route")` (RED), plus mandatory-check dropped, never compared, inverted, unreadable never/both, no-option=0, default 30->10, fallback dropped, fail path without log, status without log, M9 read from M11 log, first-line-wins.
- Tests: base (merge-base) 655 passed, 7 failed, 2 skipped, 1 error; head 666 passed, same 7 failed, 2 skipped, same 1 error (+11 new). Failing set identical (the 7 are test_cons_kit failures plus the teardown error test_an_unlistable_arm_dir_admits_nothing, present at base; my narrow archive checkout may cause the cons_kit ones). Files run: test_m9_run_receipt, test_m11_exception, test_m11_exception_provisional, fleet/test_m11_ledger_snapshot, test_tally_marks, test_stage1_tally, test_noprog_plateau, test_noprog_design_fail, test_stack13_postgen, test_cons_kit.
- Real t7 (M9 10 vs M11 15) has no hub pair row; covered by the synthetic tests (stated as such in the PR). From round 1: the real hub t29 pair passes with 10 vs 10 and no new status FAIL against base.
Residual (non-blocking): the sibling `in_kit = cpath.startswith(kit9.rstrip("/") + "/")` (line ~617) is unguarded by a test; pre-existing.

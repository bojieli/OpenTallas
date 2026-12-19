# PR #389 review, head ecd67fcf22e149cd9a1390bac65047ba67041177 -- APPROVE (setup-side test gaps; one behaviour note)

Files: stage2_close.py gain() (+20 -1), test_stage2_close.py (+61 -3).
- Suite at base a8a46c35 vs head, path-limited archive (tools + physical/common_flow + rtl/common, python 3.10.12; no outward ssh to a py3.14 host from here): base 93 passed / 0 failed, head 97 passed / 0 failed. So the "18 failures" are artifacts of the narrower sparse checkout, not code; I could not reproduce them, and there is no failing set to compare.
- Order: gain() runs the "passed gate must still pass" refusals FIRST (setup/hold passed before and fails now -> False), then sum_better, then count rules, then the new rule; the DRC/short keep check is record_keep(keep, why, so, so2) in the caller AFTER gain and can only veto. Unchanged.
- Rule as written: keep iff setup worst and hold worst are each not worse beyond eps (0.5 ps) and at least one is better beyond eps, and for any dimension whose failing-end count rises the dimension's own worst improved beyond eps and its total violation is not larger (beyond eps). coll_core pads (-433.02 -> -442.80) stays restored (worse beyond eps; test).
- Mutants of the new block (14, run on the gain/keep_rule/sum_better tests): RED: hold-worse tolerance widened, both comparison flips, "at least one better" removed (>=), better-on-setup-only, or->and, total clause removed, total sign flipped, total tolerance widened to 50, worst-improve clause weakened, hold more_ok removed. SURVIVORS (setup side untested): (a) setup worst may worsen by up to 5 ps (sa >= sb - 5.0) with all tests green; (b) more_ok for the SETUP dimension removed (a rising setup end count with no worst improvement or a larger total passes untested); (c) sign of the setup total (GS - s instead of s - GS). Add three tests (setup mirrors of the hold ones) before relying on the setup side.
- hd_st_m default: previously needed --accept-sum-better (hold-only: worst hold better, total hold violation better by eps, setup ends not more; setup worst could worsen). The new rule is stricter on worsening (both worsts not worse beyond 0.5 ps) and weaker only on the total (not larger, instead of strictly better beyond eps): a step that leaves the hold total equal but raises hold ends with a better worst is now kept. It does not keep anything that worsens a worst slack beyond eps. The tolerance is per step, so repeated 0.4 ps worsenings of one dimension can accumulate across steps while another improves; the old count rules had the same eps.
Scratch deleted; no hub writes.

## Re-check at head 9ffb2560e4040a7981c3a8e6efaa4b9f449cc7ec -- APPROVE

(Re-check by a second reviewer; the review above is the first reviewer's and is unchanged.)

- Tool unchanged: `git diff ecd67fcf22e..9ffb2560e40 -- tools/die_plan/stage2_close.py` is empty. The only file changed between the two heads is `tools/die_plan/test_stage2_close.py` (+28).
- Suite at this head, path-limited archive (tools + physical/common_flow + rtl/common): `test_stage2_close.py` 100 passed, 0 failed.
- The three survivors of the first review, each applied to the source and run against the gain / keep_rule / sum_better / setup tests (22 tests, green at the head):

| Mutant | Result | Killed by |
|---|---|---|
| (a) setup worst may worsen by up to 5 ps (`sa >= sb - 5.0`) | RED | `test_keep_rule_setup_may_not_worsen_beyond_the_noise_tolerance` |
| (b) `more_ok` for the setup dimension removed | RED | `test_keep_rule_more_setup_ends_need_a_better_worst_setup` |
| (c) sign of the setup total flipped (`GS - s`) | RED | `test_keep_rule_more_setup_ends_need_no_larger_setup_total` |

- The three tests are not vacuous: the first asserts both sides (3 ps worse restored, 0.3 ps worse kept); the third asserts keep with the exact text `totals setup -35.00 -> -6.00` and restore for the larger total.
- Controls: setup-not-worse dropped, setup total not compared, hold `more_ok` removed, new branch disabled: all RED.
- Two narrower variants of mine still survive (low, not blocking):
  - setup tolerance widened to 1 ps instead of 5. The test's worse case is 3 ps; nothing sits between 0.5 and 3. For steps whose hold end count does not rise, the older per-dimension branch already allows the other dimension 2 ps, so the difference only shows when hold ends rise.
  - setup `more_ok` without "its own worst must improve". The end-count test (same worst, one more end) is also refused by the total clause, so the worst clause is not isolated on the setup side. A case that isolates it: before `[-60, -59]`, after `[-60, -42.5, -42.4]` (more ends, same worst, smaller total) must be restored.

Scratch deleted; no hub writes; nothing merged.

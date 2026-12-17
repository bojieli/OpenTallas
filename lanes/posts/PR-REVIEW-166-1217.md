# PR-REVIEW-166-1217 (REVIEW-166, Sonnet) -- PR #166, head 5cd3748c38ee (verified with gh; base = current main 6ce99f7f130d)

VERDICT: APPROVE. Two follow-ups are recommended, one of them before the pair image is next recompiled. Neither is a defect in what the PR claims. Nothing was merged, pushed or commented.

## What I ran
- I archived path-limited trees (tools, the kv bind and ectlk_q dirs, common_flow, rtl/common, bound_b3; about 1.1 GB, deleted at the end) for the head and for main.
- The shared bind output on epyc10 was readable read-only.
- Two items were not run: a full bind of any type from the repo tree, and any bind of the other 11 hg types. Both are marked unverified below.

## (1) Diff
- `bind.py` regen_params: when the hook error `is_pair_stale`, `param_pending_rules.apply_pending` runs. Its params feed the existing change/derive loop, and the status string and `param_pending["applied_independent"]` are recorded.
- `bind.py` `_emit_type_files`: `core_const_check.check_bound_text` appends `CORE_CONST_MISMATCH` errors.
- The diff to the shared `bind.py` is 25 added and 3 removed lines. It is one hook, not one line, but it is small and confined.

## (2) ECTL law against the RTL
- **The law matches.** The header of `cores/harden/ectlk_q/qkd_ectl3_kiss_st_cols.sv` says: "kv_regen RESPONSE_LAT = 8 + krq + krs, QK = max(34, RL + 11)". The core guard is `QK_ISSUE_AGE != CORE_QK(37) || RESPONSE_LAT != CORE_RL(26)`. 8 + 6 + 12 gives 26, and max(34, 37) gives 37.
- **26/37 reproduced on epyc10.** I read `/srv/opentallas-scratch3/claude/KV-HG-V3/out_bind/param_regen.json`:
  - krq is {6,7} and krs is {11,12}. Each frame's 8 + krq + krs equals 26, so there is one value for 32 frames.
  - All 128 entries went from asbuilt 80/91 to bound 26/37.
  - The bound RTL reads `qkd_ectl3_kiss_st_cols #(.HXK(15), .MUT(0), .QK_ISSUE_AGE(37), .RESPONSE_LAT(26))`.
  - `bind_errors_all` is PASS with 0 errors, and the only advisory is the pair-image PARAM_REGEN.
  - The bind rc is 0.
- **The rule is not independent code.** `param_pending_rules` imports `kv_regen.py` and reuses its `_legs`, `_one`, `LANDING_SEG` and `qk_issue_age`. It is a re-invocation of the existing law, not a second implementation. The numbers agree, but the "independent" wording in the docstrings overstates it.
- **Which types change.** The rule only acts when:
  - the hook error is a stale pair image, and
  - the bound cells contain `qkd_ectl3_kiss_st`.
  - In `plan_row_KV-AREA-C5` (partition_types) those are the 12 hg types: kv3_hg, kv3_hg_v1 (3 variants), kv3_hg_v1p2, kv3_hg_v1p3 (3 variants), kv3_hg_v1p4, kv3_hg_v1p5, kv3_hg_v1p6 and kv3_hg_v3.
  - kv3_hgi* has no qkd_ectl3_kiss_st in the plan, so the rule is a no-op there. Hubs, io, pc, pv, phy and sys also have none.
  - All 12 hg types use the ectl_q hard cores whose guard requires 37/26. A bind with 80/91 could never pass gen_lint against the current cores.
  - So each of the 12 only moves from a failing 80/91 to the 26/37 the hardened cores accept. I found no counted type whose generated parameters change for the worse.
  - Unverified: I only ran the stale-pair bind for kv3_hg_v3 (the author's output). I did not bind the other 11 types.
  - Unverified: I do not know which hg types are counted.

## (3) The "11 regressions the author fixed"
I did not find a list of 11 regressions. Their test expectations are the 11 mutations the author reports. My own 16 mutations are in section 5.

## (4) Skip when there is no base tree
- `getattr(self, "base", None)` is never false in a real Binder, because `regen_params` already does `Path(self.base)`. The skip only applies to stub binders in unit tests.
- Real silent gaps in `core_const_check`, all shown with a throwaway script:
  - A missing `physical/` directory under base returns [] with no error.
  - A multi-line `#( ... )` parameter list is not matched by `_INST`, so it is never checked.
  - Several files with the same stem are merged with the last one winning.
  - `OT_CORE_CONST_CHECK=0` turns the check off.
- These are false negatives, not false positives, and the existing gen_lint guard remains the backstop. I rate them minor.
- The wiring test `test_bind_emit_is_wired_to_the_check` is a source-string test. It does not execute `_emit_type_files`.

## (5) Tests
- **The 29 targeted tests pass on the head.** The counts are test_core_const_check 6, test_param_pending_ectl 4, test_bind_param_pending 3, test_bind_all_gaps 4, test_bind_wavefront 8 and test_kv_regen_qk_floor 4. The qk_floor file needs the bound_b3 fixture, which my sparse archive first lacked.
- **No regression against main.** I ran `test_bind*`, `test_kv*` and `test_regen_constants` on both main and head. Both give 60 failed, 858 passed, 9 skipped and 1 error. The failure and error lists are identical (diff empty). The 60 failures and 1 error are an artefact of my sparse tree: for example, `kv_boot_v36.py` is missing.
- **Mutations: 15 of 16 went red.** I broke each guard in the source and ran the 5 relevant test files.
  - Red, with the PR's own tests catching each one: RT without krs, no QK floor, per-frame disagreement check off, krs port filter, krq port filter, error swallowing, params dropped, stale gate off, early return ignoring pend_params, `applied_independent` record dropped, `CORE_CONST_MISMATCH` not appended, check disabled, compare off, CORE_ constant resolution off, and the `!=` regex operator.
  - Green (a gap): the branch `if KR is None: return None`. A die without `kv_regen.py` is untested, so the rule would crash instead of being skipped.
- **Not run:** the full gen_lint and the author's 11 mutations.

## (6) One-line diff to the shared bind
Not a one-liner, as above. On epyc10, `bind-rebase/param_regen.json` is the shared output from 12-14. It has no RESPONSE_LAT or QK_ISSUE_AGE entries, so the shared bind left them at the as-built 80/91. `out_bind` is the private output and carries the 26/37 entries. Reading both confirms the claim.

## Findings and follow-ups
1. **Latent trap, recommended before the pair image is next recompiled.** ECTL parameters are only set on the STALE branch. The unit's hook, `r8/kv_pv_col_regen_d24.py`, has no ectl, RESPONSE_LAT or kv_regen reference (grep returned nothing).
   - When the pair image is recompiled, as the advisory itself instructs ("recompile the pair image"), the hook succeeds.
   - Nothing then computes ECTL, so every hg bind goes back to 80/91.
   - `core_const_check` would then raise a blocking CORE_CONST_MISMATCH on all 12 hg types.
   - That is loud rather than silent, but it means the PR fixes the symptom only on the failure path.
   - Suggested change: run `param_pending_rules.apply_pending` unconditionally for the ECTL rule, or call it from the successful-hook path as well.
   - I did not run this case; it is derived from the code. To reproduce, make the hook return success with no ECTL params and check the 80/91.
2. **A bind on main's own tree fails the check on HXK.** `cores/harden/ectlk_q/qkd_ectl3_kiss_st_cols.sv` on main has CORE_HXK = 19 (set 12-06 by 619be75b8dd). The epyc10 `view_T4` tree has 15, and the bound instance carries `.HXK(15)`.
   - I ran `check_bound_text` on the repo head with 37/26 and HXK 15, and it returns an HXK mismatch (15 vs 19).
   - The unit passes only because the launch tree is view_T4. A main-tree bind of an hg type would hit this blocking error, which `gen_lint` would also flag.
   - Verify that main's 19 and the bind-side 15 are meant to differ. The check is correct; it surfaces a real tree divergence.
3. Minor: the `is None` guard test (above), the "independent" wording, and the multi-line instruction gap.

---

# ROUND 2: PR #171 (head d762e26645ace73cbcebf5ecd3abd2a4698ed324, verified with gh; state OPEN; merge-base with main 8fa0466aed78, which already contains #166)

VERDICT: REQUEST-CHANGES, one defect with a repro (test-suite regression). The design is sound. Everything else I checked is fine or minor.

## Blocking defect: 3 existing tests that pass on the parent now fail on #171
- Repro: path-limited trees of the parent (8fa0466aed78) and of #171, then `pytest tools/die_plan/test_bind_plancells.py`.
- Failing on #171, passing on the parent:
  - `test_rider_crosses_feedthrough_and_relay_to_intercept`
  - `test_rider_uses_bound_depth_when_asbuilt_descriptors_differ`
  - `test_split_rider_carries_both_copies_and_ands_them`
- Cause, from the assertion text: `CORE_CONST_MISMATCH type ta core-constant check could not run: <tmp>/src/physical does not exist`.
- The new "missing physical/ is a loud finding" rule fires for any bind whose base has no `physical/` directory, even when no guarded module exists. The test fixtures bind from a bare `src/` tree. Production base trees do have `physical/`, so this hits fixtures and any overlay/launch tree that stages sources elsewhere.
- Fix either way: give the fixtures a `physical/` dir, or refuse only when a bound instance's module is not found and base has no physical dir.
- Whole neighbour run (test_bind*, test_kv*, test_regen_constants plus the two PR test files), same sparse environment: parent 60 failed / 868 passed / 9 skipped / 1 error. #171: 63 failed / 876 passed / 9 skipped / 1 error. The extra 3 failures are exactly the 3 above, and the 8 extra passes are the new tests.
- The author's "same 207 failures / 11 errors as the parent" does not contradict this. In a narrower sparse clone these three tests likely already fail for other reasons, which hides the regression.

## Checks
- **12 hg types, before and after.**
  - The shared die bind on epyc10 (`view_T4/bind_t4/rtl`) has all 12 hg types at `.HXK(15) .QK_ISSUE_AGE(91) .RESPONSE_LAT(80)`. The 12 are kv3_hg, kv3_hg_v1 (3 variants), kv3_hg_v1p2, kv3_hg_v1p3 (3 variants), kv3_hg_v1p4, kv3_hg_v1p5, kv3_hg_v1p6 and kv3_hg_v3.
  - The rule runs on the die's 32 ECTL cells (one value for all of them), so every hg type goes 80/91 to 26/37. This is the private bind's result (krq {6,7}, krs {11,12}, RT 26 for every frame).
  - UNVERIFIED: I did not run the rule type-by-type. That would need the binder's loaded state (about 250 MB of bind_sinks plus the asbuilt); the above is derived from the die-level cells.
  - All 12 had 80/91, which the hardened cores' guard (37/26) refuses. No type that passed gen_lint changes. I cannot see which hg types are counted.
  - kv3_hgi*, hubs, io, pc, pv, phy and sys have no `qkd_ectl3_kiss_st` in the plan, so the rule is a no-op for them.
- **Gap-fill and a defeating hook value.**
  - The gap-fill runs only when a die hook exists and it succeeded (`spec and param_pending is None`). A hook value is compared with `str()`. A frame the hook did not set is filled; a different value is a blocking `PARAM_REGEN ...: die hook X != the ECTL law Y`.
  - I confirmed the class is blocking: `PARAM_REGEN` is not on the advisory list in `latency_policy`, apart from the stale-pair and K-round-trip texts.
  - A hook value that is right but different from the law (a future type with other krq/krs): the law is computed from that type's own bound krq/krs, so a correct hook gives the same number. A hook that uses a different formula (other landing seg or floor) is refused. That is correct as long as RL = 8 + krq + krs is the only law.
  - There is no waiver path: a plan leaf_param RESPONSE_LAT that differs is also an error (the existing PLAN_LEAF_PARAMS check, now against the law-filled values). That is acceptable but worth knowing.
  - Quiet cases:
    - If the dies carries no `param_regen` hook at all (`spec` empty), no law is applied.
    - Unequal per-frame round trips, or a missing `kv_regen.py` on the tree being bound, are recorded in the receipt only. They are not bind errors, and the as-built 80/91 stays. The author's wording "loud refusal on both paths" is therefore a named receipt entry, not a block. The CORE_CONST check still blocks when the guarded module is present, so this only matters on a tree without the guard.
  - The latent trap from round 1 is closed: a hook that succeeds without any ECTL code now gets 26/37, and the test `test_recompiled_pair_image_hook_without_ectl_code_still_gets_26_37` shows it.
- **#136 and HXK 19.**
  - #136 ("merged landing check ...") touches only `tools/die_plan/test_merged_landing_check.py`. It is not the origin of 19. `gh pr view 136` lists that one file; `619be75b8dd` is not in any PR (`gh api .../pulls` returns none).
  - The 19 arrived in commit 619be75b8dd, 2026-12-06, author tag ECTLK-REHARDEN, "ECTLK HXK 19 (R=4) defaults and ectlk_core_json.py". It changed `CORE_HXK` and the five defaults of `qkd_ectlk_columns.sv` from 13 to 19. The next commit, 637ad25085c, made the HXK test value-agnostic ("HXK 19 committed").
  - So the owner of the main-tree value is the ECTLK-REHARDEN lane (re-harden R=4), not #136. `ectlk_hxk.py` documents that the head kt input stations need 15, and the epyc10 view tree and the bound RTL carry 15.
  - I cannot say which value is right. 15 versus 19 is a core re-harden decision, so someone from the ECTLK-REHARDEN lane or the KV owner has to settle it. The #171 check reads the tree being bound and names the guard file, which is the correct behaviour for either answer.
- **Tests.**
  - The 40 targeted tests pass (6 files: test_core_const_check, test_param_pending_ectl, test_bind_param_pending, test_bind_all_gaps, test_bind_wavefront, test_kv_regen_qk_floor).
  - The author's "21 tests" are the two PR test files.
  - The 3 test_bind_plancells failures above are the only differences from the parent.
- **Mutants.** I broke 13 guards. 11 went red: gap-fill off, contradiction silent, contradiction compare off, gap not filled, receipt dropped, missing kv_regen silent, missing physical silent, duplicate-guard conflict silent, non-literal bound parameter skipped, unclosed list silent, compare off.
  - Green: running the gap-fill also on the stale path (equivalent, benign).
  - Green: narrowing the instance-head regex to one space before `#(`. A `mod#(` or tab-separated instance would be missed by the check. Minor gap.

## To approve
Fix the three test_bind_plancells failures (fixture `physical/` or a narrower missing-physical refusal), then re-run the neighbour suite on a full-enough tree. The HXK question does not block the PR.

---

# ROUND 3: PR #171 delta d762e266 -> 29140278c4340cae94d4aac6d63455b7524b6274 (verified with gh; OPEN)

VERDICT: APPROVE. The blocking defect from round 2 is fixed. I found no regression, and the remaining gaps are minor and non-blocking. Recommended small follow-ups are listed at the end.

## (1) Tests
- `test_bind_plancells.py::test_rider_crosses_feedthrough_and_relay_to_intercept`, `test_rider_uses_bound_depth_when_asbuilt_descriptors_differ` and `test_split_rider_carries_both_copies_and_ands_them` pass on the head. The two plancells tests that still fail (`test_pv_split_riders_join_valid_pairs_and_combine_faults`, `test_pv_front_without_split_pieces_binds_identically`) fail identically on the parent in my sparse tree.
- Neighbour suite, run by me on both trees (parent 8fa0466aed78 and head 29140278c434, path-limited): test_bind*, test_kv*, test_regen_constants, plus the two PR test files. Both give 60 failed, 1 error, 9 skipped. The sorted FAILED/ERROR lists are IDENTICAL (diff empty). Head has 14 more passes: 882 against 868. My sparse tree does not match the author's 225/13/3147 vs 3161 numbers (a bigger suite), but it agrees on the direction: zero new failures, +14 passes.

## (2) Bare-tree skip: can a real bind take it?
- `check_for_bind` skips only when `BASE/physical` is not a directory. `bind.py` takes its base from `plan_base()`, which is the plan's `asbuilt.base` or else the repository root. So a real die bind can take the skip only when a plan sets `asbuilt.base` to a directory with no `physical/`: a typo or a deliberately sources-only tree. I cannot rule out such plans (I did not scan the plan files).
  - A die bind that has a `param_regen` hook would fail on its own, because the hook file is resolved under base.
  - A bind without a hook would silently skip the check, with one `bind: WARNING` line on stdout.
  - The check was always bypassable on purpose with `OT_CORE_CONST_CHECK=0`, so this is not a new trust boundary. It is still a quiet gap.
- A stronger hole than a bare tree: I ran `check_for_bind` on a tree with an EMPTY `physical/` directory. It returns `([], None)`, with no finding and no warning. Any tree that has `physical/` but lacks the guarded module's source also passes silently, because no guard is found. A typo that makes the plan point at the wrong tree with a stub `physical/` therefore bypasses the check as easily as a bare one.
- Judgement: acceptable for approval. The author is right that "refuse when a bound instance's module is not found" is undecidable. Suggested hardening, not required: also refuse (or warn) when a tree has `physical/` but no `*.sv` guards at all, and when the plan sets an explicit `asbuilt.base` that lacks `physical/`.

## (3) Wording
- The PR body and `param_pending_rules.py` docstring agree: kv_regen.py missing and unequal per-frame round trips are receipt-only (`applied_independent` / `law_rules` `error`), and the stop on a guarded die happens at emit via `CORE_CONST_MISMATCH`. Good.
- One mismatch: the `core_const_check.py` docstring says the skipped bare tree is reported "with a printed warning and a receipt note". The code only prints once per binder (`bind: WARNING ...`, flag `_core_const_skip_noted`). There is no receipt entry. The PR body says only "printed", which is correct. Fix the docstring or add the receipt entry.

## (4) Instance-regex probes (my own cases, run directly on `check_bound_text` against a tree holding the real guard file)
- Read and refused correctly:
  - plain form;
  - `mod#(` without a space;
  - an instance after `wire a;` on the same line;
  - escaped instance name (`\u_e[3]`);
  - arrayed instance (`u_e [3:0]`);
  - multi-line head (`mod`, newline, `#(`, newline, name).
- Not read as instances, as it should be: `module mod #(...)` declaration header, `function #(...)`, `endmodule #(...)`, and `my_mod #(...)`. The latter would be wrong to read.
- Missed (silent pass, no finding):
  - a block comment between module name and `#(` (`mod /*c*/ #(...)`);
  - a line comment inside the parameter list that contains `)` (the list closes early and no instance name follows);
  - positional parameters `#(19, 0, 91, 80)`;
  - `defparam u_e.RESPONSE_LAT = 80`;
  - a package-qualified `pkg.mod #(...)`;
  - a guard that lives in a `.v` file (the source index reads only `*.sv`).
- False positives (refuses where there is no instance): text inside `//` comments, `/* */` comments and string literals is read as an instance. A sized literal `32'd91` or an expression such as `37+0` is refused as "not an integer literal" (safe direction).
- Rating: the missed forms are not emitted by the bind (it writes `.P(<decimal>)` named parameters), so they cannot occur in bound text today. They are gaps for hand-written RTL only. Minor.

## (5) Mutants
- Author's list: I rebuilt 14 of its 16 from the PR body: success-path law removed, hook/law disagreement silent, law overriding the hook, missing helper silent, missing physical silent, conflicting guards unnoticed, non-literal skipped, unclosed list unnoticed, head only at line start, arrayed not read, escaped not read, bare tree refused, real tree never checked, bind calling a different function name. 14 of 14 went red. Two of the author's 16 I could not reproduce from the text ("missing helper tolerated", "constants read from the repo head instead of the bound tree").
- My own 5: compare off, CORE_ constant resolution off, finding not turned into an error, frame disagreement check off, and the skip warning removed. 4 of 5 went red.
  - Green: removing the skip warning. The printed `bind: WARNING ... bare tree` has no test (a bind test stays at the same 2 baseline failures).

## Follow-ups (none blocks)
1. Fix the docstring "receipt note" or record the skip in the receipt; test the warning.
2. Treat a tree whose `physical/` holds no guard at all as a finding or warning (the empty-`physical/` hole).
3. Make the instance reader skip comments and strings, and read positional parameters.

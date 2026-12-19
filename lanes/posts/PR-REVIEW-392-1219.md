# PR #392 review: seam tool tests for the remaining survivors (tests only)

- PR: https://github.com/bojieli/OpenTallas/pull/392 (lane CLOSURE-SVC-HI, follow-up to the #391 review)
- Head reviewed: `834a3207830a492bbcedf8cd2b8dea4e1caf0d7d`; merge base with main `82504eeb28b3`
- Read-only: nothing merged, no PR comment, no hub access needed.
- Method: full diff read; path-limited `git archive`; the two test files (36 passed, 1 skipped); my five target mutants from the #391 review plus one control.

## Verdict: APPROVE

## Checks

- **Tests only.** The diff touches `tools/die_plan/test_cut_seam_reorder.py` (+31) and `tools/die_plan/test_seam_repack.py` (+5 -2). No tool file changes.
- **All five target mutants now die** (each against the two test files at this head):

| Mutant from #391 | Result | Killed by |
|---|---|---|
| C03 stem rule: `_p_<n>` anywhere in the stem | red | `test_stem_p_n_only_at_the_end` |
| C05 stem rule: a stem ending `_p` counts | red | `test_stem_ending_p_keeps_the_suffix_form` |
| C09 named pair: a piece other than 0 / 1 not refused | red | `test_named_pair_has_pieces_0_and_1_only` |
| S05 pair types not in the plan accepted | red | `test_bad_pair_refused` (message `pair types not in the plan`) |
| S06 pair with two equal names accepted | red | `test_bad_pair_refused` (message `two different type names`) |
| C04 stem rule: any trailing `_<n>` (control, already red in #391) | red | unchanged |

- **No test is vacuous.** The two stem tests assert the positive case by value (`moved == 1` and the exact new window `[144.976, 154.976]`) and the negative case by the refusal text (`no cut-route port`). The piece test runs three keys (`0>2`, `2>1`, `3>4`) and matches `pieces 0 and 1 only`. `test_bad_pair_refused` now matches each refusal's own message and adds a one-element pair.

With this, every mutant I listed across #387 and #391 for these two tools is red except the two I classed as equivalent or dead in #387.

## Reproduce

`/tmp/r347/scripts/spec_392.py` with `mutate_cwd.py`, `mutation-run-392.log`. Tree copy deleted.

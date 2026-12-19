# PR #391 review: seam tools refuse when no seam is found; tests for the #387 gaps

- PR: https://github.com/bojieli/OpenTallas/pull/391 (lane CLOSURE-SVC-HI, follow-up to the #387 review)
- Head reviewed: `f92a986d1ee515cfb6328ee88b7321a3bf204844`; merge base with main `774870d96e69`
- Read-only: nothing merged, no PR comment, nothing written on the hub host. The two real plans and two evidence files were pulled into scratch and deleted afterwards.
- Method: path-limited `git archive` of the head and of the pre-#387 tools (`a8a46c3531e0`); the two test files (33 passed, 1 skipped); the nine real suffix-pair cases rerun; the evidence rebuilt; refusal probes on the real S81 plan through the CLI; 32 source mutations.

## Verdict: APPROVE

The silent no-op is closed in both tools, the default path and the evidence are unchanged, and six of the nine earlier survivors now die. Two small test regressions and three remaining gaps are listed; none blocks.

## (1) Default path: still byte-identical; no valid call lost

- The nine real `S | S+'e'` cases on the core8n KV plan (sha256 `595abb7d29bc008d`) give the same output hashes at this head as with the pre-#387 tools: `seam_repack --S` on `kv3_pv` (18 moved), `kv3_pv_v5`, `kv3_pv_v12` at two settings, and `cut_seam_reorder` on one real cut route of each type. They are also the hashes I recorded in the #387 review.
- The two `--S` cases that move 0 ports on a real seam (`kv3_pv_v12`, `kv3_pv_v5`: seam present, nothing above the target) still return normally. Only "no seam at all" is refused. On the S81 plan, the real svc pair with `--target 50` exits 0 with `moved: 0` and writes the plan, as the PR says.
- Evidence still reproduces from plan `33aebeb712b4`: `seam_repack --pair` gives `3c90a608cde4b2c8` with an identical ops list; the t5 `cut_seam_reorder` file gives `2f6fbce01606dd02`.
- Callers that could rely on the old exit 0: none. In the repo the two tools are named only by themselves and their tests (no wave script, no other tool). On the hub, `lanes/evidence` and `bin` have one user, the lane's own `dry_events.py`, which calls `reorder` with a pair that has a seam and a pref entry and is unaffected (that is the t5 case above).

## (2) Mutation: 32 applied, 27 red, 5 survived

Of the 9 survivors from my #387 run, 6 now die and 3 remain:

| #387 survivor | Now |
|---|---|
| C04 stem rule: any trailing `_<n>` | red |
| C12 `--pair` not overriding PREF | red |
| C13 `--pair` option dropped | red |
| S03 self-check "no seam" refusal removed | red (the guard is live now) |
| S04 self-check without the pair + refusal removed | red |
| S11 overlap self-check removed | red |
| C03 stem rule: `_p_<n>` anywhere in the stem | still survives (no test with a stem like `a_p_2_b`) |
| C05 stem rule: a stem ending `_p` counts | still survives (no test with a stem `x_p`, bus `o_x_p_p`) |
| C09 named pair: a piece other than 0 / 1 not refused | still survives |

New in this run, both red before #391:

| id | broken | reading |
|---|---|---|
| S05 | pair types not in the plan accepted | masked: the no-seam refusal now raises the same exception type, and `test_bad_pair_refused` does not check the message. Behaviour is still a refusal, with a less specific message |
| S06 | pair with two equal names accepted | masked the same way in the fixture. On a plan where one type has two partitions that share E/W ports, `--pair T,T` would be accepted if that check were lost. The test should match the message |

The 8 mutants of the new code are all red: repack no-seam refusal off, CLI refusal exiting 0, CLI refusal still writing the plan, immovable-port check removed, unused named pair accepted, seamless named pair accepted, `--pair` with one type accepted, bad `--pair` form ignored.

## (3) Refusal messages name the pair and the reason

Run on the real S81 plan through the CLI (exit code, last line, plan written, report written):

- pair of two plan types with no shared seam: exit 2, `SEAM_REPACK REFUSE no seam found: no E/W port window between partitions of svc_hi_dsdv_svc_rs__t4 | svc_hi_dsdv_svc_rs__t5_att`, nothing written;
- `--S` on a type with no partner: exit 2, same message with `... rs__t4 | ... rs__t4e`, nothing written;
- pair type not in the plan: exit 2, `SEAM_REPACK REFUSE pair types not in the plan: ['no_such_type']`, nothing written;
- `cut_seam_reorder`, named pair with no pref entry: `t5: pair <T0> | <T1> is named but has no cut_window_pref entry`;
- `cut_seam_reorder`, named pair whose types share no port: `x: no seam found: no port between partitions of <T0> and <T1>`;
- `cut_seam_reorder`, route key with no such port: `x 0>1:no_such_bus: no cut-route port <T0>.o_no_such_bus_p -> <T1>.i_no_such_bus_p` (as before).

## Findings (low)

1. `test_bad_pair_refused` should assert on the message, so the two specific pair checks are pinned again (S05, S06).
2. Three boundary tests are still missing (C03, C05, C09).
3. `cut_seam_reorder` now refuses a PREF whose `pairs` names a split that has no `cut_window_pref` entry. A shared PREF file that lists pairs for several splits but moves only some of them will be refused; the message says which. That is the intended strictness, but lanes should know.

## Reproduce

`/tmp/r347/scripts/real_plan_387.py` (`default <S>`, `evidence`), `refusals_391.py`, `spec_391.py` with `mutate_cwd.py`, `mutation-run-391.log`. The plans under `/tmp/r347/ev` are deleted.

# PR-REVIEW-339-R2-1218

PR #339 round 2. Head 7217cabd93c0ef7902f11a30ba78ee5b6d224e7a (merge 5f0b27cc33 plus 7217cabd93). Read-only; path-limited archive (deleted afterwards).

## Verdict: APPROVE at 7217cabd93c0

## 1. Delta vs main is F3 only; no #338 line lost
- The merge base with main is 64aaaa4f0bfa, and that commit already contains #338. The blob of `dsdv_rebuild_kit.py` there is the #338 blob 3f39a82.
- Diff of 64aaaa4 vs the head on the two files: `dsdv_rebuild_kit.py` +20/-6 and `test_dsdv_rebuild_kit.py` +97/-0. That matches the author's "two files, F3 only" claim.
- Every removed line in the kit file is a signature, call or condition line that was rewritten to carry the new flag. The test file has zero deleted lines.
- Main has moved since (now faa88aa8e292), but it has not touched either file after 64aaaa4, so the merge is clean on these files. The whole-tree diff against current main shows other `tools/autopilot` files only because main is ahead of the branch; those are not part of this PR.

## 2. Mutants re-run (scratch copy; suite with the environmental test deselected)

| Mutant | Previously | Now |
|---|---|---|
| `""` reason treated as "not given" | survived | RED |
| CLI flag not passed from `main` to `rebuild` | survived | RED |
| whitespace reason accepted at the gate | survived (equivalent) | still survives: the early check refuses it before the gate is reached, so no behaviour change; accept |
| lexical compare for the view root | survived | RED |
| lexical compare for the cache dir | survived | RED |
| lexical compare for the file path | RED | RED (2) |
| keep-source-views refusal of the new flag dropped | n/a | RED |
| early empty-reason check removed | RED | RED (2) |
| refusal disabled | RED | RED |
| refuse under explicit root too | RED | RED (2) |

## 3. Suite
48 passed, 1 failed. The failure is the environmental `test_real_t6_type_stays_refused_on_norm_finish_until_the_lib_flag`, which needs `physical/die_plan`. It also fails on main.

## Findings
None blocking. The keep-source-views case I raised (F3 in R1) is now refused with the existing refusal message, which now names the new flag.

Cleanup: /tmp/r339b and the local refs refs/r339 and refs/rmain deleted.

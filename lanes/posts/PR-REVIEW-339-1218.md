# PR-REVIEW-339-1218

PR #339 (F3, stacked on #338; base branch claude/rebuild-view-source-head-1219). Head 39fbc5839fc6b3bd0af7ac778b3c35803105a1ef. Read-only; path-limited archive in /tmp/r339 (deleted afterwards). Reviewed as the delta from #338 head 61f2509.

## Verdict: APPROVE at 39fbc5839fc6 (merge only after #338; no blocking findings; three non-blocking test gaps)

Suite: 44 passed, 1 failed (the same environmental `test_real_t6_...` failure).

## Checks
1. **Refusal cannot fire for a view that is in the working tree.**
   - The refusal is inside `if row["resolved_from"].startswith("git HEAD")`.
   - That label needs the realpath of the resolved file to be under the `_git_view` cache. `cores.resolve` returns the original path whenever `cand.exists()`, and returns a cache path only after the working tree lacks the file.
   - The pre-existing tests that use the plan-tree default root with a working-tree view still pass: `test_view_rows_record_their_source_working_tree` plus the earlier default-root tests.
   - The refusal can only trigger for a file that is under the cache, which is by definition not in the working copy.
2. **Explicit `--view-root` is unchanged.** The refusal needs `root_from == "plan tree"`. `$OT_REPO_ROOT` and the gen_phys fallback give other `root_from` values. The test `..._only_recorded_under_an_explicit_view_root` passes, and the mutation that also refuses explicit roots goes RED (2 tests). `$OT_REPO_ROOT` is recorded but not refused. That matches "implicit plan-tree only"; say so if it was meant to be stricter.
3. **Refusal message and recording.** The message names the commit, the path and the flag. The reason is recorded in `macro_views.allow_git_head_views`. An empty or whitespace reason is refused up front. Refusals are collected into `bad`, so nothing is written (exit 2).

## Mutations (scratch copy of the #339 head)

| Mutation | Result |
|---|---|
| refusal disabled | RED |
| refusal never fires (flag treated as always given) | RED |
| refuse under explicit root as well | RED (2) |
| empty reason accepted early check removed | RED |
| reason not recorded | RED |
| commit sha not in the message | RED |
| `rebuild` drops the flag before `resolve_views` | RED (2) |
| whitespace reason accepted at the gate (inner `.strip()` removed) | survives; equivalent mutant, the early check already refuses |
| empty string `""` treated as "not given" in the early check | **survives** |
| CLI flag not passed from `main` to `rebuild` | **survives** |

## Findings (all non-blocking)
- **F1 (low):** the `""` survivor is a real hole. With that mutation, `--allow-git-head-views ""` is silently accepted whenever no fallback occurs. The test uses `"  "`, which is truthy. Add a case with `""`.
- **F2 (low):** the CLI wiring `argparse -> main -> rebuild` has no test. A dropped argument leaves the flag unusable and the suite green. One `main([...])` test with the flag would close it.
- **F3 (info):** with `--keep-source-views` the function returns before the flag is recorded, so `--allow-git-head-views` there is accepted silently and recorded nowhere. The 12-18 rule, which refuses an accept flag that is not applied, is not extended to it. Harmless because nothing is resolved in that mode; a refusal like the one for `--accept-lib-change` would be consistent.
- **F4 (info):** the VIEW-SOURCE line is skipped for a refused row because of the `continue`. The refusal message carries the same information, so this is fine.

Cleanup: /tmp/r339 removed; local ref refs/r339 deleted.

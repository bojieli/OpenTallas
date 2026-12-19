# PR-REVIEW-335-1218

PR #335, head 868c283f19a3e5b0d03f36d7f045259c6da06323. Read-only review. Path-limited archive of tools/die_plan, physical/common_flow and tools/autopilot in /tmp/r335/t.

## Verdict: APPROVE at 868c283f19a3, with 3 non-blocking findings (F1 should be taken before the next real rebuild)

Suite reproduced: 39 passed, 1 failed (`test_real_t6_type_stays_refused_on_norm_finish_until_the_lib_flag`). It fails on a missing `physical/die_plan` file, which is environmental, as the author said.

## Findings, ranked

**F1 (medium): the label is derived from the path string and records no commit.**
- `view_source` compares the resolved path against `$OT_VIEW_CACHE` (or `~/.cache/opentallas/views`) and against the view root. That is a sound proxy, because `cores._git_view` returns only paths under that cache. It does not look at the bytes' real source.
- Consequences I reproduced or read:
  - A symlink inside the view root that points outside the tree is labelled "view-root working tree". I reproduced this.
  - Paths containing `..` are not normalised (`absolute()` is used, not `resolve()`), so such a path can be labelled wrongly in either direction. I reproduced this. It is unlikely in practice.
  - The `git HEAD` label records no commit sha and no tree id. For a fallback read, the useful audit fact is which commit was read. The cache directory name `<tree>.l1` encodes the tree id, but the row stores only the label.
- Fix: use `os.path.realpath` for the comparison. For the git-HEAD case, add `git_head=<rev-parse HEAD of base>` and the tree id to the row.

**F2 (low-medium): two behaviours are not guarded by the new tests (mutation survivors).**

Mutations were applied in a scratch copy of `dsdv_rebuild_kit.py` and the suite was run for each:

| Mutation | Result |
|---|---|
| M1 cache label returns "working tree" | RED |
| M2 cache branch dead | RED |
| M3 working-tree label returns "outside" | RED (2 tests) |
| M3c working-tree branch dead | RED (2 tests) |
| M4 final fallthrough returns "working tree" | RED |
| M5 `OT_VIEW_CACHE` ignored | RED |
| M8 `resolved_from` not recorded in the row | RED (18 tests) |
| M2b drop `cache == p` | survives |
| M3b drop `b == p` | survives |
| M6 stderr `DSDV_REBUILD VIEW-SOURCE` line never printed | survives |
| M7 row label hard-coded "view-root working tree" | survives |

- M2b and M3b are equality edges. They are trivial.
- M6 means no test asserts the VIEW-SOURCE line, so the main operator-facing signal is unguarded.
- M7 means no test drives a real `rebuild` through the git-HEAD fallback. The `view_source` unit test and the row wiring are never joined for a non-working-tree case.
- Fix: add one end-to-end test that makes the plan view absent from the working tree and present at HEAD in a temp git repo. It should assert that the row says git HEAD and that the stderr line appears. This also covers the case in finding 3.

**F3 (policy, follow-up rather than blocker): the fallback should refuse by default under the plan-tree default root.**
- The case: the plan tree's working copy lacks the view, and the checkout's HEAD is a different commit from the one the plan was written against.
- `_git_view` reads HEAD's directory silently. The rebuild then stages bytes from a different commit.
- The only existing gates are kit-vs-plan comparisons: the LEF design-change check, the `--accept-lib-change` check and the GDS check. Stale bytes that happen to equal the kit's current ones pass them with no signal beyond a stderr line.
- That is the failure mode #333 F1 was raised for. Recording it is better than before, but the manifest still reads as fully resolved.
- Recommendation:
  - Refuse (exit 2, nothing written) when any row has `resolved_from` set to git HEAD, unless `--allow-git-head-views` is given. The reason would be recorded, like `--accept-lib-change`.
  - Exempt the case where the working tree is clean and HEAD is the commit the plan file itself lives in.
  - If refusal is too strict for sparse-checkout fleet hosts, where HEAD is the pinned source commit by design (the `_git_view` docstring says this), keep record-only. In that case F1's HEAD sha is mandatory.
  - A separate PR is fine.

## Check results

1. **Labels vs real source.**
   - Label sources: the cache branch is checked first, then the view-root branch, then "outside". Cache paths cannot be mislabelled as working tree, except in the `..` case in F1. Mutations M1, M2, M4 and M5 confirm the branches are covered. Survivors are listed in F2.
   - `cores.resolve` returns a cache path only from `_git_view`. `common_flow_src` also uses a subdirectory of the same cache, so it also labels as git HEAD.
2. **Which bytes a rebuild uses: unchanged.**
   - The diff to `resolve_views` only appends `resolved_from=view_source(v["path"], base)` to `row.update` and adds a stderr print.
   - `v["path"]`, `stream_sha`, the change detection, `lef_compare` and `apply_views` are untouched. `apply_views` reads `resolved_path`.
   - The print is before the `stream_sha` try and cannot raise: `view_source` only builds `Path` objects.
3. **Fallback refuse or record.** See F3. Recording is acceptable for this PR, and refusal should follow.
4. **Manifest schema.**
   - The change is additive: one new key on each `macro_views.files[]` row.
   - The only consumers of this manifest in the tree are `dsdv_rebuild_kit.py` and its tests (grep over HEAD for `dsdv_rebuild_kit` and `DSDV_REBUILD`). Neither does a strict key-set comparison.
   - The other hits for `macro_views` are different structures: closure_loop, `hbm_*`, `hbrom_inputs` and fleet `col_inherit`. They are unaffected.
   - Rows for keep-source mode do not carry `resolved_from`, which is correct because nothing is resolved there.
   - The module docstring (line 19) lists the row keys and was not updated. Nit.

## Cleanup
/tmp/r335 scratch removed at end of review, except this file.

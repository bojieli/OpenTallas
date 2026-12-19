# PR-REVIEW-338-1218

PR #338 (F1+F2 follow-up to the #335 review). Head 61f25095788acf3e42c69c72a33be29c16d0daa6, base main. Read-only; path-limited archive in /tmp/r338 (deleted afterwards).

## Verdict: APPROVE at 61f25095788a (no blocking findings; two non-blocking test gaps)

Suite: 41 passed, 1 failed. The failure is `test_real_t6_type_stays_refused_on_norm_finish_until_the_lib_flag`, which needs `physical/die_plan` (environmental, same as in #335).

## Reproductions re-run (old #335 problems)

| Case | Result at 61f2509 |
|---|---|
| symlink inside the tree pointing outside it | "outside the view root" (was "working tree") |
| `cache/../tree/views/y.lef` | "view-root working tree" (was git HEAD) |
| `tree/../cache/a` | "git HEAD ... cache" (correct) |
| view root given through a symlink, file via the real path, and the reverse | "view-root working tree" both ways |
| in-tree symlink to an in-tree file | "view-root working tree" |

## Resolve logic unchanged
The diff only touches `view_source` (realpath for path, base and cache), adds `git_head()` and adds the `git_head` row key plus the printed commit. `v["path"]`, `stream_sha`, change detection and `apply_views` are untouched.

## Mutations (scratch copy; suite run each time, environmental test deselected)

| Mutation | Result |
|---|---|
| lexical compare for `p` | RED |
| lexical compare for `b` (view root) | **survives** |
| lexical compare for the cache dir | **survives** |
| `git_head` dropped (None) | RED |
| `git_head` run in the wrong directory | RED |
| commit not printed in the VIEW-SOURCE line | RED |
| git-HEAD branch dead | RED |

## Findings
- **F1 (low): no test where the view root or `OT_VIEW_CACHE` is itself a symlink.** The `b` and cache realpath calls could revert to lexical comparison with the suite staying green. Both realpath calls matter: with a symlinked view root and a resolved real file path, a lexical `b` mislabels a working-tree file "outside". I checked the cases by hand (table above) and the code is right. One `treelink -> tree` test would pin it.
- **F2 (info): behaviour change to know about.** Legitimate working-tree views reached through a symlink out of the tree (shared results or fleet-mount links) are now labelled "outside the view root" and print a VIEW-SOURCE line. This only adds a print. Nothing is refused on that label in #338 or #339, since #339 refuses only the git-HEAD label.
- Nit: the end-to-end test builds its own repo with `git init` inside `tmp_path`; it needs `git` on the test host (already true for `_git_view` users).

Cleanup: /tmp/r338 removed; local ref refs/r338 deleted.

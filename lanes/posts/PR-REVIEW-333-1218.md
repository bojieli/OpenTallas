# Review PR #333 at head 769d97c8133ae9f81c950beeca90a3b926116e89

VERDICT: APPROVE (the code is correct and fails closed). Two non-blocking follow-ups, F1 and F2.

Method: path-limited git archive of the head and of origin/main (tools/die_plan, physical/common_flow, tools/autopilot) into /tmp/r333. Python 3.10 and pytest ran there. Nothing was merged, no hub writes, no processes killed.

## (1) Resolution order and callers
Resolution order for the view root:
1. An explicit `--view-root` wins.
2. `$OT_REPO_ROOT` wins next. `plan_tree_root` returns None when the variable is set, and `gen_phys.view_root()` then reads it through `taps._root()`.
3. Otherwise the nearest ancestor D of the resolved plan path with the plan under D/physical/die_plan.
4. Otherwise the old default, the tool checkout.

`plan_tree_root` has one call site, `resolve_views`. `resolve_views` is called only from `rebuild`, and `rebuild` only from this module's CLI `main` and the tests. `git grep dsdv_rebuild_kit` at the head finds only the module and its test. `gen_phys.view_root()` and its four other callers (gen_phys.py lines 2501, 5928, 6021, 7495) are untouched. `real_views.py` has its own separate default. No other caller changes view root.

Behaviour change for existing invocations: any run without `--view-root` and without `$OT_REPO_ROOT`, with a plan inside a `physical/die_plan` tree, now reads views from that tree instead of the checkout. This is the intended change. The manifest records it in `macro_views.view_root_from`.

## (2) Fail closed
Ad hoc test `test_missing_view_in_plan_tree_refuses` in /tmp/r333/head/tools/die_plan/test_r333_extra.py. It uses a plan in `othertree/physical/die_plan/s81`, no views there, and no `OT_REPO_ROOT`.
- The rebuild refuses with `REFUSE view ot_m.lef: plan view <othertree>/views/... missing or unreadable`, plus the same refusal for the libs.
- Exit is non-zero and the out kit is not created.
- Nothing falls back to rt or the tool checkout. The missing-view branch in `resolve_views` is unchanged.

See F1 for one non-silent exception: `cores.resolve` can read the plan tree's git HEAD when the file is absent from the working tree.

## (3) Mutation results
12 mutants of `dsdv_rebuild_kit.py`. The suite is the 33 passing existing tests plus the 3 new tests plus my 2 ad hoc tests, with the environmental t6 test deselected.

| Mutant | Result |
|---|---|
| M1 default back to None | KILLED (the first new test is red; the PR's claim is confirmed) |
| M2 drop the `$OT_REPO_ROOT` check | KILLED |
| M3 explicit `--view-root` loses | KILLED (26 failures) |
| M7 return `d.parent` | KILLED |
| M9 drop `view_root_from` | KILLED |
| M10 explicit label None | KILLED |
| M4 drop `dp in p.parents` | SURVIVED |
| M5 farthest ancestor instead of nearest | SURVIVED |
| M6 `dp.is_dir()` replaced by True | SURVIVED |
| M8 label always "plan tree" | SURVIVED |
| M11 `.resolve()` replaced by `.absolute()` (symlinked plan) | SURVIVED |
| M12 fall back to `$OT_REPO_ROOT` when the plan tree is not found | SURVIVED (near-equivalent; it differs only when the env var points at a non-directory) |

Survivors that matter:
- M5 (nearest vs. farthest ancestor). This is real here: `.claude/worktrees/<x>` sits inside the repo, and both have `physical/die_plan`. A test with nested trees would kill it.
- M8: nothing asserts the "gen_phys.view_root ..." label for the fallback case.
- M11: no test uses a symlinked plan.
- M4 and M6 are redundant guards. Each only matters if the other is also removed.

## (4) Environmental failure
`test_real_t6_type_stays_refused_on_norm_finish_until_the_lib_flag` also fails on origin/main without the PR (FileNotFoundError on `physical/die_plan/s81/cores/views/xfin_signed_1104/...`). On main it is 30 passed and 1 failed; on the head it is 33 passed and 1 failed. So it is pre-existing and sparse-checkout only. It also uses an explicit `view_root=REPO`, so it is unaffected by the PR.

## (5) design_change semantics
The `design_change` / `--allow-view-design-change` gate is shared code after root resolution and is untouched by the diff. The ad hoc test `test_design_change_needs_flag_default_root` runs with the default plan-tree root.
- A pin-set change is refused without the flag.
- It is accepted with `allow_view_change=True`.
- The manifest records `view_root_from == "plan tree"` and `allow_view_design_change`.

The existing design-change tests all pass `view_root=` explicitly, so the new default has no design-change test of its own in the PR.

## Findings, ranked
- F1 (medium, non-blocking). The new default makes the plan tree the `base` for `cores.resolve`. When a view is absent from the working tree, `cores.resolve` falls back to `_git_view(base, rel)`. This reads that checkout's git HEAD into `~/.cache/opentallas/views/...`, and HEAD may not be the plan's commit. The refusal I tested used a non-git tree, so this path was not exercised.
  - In a sparse die tree a missing view can be taken silently from HEAD.
  - `resolved_path` records the cache path.
  - The same is true today with an explicit `--view-root`.
  - Suggest recording `resolved_from_git_object_store` per row, or refusing it for this tool.
- F2 (low). Add tests for nesting (M5), the fallback label (M8) and a symlinked plan (M11). Add a default-root design-change test (my ad hoc one can be lifted).
- F3 (info). `$OT_REPO_ROOT` set but not a directory: `plan_tree_root` returns None, and `taps._root()` then ignores the variable and uses the tool checkout. The plan tree is not tried. The `view_root_from` label then reads "$OT_REPO_ROOT or the tool checkout", which can mislead.
- F4 (info). If the live plan 33aebeb712b4 is not under a `<D>/physical/die_plan` path, the default silently stays on the old checkout root. That is the 88d1ce73 case again; only the manifest label shows it. Check where the live plan sits before relying on the default for the 43 kits. If it sits outside such a tree, consider making `view_root_from` loudly warn, or refuse.

Scratch: delete /tmp/r333/head, /tmp/r333/main, mut.py and orig.py after reading. The report file stays.

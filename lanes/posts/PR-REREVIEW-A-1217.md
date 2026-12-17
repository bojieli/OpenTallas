# PR-REREVIEW-A 12-16/17 -- independent re-review of the six fixed PRs (RE-REVIEW-A, Sonnet)

Nothing merged, pushed or commented. All six heads equal the shas named in the task (checked with `gh pr view N --json headRefOid` and by fetching pull/N/head): none moved.
Method: partial clone (blob:none) under /home/ubuntu/.claude/jobs/7fb75b18/tmp/rereview-A/. Per-PR trees are exact: tools/fleet trees are the pr/123 checkout
with every file that `git diff pr/123 pr/N -- tools/fleet` lists replaced by `git show pr/N:path` and then hash-checked against `git rev-parse pr/N:path` (0 mismatches);
#99 and #130 take the PR's own files through `gh api ...contents?ref=<head sha>` over the #123-base tree (sparse paths). Mutations were applied to the isolated copies only by a harness that
aborts unless the old text occurs exactly once, runs pytest, restores the file and asserts byte-equality. Python 3.12.13 venv (and 3.10.12 where stated).
Size examined: 3,401 diff lines (#15 1021, #82 413, #99 210, #107 776, #123 904, #130 77), plus the pre-fix review report (11 PRs) and the live MERGED-DRC.tsv (562 lines, copy).

## Summary

| PR | head sha | verdict | earlier findings fixed? | mutations red/total (mine) |
|---|---|---|---|---|
| #15 | 68139eef375191838bde1271fb4b906dd2305c99 | APPROVE | all 3 pinned (cache key, symlink dirs, ERROR/UNVERIFIABLE decision) | 16/16 |
| #82 | 89aad1951139f349aa3af23d6ab36b2ae5336a5e | APPROVE | yes: frozen 4 h default, M3, M7, M8 all red now | 11/12 (1 near-equivalent) |
| #99 | 36ebba435fe40a65c22dafb615225ce04cc72dea | APPROVE (nit) | yes: literal pin of both cones | 8/9 (1 minor gap) |
| #107 | 07264a605c9b359a1a05ef4ba933a3265ca48b42 | APPROVE | yes: UNKNOWN-only exits 3, zero-files message pinned, remote path tested | 9/10 (1 nit) |
| #123 | 07da2ec9285e32625793d474acaa357b175bd4e9 | APPROVE | yes: push ships ot_marker.py; 3 inert guards pinned | 13/14 (1 nit) |
| #130 | e548c5ac302a67303771d0ba62ec4e7bd1fc7d35 | APPROVE | yes: test added, reverting the line goes red | 4/4 |

Combined #82 + #123 (throwaway merge, never pushed): clean apart from ONE import line; resolved result passes 146 tests and both PRs' guards stay red under mutation in the merged tree (see below).

## #15 MERGED-DRC scratch retirement (68139eef375)  -- APPROVE

Examined 10 files (961 added lines); commit since old head 32e30aaf6c7b: 68139eef375 (5 files). Tests: 46 passed (py3.12) and 46 passed (py3.10): test_ot_mdrc_retire.py, test_ot_mdrc_retire_review.py (new, 171 lines), test_merged_drc_recorded.py.

Earlier findings:
1. odb-sha cache key: now `path|size|mtime_ns|inode`. Mutations: key=path only (red, mtime test), drop inode (red, rename-in test), drop mtime (red), drop size (red). FIXED, all four components pinned.
2. symlinked job dir: `not os.path.islink` removed -> red (test_symlinked_job_dirs_are_never_candidates; a second test shows an apply pass leaves the link target). FIXED.
3. ERROR/UNVERIFIABLE rows: now only PASS/FAIL release (RELEASING_VERDICTS). Mutations: add UNVERIFIABLE+ERROR (red, end-to-end test), add ERROR only (red), ignore the verdict column (red), accept short rows (red). The end-to-end test goes tsv -> build -> retire --apply with the four verdicts and asserts PASS/FAIL dirs are gone and UNVERIFIABLE/ERROR dirs remain. FIXED.
4. The two unpinned lines I flagged (ot-delete SKIP with rc 0; sha regex) are pinned now: `"SKIP" not in output` dropped -> red; `ODB_RX.fullmatch` dropped -> red; dry pre-check dropped -> red. Also red: recorded-None guard, stale-age check, time-budget check, `ok = True`.

Is "only PASS/FAIL release scratch" safe? Yes, in the safe direction: it can only keep more than before, never delete more. A sha with an UNVERIFIABLE row and a later PASS/FAIL row is released (decided), so a re-run that finally gets a verdict frees the scratch. The rec/<job> path is unaffected (it is gated on exported_records.txt, not the ledger). Two caveats, neither blocking:
 - There is no expiry for undecided jobs: an UNVERIFIABLE-only job keeps its out/drc/<job> scratch for ever from this tool's point of view. Consider an age ceiling later.
 - FAIL releases the scratch. That is a judgement call (a FAIL's markers live in the ledger/signoff path, col 3, but the klayout scratch is gone); the PR states it explicitly, so I accept it.

Effect on reclaim on the live ledger (read-only copy of intel2:~/coord/lanes/MERGED-DRC.tsv, 562 rows: PASS 310, FAIL 154, UNVERIFIABLE 98, ERROR 0; ran the PR's own merged_drc_recorded.build on the copy): 466 distinct ODB shas; OLD rule would release 466; NEW rule releases 426 (91.4 %) and keeps 40 (8.6 %, shas whose only rows are UNVERIFIABLE). 47 more shas have both an UNVERIFIABLE and a decided row and are released. There are zero ERROR rows today, so the ERROR half of the rule is not exercised by live data (only by the tests). Bytes behind the 40 shas: unverified (the MERGED-DRC scratch tree is not present on the hub, intel2 has no /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc; the hosts were not touched).
Unverified: that record.json exists only after a job finished (an in-progress job would otherwise be a candidate; ot-delete's running-process check is the only protection between steps); the real ot-delete against these paths; the shell/systemd pieces were not run (nothing is installed by the PR).
Before promotion: no behaviour change (nothing installed). No ordering dependency.

## #82 ot_sweep manifest + 4 h hold (89aad195113)  -- APPROVE

Examined 3 files (337 added lines). The branch now contains 3 commits: 68908797dff, a merge of main (ae534f0a197, resolving ot_sweep.py against #90) and the test commit 89aad195113. merge-base with main is now 54470e3aba (= current main), so the earlier "base predates #90" note is gone.
Tests: 69 passed (py3.12; test_ot_sweep*.py + test_delete_manifest*.py + test_ot_delete_guard.py), 40 passed on py3.10 for the sweep files.
My mutations (12, run in the PR tree AND again in the merged tree: identical results):
 - M1 `DEAD_UNIT_HOLD_S = 0`: RED (test_the_shipped_hold_is_4h_and_applies_with_the_env_unset); 3 h instead of 4 h: RED. The frozen finding is fixed: the new tests `delenv` the variable (conftest.py still does setdefault "0" for the session, which is fine now because the shipped-default tests remove it) and assert `S.DEAD_UNIT_HOLD_S == 4*3600` plus the 29.2 minute incident replay end to end with the env unset.
 - M7 state filter (only state==done): RED (hard-killed unit whose record still says running).
 - M8 only the first dead-unit path: RED (two dead units, either order).
 - M3 manifest only for the first delete of a pass: RED (3 deletes, 3 distinct manifests, each log line names its own).
 - M4 no manifest: RED. Age test inverted: RED. Containment narrowed to `p == t`: RED. Env override ignored: RED. Dead units never re-read per lane: RED. dead_unit_refusal call skipped: RED.
 - SURVIVOR: dropping the `r.get("kind") != "run"` filter stays green. It is nearly an equivalent mutant: the filename filter (`otrun-*.json`) already excludes push records, which is what the test uses (`otpush-...`). Not a defect.
M5 (manifest written after rm) I did not re-run; the earlier review caught it red already and that line is unchanged.
Before promotion: no change on any host today. Ordering: see the #82 + #123 merge below.

## #99 die_plan/conftest minimal cone (36ebba435fe)  -- APPROVE (nit)

Examined 2 files (178 added lines); one commit since old head (test file only, +14 lines). Tests: 11 passed with `--noconftest` (py3.12; the sparse tree has no die_plan sources).
Earlier finding (widening REQUIRED_DIRS with `physical` stayed green): FIXED. New test_shipped_cones_are_pinned_literally pins both tuples as literals and checks the minimal remedy string. Mutations: REQUIRED_DIRS + "physical" RED; `("physical","tools/autopilot")` RED; FULL_SUITE_DIRS trimmed RED; REQUIRED_DIRS empty RED; `add`->`set` RED; old broad advice (`add tools physical rtl`) restored RED; suite advice always shown RED; never shown RED.
Nit (survives): `missing` replaced by the full REQUIRED_DIRS whenever the FIRST dir is absent (so a cone holding only the second dir is told to add both) stays green: the "exactly the missing dirs" test only covers a cone that has the first dir. One extra case (present = REQUIRED_DIRS[1:]) would close it. Not blocking.
Unverified: the "45 modules fail collection" and "150 of 2418" figures in the docstring (manual measurements, not reproduced).

## #107 fix_live (07264a605c9)  -- APPROVE

Examined 2 files (764 added lines); one commit since old head (fix_live.py +9/-3, tests +52). Tests: 24 passed (py3.12 and py3.10).
Earlier findings: (a) all-UNKNOWN now exits 3 ("could not tell" is not a pass); a LIVE row makes it 0, NOT-LIVE/GONE still 1: mutation `return 0` RED, UNKNOWN-only -> 1 RED. FIXED and pinned both ways. (b) `files == 0` branch: no longer dead behind the same message; the test asserts "no run records found" and "none matched" not in err; mutation `if False` RED; `not rows` branch RED. FIXED. (c) `--hosts` path now tested with a stub ssh that runs the shipped script locally (LIVE + GONE rows, unreachable host -> rc 2): mutation removing the remote rc check RED.
Other mutations red: GONE branch off, verdict always LIVE, NOT-LIVE not failing, GONE not failing.
Nit (survives): ignoring the remote `{"error": ...}` answer (host's status dir unreadable) stays green; with the check off the code then dies with a KeyError instead of the clean InputError, so it fails loudly, not open. A one-line test with a stub that prints the error JSON would pin it.
Note: tools that gate on rc 0 now see 3 for an all-UNKNOWN set; I found no caller in tools/fleet (new file).
Unverified: ssh against real hosts and the real-hub numbers in the PR body.

## #123 ot_marker (07da2ec9285)  -- APPROVE

Examined 9 files (680 diff lines); one commit since old head (ot-autoclean.py +18/-6, two new test files, 226 lines).
Tests: test_ot_marker.py + test_ot_marker_review_pins.py + test_ot_autoclean_push_bundle.py = 27 passed; the combined set (test_ot_sweep*, test_keep_renew*, test_ot_delete_guard*, test_delete_manifest*, test_ot_marker*, test_ot_autoclean_push_bundle) = 132 passed on py3.12. On py3.10 test_ot_marker.py::test_keep_max_s_has_a_single_home_and_is_asserted fails (it ast.parses every tracked file and one uses a 3.12 f-string, SyntaxError at line 96): environmental, same as in the first review. The gate pythons on intel2 (mq-gate venv, merge-queue venv, python3) are all 3.14.4, so this does not affect ot-push-main; a hub run under 3.10 would show it.

PARTICULAR CHECK, the push (blocking finding of round 1): FIXED. push() now loops over `GUARD_SIBLINGS = ("not_record.py", "ot_marker.py")`, refuses (RuntimeError, fail closed) when one is missing, and copies each into the shipped tools dir. I ran the real Driver.push() against a stub remote (tar bytes captured, extracted to an empty directory, python3 -I, cwd = another empty directory): pushed files = not_record.py, ot-autoclean.py, ot_delete_guard.py, ot_marker.py, wt-reaper.py; `import ot_delete_guard`, `import not_record`, `import ot_marker` all rc 0 (`g.NotRegular` resolves) and the pushed `ot-autoclean.py --help` runs rc 0. A discovery test regexes the guard's own spec_from_file_location calls and requires every sibling found to be in GUARD_SIBLINGS (finds both known ones, so not a vacuous scan), so a third sibling cannot be added without shipping it. Mutations: sibling removed from the list RED (import in the empty dir fails); missing-sibling check `if False` RED; copy removed RED.
Other in-tree sites that load the guard: ot-retire-superseded-run.sh and ot-auto-retire-run.sh read it from rt/current (whole tree), kit_slim.py and build_protected_live.py load it from their own dir inside tools/fleet: fine. Out-of-tree standalone copies (e.g. the ~/tools-patched fleet-sweepguard-1214 fork on hosts) were not examined: UNVERIFIED, they would need ot_marker.py beside them if they ever take this guard.

Three formerly inert guards: all RED now. guard `_read_marker` unreadable -> absent: RED (test_guard_read_marker_unreadable_state_is_present_not_absent); delete_manifest._open_regular reverted to plain open(): RED (FIFO child-process timeout test); keep_renew classify cap `eff = until`: RED (48 h cap tests via the real script in a subprocess).
Further mutations red: KEEP_MAX_S 72 h in ot_marker (RED) and decoupled in the guard (RED); O_NONBLOCK removed; errors="replace" removed; sweep unreadable->not-live; sweep is_marker_dir removed; read_marker_line UNREADABLE->ABSENT.
Nit (survives, new mutation of mine): keep_renew.marker_left_s with the cap removed (`return int(line.split()[0]) - now`) stays green; the cap in classify() is pinned, the second use in marker_left_s is not. One test with a far-future marker would close it.
Before promotion: with this head the push bundle imports on a host; with the first-review head it would not.

## #130 watchdog stopped script (e548c5ac302)  -- APPROVE

Examined 2 files (60 added lines); the one commit since old head adds the test (51 lines). Tests: 2 new + test_watchdog.py + test_watchdog_frozen_1208.py + test_slow_abc.py = 75 passed (py3.12); the 2 new pass on py3.10 too (they need tools/auto_owner, tools/die_plan, tools/fleet and physical/common_flow beside tools/autopilot; I copied those).
The test is real: it SIGSTOPs a real `sleep 60` (comm `sleep`, not one of the three tool names), writes a fake cgroup.procs, and asserts job_frozen True while stopped and False after SIGCONT; plus empty cgroup -> False. Mutations: old three-binary condition restored RED; `if False` RED; `if True` (state test dropped) RED; state compared to `S` RED. 4/4.
Residual (judgement, same as round 1): a job that is genuinely hung AND has one stopped helper process is now reported, not acted on. The PR's own comment says this costs a report, never a job, which I accept; a line in the PR body would help.

## #82 + #123 combined merge (throwaway, never pushed)

`patch -p1` of the #123 diff (merge-base 340c7e3180 -> pr/123, tools/fleet only) onto the #82 tree: 8 files apply clean; ot_sweep.py hunks 2 and 3 apply (offset 71); hunk 1 (the imports) fails, as predicted. Resolution: add `import ot_marker as M` between `import ot_delete_guard as G` and `import ot_status as ST`; no other conflict, and no name collision (#82 uses MF, ST, PX, G; M is used only by #123's code). ot_sweep.py compiles.
Combined suites (py3.12, git-initialised copy): test_ot_sweep*, test_keep_renew*, test_ot_delete_guard*, test_delete_manifest*, test_ot_marker*, test_ot_autoclean_push_bundle = 146 passed (132 of #123's set + 14 of #82's new file). A wider run adds test_delete_safety.py and test_ot_wave_retire*: 125 passed, 1 failed: test_dot_lane_dir_with_the_queue_staging_hold_keeps_every_staged_input, `ModuleNotFoundError: merged_drc_queue` (lives in tools/autopilot, absent from my fleet-only tree); it passes in the #123 tree that has tools/autopilot, so it is my sparse-tree artefact, not the merge.
Mutations in the merged tree: all 12 #82 mutations and all 14 #123 mutations give the same results as in the separate trees (same single survivor each: kind filter, marker_left_s cap). So the combination keeps every guard live.
Order does not matter for content; whichever lands second needs the one-line import resolution above (git will show a one-hunk conflict in ot_sweep.py). #82's head already includes main up to 54470e3 so rebasing #123 on it is just that line.

## Not run / unverified (once)

All host-side claims (live scratch sizes behind the 40 retained shas, record.json timing, real ot-delete, ssh to real hosts, ~/tools-patched copies, the PR-body numbers for #99 (45/150 modules) and #107). The #15 shell/systemd/installer pieces. The full repo test suite (tools/die_plan beyond #99's own file, and everything outside tools/fleet and tools/autopilot subsets named above). #82's M5 (manifest after rm) re-run. Python 3.10 for #123's discovery tests (fails only on that one SyntaxError test; gate python is 3.14 on intel2).

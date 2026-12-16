# PR-REVIEW-A 12-16 -- independent review, batch A (fleet / tooling)

Reviewer: lane PR-REVIEW-A (Sonnet). Nothing merged, pushed or commented. Each PR was extracted with `git archive` of its head into
/home/ubuntu/.claude/jobs/7fb75b18/tmp/review-A/pr<N>/ (only tools/fleet, tools/die_plan, tools/autopilot, physical/common_flow, plus
tools/auto_owner for #130 and tools/openroad_patches for #126; a whole-repo archive is about 40 GB and was abandoned and deleted).
Mutations were applied to the isolated copies only, grep-proved (the harness aborts when the old text is not found exactly once), run, then the file was
restored and byte-compared. After every run I compared each changed file in every copy against `git show origin/pr/N:path`: all identical, except
one copy of #126 that a timed-out run had left mutated (caught by that comparison, restored, and its results re-run clean).
Python: 3.10.12 for the first runs. Where a test needed 3.12 syntax (#123) I used a 3.12.13 venv. Everything below ran on 3.10 unless it says 3.12.
Head shas did not move during the review (checked at start and again at the end).

## Summary table

| PR | head sha | verdict | one-line reason | mutations (red/total) | behaviour before promotion | ordering dependency |
|---|---|---|---|---|---|---|
| #15 | 32e30aaf6c7b | REQUEST-CHANGES | deletion tool; 6 of 16 mutations survive, incl. the odb-sha cache key (a rewritten .odb can reuse a stale hash) and symlink-dir exclusion; ERROR/UNVERIFIABLE rows count as "recorded" | 10/16 | no (nothing is installed or wired by the PR) | none code-wise; hub cron + install is a separate COORD step |
| #82 | 68908797dff1 | REQUEST-CHANGES (frozen finding NOT fixed) | head blob is byte-identical to the one the mutation sweep froze: `DEAD_UNIT_HOLD_S = 0` leaves tests green | 0/1 re-run by me (M1); M3, M7, M8 of the sweep not re-run, head unchanged so still open | no | conflicts textually with #123 on ot_sweep.py (whichever lands second must rebase); #82's base predates #90 |
| #86 | bdaa8891d7fb | APPROVE (nit) | contract tested against the real gen_phys templates; 6 of 7 mutations red | 6/7 | no | none |
| #94 | 0073c1a7434c | APPROVE | one inert mutation, and it is an equivalent mutant; ledger and write paths all pinned | 9/10 | no (hub copy already patched live; gap_run.sh still `cd dirname`) | none |
| #99 | 1ec392152bc3 | REQUEST-CHANGES (minor) | tests derive their expectations from the module's own constants: widening REQUIRED_DIRS to include `physical` (the original defect) stays green | 5/7 | no | none |
| #107 | 2c3864815a1e | REQUEST-CHANGES (minor) | exit 0 when every run is UNKNOWN (cannot tell == pass), and the test pins it; `files == 0` check is a dead branch | 12/13 | no (read-only diagnostic) | none |
| #123 | c426734c1666 | REQUEST-CHANGES | BREAKS the ot-autoclean push: guard now loads ot_marker.py from its own dir, push ships only guard + not_record.py (reproduced: FileNotFoundError at import); 3 inert guards | 11/14 (3.12, with sibling suites) | no (after promotion: every pushed ot-autoclean host fails closed at guard import) | conflicts with #82 on ot_sweep.py; after #90 |
| #125 | d7286267a912 | APPROVE (with notes) | selector change is right and well tested at the core; 6 of 10 mutations survive (dotted imports, `from .x import y`, equivalents) | 4/10 (+1 in full suite) | no (ot-push-main runs from rt) | none; first merge to widened selection may surface previously unselected red tests |
| #126 | a248db313769 | APPROVE | new test loops both variables; 3 of 3 mutations red (with full tools/openroad_patches the file is 56 passed) | 3/3 | no | none |
| #130 | 51ac1f71c492 | REQUEST-CHANGES | no test at all; reverting the line to the old condition, or deleting the branch, leaves 90 tests green | 0/2 | no | none |
| #133 | 5eafd36671d3 | APPROVE (nits) | guard and message are pinned, incl. the "only when clock is a step" scope; 3 survivors are equivalent or the kitless advisory wording | 6/9 | no | none |

"Behaviour before promotion": none of these 11 reaches any host until rt promotion resumes (rt/current is 5bedadaebd82). Items marked "no" change nothing on a
running host today. The one that would change behaviour badly the moment it promotes is #123 (see below).

## Cross-cutting: merge results are not what I tested

I tested each PR head, not the merge result. #82's ot_sweep.py has no `_marker_live` / `marker_below` (those came with #90), so #82 was branched from a main
older than the one #123 targets. `patch --dry-run` of #82's ot_sweep hunks onto #123's file: 1 of 5 hunks fails (header / imports). #123's hunks onto #82's
file: 3 of 3 fail. So #82 and #123 conflict textually; the second to land needs a rebase, and the merged ot_sweep.py has not been run by anyone.
gh reports mergeable UNKNOWN for all but #15 (MERGEABLE, CLEAN).

---

## #15 MERGED-DRC scratch retirement  (32e30aaf6c7b)

Examined: 9 new files (828 diff lines): ot_mdrc_retire.py, merged_drc_recorded.py, run script, systemd service and timer, installer, hub push script, 2 test files.
Tests: 32 passed (test_ot_mdrc_retire.py + test_merged_drc_recorded.py) on 3.10.

What it does well: classification fails closed when the durable-record list is missing or stale (mutation red), a job is only deleted after `ot-delete --dry` and then the real call, the time budget is checked before the SHA read (red), the run script's per-invocation budget is tested with a stub. The real `ot-delete` CLI matches what the code calls (`--dry`, `SKIP <path>: reason` on stdout, rc 0).

Mutations (16, the harness grep-proves each applied):
RED: sha-not-in-recorded check removed; staleness age check removed; sha-not-in-exported check removed; exported-is-None guard removed; recorded-is-None guard removed; small-file size filter removed; `ok = True` in apply (nothing really deleted); builder `if not shas` empty-list refusal removed; builder `ODB_RX.fullmatch` removed.
GREEN (the guard could not fail):
1. `_jobdirs`: dropping `not os.path.islink(...)` -- 32 passed. A symlinked job dir is then a candidate. ot-delete SKIPs symlinks, so this is a second line of defence, but it is unpinned.
2. `record_odb_sha`: `ODB_RX.fullmatch` -> accept any string -- 32 passed (a non-hex value is never in the list, so the test passes by accident).
3. `_sha256_cached` key reduced from `path|size|mtime_ns` to `path` -- 32 passed. test_hash_is_cached_by_path_size_mtime does not catch it. Consequence: an `.odb` rewritten under the same path serves its OLD hash, and an unexported replacement could be judged "exported" and deleted. This is the loosening direction.
4. the pre-check `ot_delete(..., dry=True)` removed -- 32 passed (the real call still skips; the pre-check is a cost saver, equivalent here).
5. `"SKIP" not in output` dropped from `ot_delete()` -- 32 passed. Real ot-delete exits 0 on SKIP, so a SKIPped delete would be counted as deleted (inflated mb/count, no data harm). Only the fake in the tests ever prints SKIP with rc 0 in the dry call.
6. `# comment` skip in the builder, `os.replace` -> `os.rename`: equivalent mutants, noted only.

Design concern that no test addresses: "recorded" means ANY row of lanes/MERGED-DRC.tsv, whatever the verdict, including ERROR and UNVERIFIABLE. The scratch of an ERROR / UNVERIFIABLE job is exactly what the post-mortem needs (the 12-16 DISK-EPYC10 lesson, #82). I did not find a test with an ERROR row that must be kept. The key is the ODB sha, so a second job (re-run, duplicate queue instance, see #130's 48 duplicate instances) with the same ODB is also "recorded"; only ot-delete's running-process check protects it between steps. Unverified: whether record.json is written at job start (it would make an in-progress job a candidate).

Test vs fix: the ot-delete used in end-to-end tests is a 2-line fake (FAKE_DELETE / FAKE_SKIP); the real guard has not been run against these paths. I did not run it against a real tree.

Verdict: REQUEST-CHANGES. Pin the cache key (change a file's content with the same size and mtime_ns, or the same path/size with a new mtime, and assert a re-hash), pin the symlink exclusion, and decide explicitly whether ERROR/UNVERIFIABLE rows may release scratch (test either way). Disk-reclaim value is real, so this is worth fixing, not dropping.
Before promotion: no. Nothing is installed; the PR says the hub cron and install_mdrc_retire.sh are separate steps. Both would be deployments that delete data, so they need the fixes first.

## #82 ot_sweep delete manifest + 4 h hold  (68908797dff1)

Examined: 3 files (332 diff lines). Tests: 8 passed.
Question asked: were the earlier mutation findings fixed? NO.
Evidence: the head sha is 68908797dff1, the same ot_sweep.py blob the sweep froze (git hash-object of the head's ot_sweep.py = c05bcf7efc645f5e..., matching "c05bcf7efc64" in the frozen comment on this PR). No commit has been added since. I re-ran the headline mutation: `DEAD_UNIT_HOLD_S = 4 * 3600` -> `0`, then the PR's own file plus test_ot_sweep*.py: 13 passed, 0 failed. Still inert.
Cause confirmed in the source: tools/fleet/conftest.py (in this PR) does `os.environ.setdefault("OT_SWEEP_DEAD_UNIT_HOLD_S", "0")` for the whole session, and the new tests set their own window every time; the shipped 4 h is never exercised. The frozen sweep's M3 (only the first delete of a pass gets a manifest), M7 (state=running records) and M8 (only the first dead-unit path is held) I did not re-run; the head is unchanged so I report them as still open, not as re-verified.
Verdict: REQUEST-CHANGES, as already frozen. Minimum to lift: one case with the env unset that asserts `S.DEAD_UNIT_HOLD_S == 4*3600` and an end-to-end hold at 29.2 min with no override; the three siblings above.
Ordering: conflicts with #123 on ot_sweep.py (see cross-cutting). Before promotion: no.

## #86 dsdv_rebuild_kit stage-1 driver  (bdaa8891d7fb)

Examined: 2 files (258 lines). Tests: 11 passed (run with `--noconftest` as the PR says; the sparse copy needs physical/common_flow).
The test uses the templates gen_phys itself emits (RUN_KIT, RUN_DIE, and RUN_KIT through stage1_resume.stage1_runner), which is the right way round: the predicate depends on the OT_S1 token only, not a spelling.
Mutations (7, 6 red): predicate always passes (3 red); check() ignores driver_stage1_ok (1 red); refusal removed (2 red); install copy removed (2 red); chmod removed (1 red); rt driver lookup removed (1 red).
GREEN: `if not new["stage1_ok"]: new = None` for a stale driver found under rt dropped -- 11 passed. A stale rt driver is silently ignored (nothing installed). Failing safe, but unpinned.
Verdict: APPROVE at bdaa8891d7fb. Nit: add the stale-rt-driver case. Before promotion: no. No ordering dependency.

## #94 gap_audit absolute hub path  (0073c1a7434c)

Examined: 3 files (702 lines; two scripts imported from the hub, one test file of 21). Tests: 21 passed.
Mutations (10): `hub-coord` containment check removed (11 red); GAP-UNITS write moved to HERE (red); first_seen write to HERE (red); OWNER-ALIAS read to HERE (red); `HUB.is_dir()` refusal removed (red); env override removed (red); gap_collect host_probe read to HERE (red); BLOCKERS.dry to HERE (red); `OT_GAP_AUDIT_DIR` handling (red).
GREEN: `if p.is_dir(): return p` -> `if False` : 21 passed. Equivalent mutant (the fallback resolves to the same path on a host where ~/coord is not a hub symlink).
Note: test results depend on the host only through HUB_ABS existing; they passed on a host where it does not.
Verdict: APPROVE at 0073c1a7434c. Not verified: the claim that the live hub copy was patched and md5 of live GAP-UNITS unchanged (hub files, not read). The PR itself says the hub still runs its own copy until rt/current is repointed. Before promotion: no.

## #99 die_plan/conftest minimal cone  (1ec392152bc3)

Examined: 2 files (198 lines). Tests: 10 passed.
Mutations (7): `set` instead of `add` (red); REQUIRED_DIRS = () (10 red); suite advice always shown (red); `missing` computation broken (9 red); `absent_suite` always full (red).
GREEN: (a) REQUIRED_DIRS widened to `("physical/common_flow", "tools/autopilot", "physical")` -- 10 passed; the PR exists to stop advising `physical` (206 MB), and the widened guard plus remedy pass every test because the tests read `mod.REQUIRED_DIRS`. (b) FULL_SUITE_DIRS trimmed from 5 entries to 2 -- 10 passed (same reason).
So the tests agree with the module's constants. Fix: assert `REQUIRED_DIRS == ("physical/common_flow", "tools/autopilot")` and the shipped FULL_SUITE_DIRS value, and that the REQUIRED_DIRS remedy does not contain a bare `physical`.
The "45 modules fail collection" figure in the docstring is a manual measurement; I did not reproduce it.
Verdict: REQUEST-CHANGES (minor, one test). Before promotion: no.

## #107 fix_live  (2c3864815a1e)

Examined: 2 files (729 lines; 373 source + 344 test). Tests: 22 passed. Real git repos and real record files, not a text match, which is good.
Mutations (13): ancestry always True (3 red); ancestry reversed (7 red); GONE branch removed (2 red); `not rows` guard removed (3 red); exit-code always 0 (5 red); pid_start check removed (2 red); `start is None -> True` (1 red); `--running-only` with specs (1 red); `snapshot_commit` SHA check (1 red); missing spec dir (1 red); verdict always LIVE (3 red); UNKNOWN made an exit-1 (3 red, so the "UNKNOWN exits 0" behaviour is deliberately pinned by tests).
GREEN: `if files == 0:` -> `if False:` -- 22 passed. The empty-directory case then falls into `if not rows:` and still exits 2, the same message wording. This is the "early-out shares the code path" shape: the specific "no records found" message is unreachable, but the safety property survives because both paths exit 2.
Concern (my judgement, tests pin it the other way): exit 0 when every examined run is UNKNOWN (no pin, or commit not in this clone). For a tool whose question is "is fix F live", UNKNOWN is not a yes. The module docstring says "exit 0 only when at least one run was examined and none is NOT-LIVE or GONE". Consider exit 3 for UNKNOWN-only. Not blocking a diagnostic, but a script that gates on rc 0 would read "could not tell" as a pass.
Unverified: the ssh paths (`remote_records`, `remote_specs`) and the real-hub numbers in the PR body (needs 8 hosts). No test covers the remote path.
Verdict: REQUEST-CHANGES (minor): decide UNKNOWN exit semantics; add a remote-path test with a stub ssh. Before promotion: no (read-only).

## #123 ot_marker  (c426734c1666)

Examined: 6 files (630 lines). Tests: test_ot_marker.py is 12 tests; on 3.10 test_keep_max_s_has_a_single_home_and_is_asserted fails because it ast.parses every tracked file and one uses a 3.12 f-string (so on 3.10 that test cannot prove the cap mutation; I re-ran on 3.12, where all 12 pass). The discovery tests need a git repo; I made one in the copy. With the sibling suites (test_ot_sweep*, test_keep_renew, test_ot_delete_guard*, test_delete_manifest): 87 passed on 3.12.

BLOCKING DEFECT (reproduced). ot_delete_guard.py now does an unconditional
`spec_from_file_location("ot_marker", <dir of guard>/ot_marker.py); exec_module(...)` at import. tools/fleet/ot-autoclean.py `push()` (lines ~3323-3345 at this head) copies ONLY `ot_delete_guard.py` and `not_record.py` (plus wt-reaper.py and ot-autoclean.py) into the tools dir it ships to each host, and its own comment says the guard dies on FileNotFoundError at import when a sibling is missing ("without it every host run died on FileNotFoundError at import, so it travels with the guard"). Reproduction in the isolated copy: copy ot_delete_guard.py + not_record.py to an empty dir, `sys.path.insert(0, dir); import ot_delete_guard` -> `FileNotFoundError: ... /tmp/pushA/ot_marker.py`. Nothing in the PR touches ot-autoclean.py, and no test covers the push. Effect after promotion: every host that receives an ot-autoclean push has a delete guard that cannot be imported, so ot-autoclean and anything loading that pushed guard fails closed (no deletes) until a fixed push. Safe direction, but it stops the cleaner on exactly the disk-pressured hosts. Also check anything that copies ot_delete_guard.py alone (ot-retire-superseded-run.sh and ot-auto-retire-run.sh read it from rt/current/tools/fleet, which is a whole tree, so those are fine; I did not check ~/tools-patched copies, e.g. intel3's fleet-sweepguard-1214, which is a standalone copy and would need ot_marker.py too -- unverified).

Mutations (14, 3.12, with sibling suites): O_NONBLOCK removed (4 red); `errors="replace"` removed (3 red); islink check removed (red); `%` message built by concatenation (red); UNREADABLE -> ABSENT (3 red); KEEP_MAX_S 72 h (red, only on 3.12); ot_sweep unreadable -> not-live (2 red, in test_ot_sweep_marker_below.py); ot_sweep `is_marker_dir` removed (2 red); ot_sweep 10x cap (2 red); keep_renew classify bare `open()` (red, by the runtime discovery test); keep_renew marker_left_s bare `open()` (red).
GREEN (inert): (1) ot_delete_guard._read_marker: `state != OK` returns absent instead of present-unreadable -- 87 passed (fail-open on an unreadable marker, the exact class this PR exists for; the FIFO case is caught earlier by `stat_isreg`, so the new branch is only the mode-000 or race case). (2) delete_manifest._open_regular reverted to a plain `open()` -- 87 passed; the FIFO rule for the manifest reader is unpinned and the discovery test only watches `.ot-keep-until` opens. (3) keep_renew classify: `eff = min(until, mt + KEEP_MAX_S)` -> `eff = until` (the 48 h cap) -- 87 passed.
The test design is good (discovery by audit hook, child-process FIFO timeout that cannot be swallowed). One note: test_rule2_the_two_readers_agree compares guard and sweep readers, which share the same ot_marker read now, so it can only catch a divergence in the layers above the read.
Verdict: REQUEST-CHANGES: add ot_marker.py to ot-autoclean push (with the same fail-closed check as not_record.py) and a test that imports the pushed bundle from a temp dir; pin the three inert guards.
Before promotion: no change today. After promotion, as above. Ordering: after #90 (merged); conflicts with #82 on ot_sweep.py.

## #125 ot-push-main selects importers  (d7286267a912)

Examined: 3 files (430 lines). Tests: 11 passed on 3.12 (75 s: the discovery test indexes tools/fleet; needs a git repo, I made one).
Mutations (10): importer widening removed (6 red); function-local imports dropped (`tree.body` only; 2 red incl. discovery); `tests/` subdir dropped (red); SyntaxError no longer caught (red) = 4 red. One more run (full suite, `ast.walk` removed) confirms the discovery test fails when the widening breaks.
GREEN (6): `.py` guard removed (equivalent: a hyphenated name never matches a module); `not node.level` dropped (relative `from .widget import x` then selects, over-selecting; the test only uses `from . import widget` where module is None, so it never reached the clause); directory cache removed (only a performance claim); `a.name.split(".")[0]` and `node.module.split(".")[0]` dropped (dotted imports like `import pkg.mod` no longer select -- the "selects less" direction, unpinned); `-`->`_` translation in importers_of (equivalent).
The discovery test re-implements `imported_names` with the same AST logic as the code, so on the real repo it checks the code against itself; the unit tests are what actually pin behaviour. test_the_discovery_itself_can_fail mutates in-process and does fail when it should.
Unverified: the PR's numbers (427 -> 0, 2,173 modules) -- needs the full repo; I ran tools/fleet only.
Effect on the gate once promoted: ot-push-main will run more tests per push (the PR's measured growth). Any previously unselected test that is red on main (I know of the 4 failing queue tests in test_stage2_close.py per #133, and the py3.12-only syntax files that fail on 3.10) will start failing pushes that touch their modules. That is the correct outcome but plan for it.
Verdict: APPROVE at d7286267a912 with the notes (pin dotted imports and `from .x import y`). Before promotion: no (ot-push-main runs from rt). No ordering dependency.

## #126 kit_resume MIN/MAX_ROUTING_LAYER -> place  (a248db313769)

Examined: 2 files (43 lines). Tests: with tools/openroad_patches extracted, test_kit_resume.py = 56 passed. Without that directory 1 test (test_tables_equal_the_series_files) fails on the baseline too -- environmental, not the PR.
Mutations (3): both vars removed from the place table (red); MAX only (red); MIN only (red). The new test loops over both variables and checks both the decision and `config_var_stages`.
Correctness of "place not grt" rests on the PR's reading of gen_phys (est layers must match the router's range). I did not verify that, nor the "KW_RESUME_AUTO start grt reused 4 steps" run on c1x_C__t1 (needs the live kit).
Verdict: APPROVE at a248db313769. Before promotion: no. No ordering dependency.

## #130 watchdog: stopped lane script is a pause  (51ac1f71c492)

Examined: 1 file (20 lines, one condition widened from three binary names to any state-T process in the job cgroup). NO test added.
Mutations: (1) condition replaced by `if False:` -- 90 passed (test_watchdog.py, test_watchdog_frozen_1208.py, test_slow_abc.py, test_wave_longrun.py); (2) condition reverted to the old openroad/yosys/klayout form -- 90 passed. So the PR's own change, reverted or deleted, goes unnoticed; the existing tests only cover `cg_frozen` and `job_frozen` with an empty job.
Effect: `frozen` turns an ACT/FIX/STOP verdict into REPORT ("frozen cgroup ... not hung"), so a job with ANY single stopped process is never acted on by the watchdog. I agree the PR's claim that it costs a report, not a job, for the SIGSTOP case; a side effect is that a job that is genuinely hung AND has one stopped helper process is now never ACTed on. Worth a line in the PR.
Verdict: REQUEST-CHANGES: add a test with a fake /proc stat file in state T for a bash process and one in state S, asserting job_frozen True/False (fixture only needs `cgroup.procs` and `/proc/<pid>/stat`; test_slow_abc.py shows the shape). Before promotion: no (watchdog runs from the hub rt copy).

## #133 stage2_close: refuse --out outside --kit  (5eafd36671d3)

Examined: 2 files (182 lines). Tests: 9 passed.
Mutations (9): parse-time check removed (2 red); predicate always passes (6 red); `"clock" in a.steps` scoping removed (2 red); refusal drops the default suggestion (red); `out_under_kit` always True (2 red); advisory removed (red); `a.kit and a.out` without `not a.kitless` -- 9 passed (kitless runs have no --kit, equivalent); kitless advisory wording branch (`if kitless else why`) -- 9 passed (the message text for the kitless layout is unpinned); `"clock" in a.steps` as a substring instead of a list membership -- 9 passed (equivalent for the real step names).
The pairs_dump test grounds the guard in pairs_dump's own refusal rather than a message snapshot, as the PR says. The PR's 4 failing queue tests in test_stage2_close.py were not re-run.
Verdict: APPROVE at 5eafd36671d3 (nit: pin the kitless advisory text). Before promotion: no. No ordering dependency.

---

Not run / unverified (listed once): all host-side and hub-side claims (live hub copy of gap_audit, live numbers in #107 and #125, intel3 drift copies, real ot-delete against #15 paths, epyc10 sweep logs); the merged result of any two PRs; #82's M3/M7/M8 (reported from the frozen comment only, head unchanged); the 45-module and 427-module counts.

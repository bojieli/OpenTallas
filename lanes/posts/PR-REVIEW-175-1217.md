# PR-REVIEW-175 (Sonnet, independent) - VERDICT: REQUEST-CHANGES

PR #175, head aa873481254d0c3d84664a60f0982e13ad3d76d7 (claude/sweep-ctime-guard-1217b). Reviewed from `git archive <head> -- tools/fleet` (8.6 MB, deleted at end). Nothing merged/pushed/commented; no delete or --apply run anywhere. Only read-only ssh to epyc7 (cat unit, md5, log tail).

## Blocking
1. The PR breaks 2 existing tests (its "98 passed" claim does not reproduce). py3.12, `pytest test_*delete* test_guard* test_ot_sweep* test_ot_keep* test_retirement_guards test_pre_delete* test_low_stack_signoff_sweep` = 3 failed / 276 passed:
   - test_delete_safety.py::test_recent_scan_that_does_not_finish_refuses (line 67: expects "none", gets "written in the last 15 min (mtime or ctime): .../kit-wave/s81/items/x")
   - test_guard_running_only.py::test_recent_write_and_sealed_markers (line 73)
   - test_delete_safety.py::test_dot_lane_dir_with_the_queue_staging_hold_keeps_every_staged_input fails ALSO with OT_GUARD_RECENT_CTIME=0 -> pre-existing, not the PR's.
   Cause: both files' `_old()` ages a fixture with os.utime(path,(1,1)); utime itself bumps ctime, so the "idle after 15 min" fixture is now fresh by ctime. With OT_GUARD_RECENT_CTIME=0 both pass. Fix: those fixtures must monkeypatch G.RECENT_CTIME=False, or use the sleep-window approach (minutes=0.01) like the new tests. As is, the suite is red on this PR.

## Verified OK
- Diff read in full. The find expression `( ( -mmin -N -o -cmin -N ) -printf R -quit )` is correctly parenthesised; still ONE walk (no second scan; cmin costs no extra stat, find already stats each entry). 
- Fixtures I measured (ext4): same-fs `mv` updates the ctime of the MOVED entry (the top dir) but NOT of files inside - still caught because find starts at t and includes t; a sweep target that is an ancestor of a moved-in subtree sees the subtree's ctime. `touch -d`/utime by the copier DOES bump ctime (cannot hide). Hard-link creation bumps the source inode's ctime. chmod -R bumps ctime. Plain reads / `ls -lu` (atime) do NOT bump ctime and `find -cmin` itself does not touch it -> scanners do not create a permanent hold.
- 11 new tests pass. I ran 11 mutations against the new test file: ctime flag off, -o->-a, -cmin sign, dropped inner paren, dropped `,`, -cmin->-mmin, wording, post-guard probe forced True, warning disabled, summary field forced active: all RED. One survivor: removing `-quit` (perf only, behaviourally equivalent; harmless). Note -quit means keep-markers listed after the first hit are never read: pre-existing.
- Exit code unchanged (run() returns 0). Summary row gains an additive key `lane_post_guard`; readers of "summary" in tools/fleet (auto_clean_hub, ot_fairshare, wt-reaper) are other logs; none parses this key. The liveness-log summary (G.log_liveness, --apply to /srv only) does NOT carry the field, only the --log row does. The stderr warning goes to the journal every hourly run (noise only).
- Interim on epyc7: md5 ot_delete_guard.py 001e42ac2f5573f4968be9ffbbcab20b and ot_sweep.py 3ae9e9b0a1b0a90c3fa862ef6e8e6e43 match the PR text; drop-in 60-ctime-guard.conf present and overrides 50-markerguard; systemd Environment= empty.

## LOUD: the fix protects a copied tree for 15 minutes only
A handoff copied/restored 2 h ago with preserved mtimes, no process and no .ot-keep-until is STILL deleted at the next sweep. The timer is hourly (epyc7: pass starts 05:02, runs ~380 s), so a restore is covered only if the sweep reaches it within 15 min of the copy: roughly 25 % of the cycle. The PR body does say "Not in this PR: a build-host lane-activity rule ... proposal only", but at the very end; the title/summary read as if the class of loss is closed. It is not. Request: say in the first line of the PR that this only widens a 15-minute window. The real protection must be a lease (.ot-keep-until written by the restore/copy tooling, or required by the sweep for any dir > N GB without a live process) or a hub-synced lane-activity file. Cheap interim: a separate, longer ctime window (60-120 min) so a copy survives at least one full sweep cycle.

## Smaller findings
2. Silent disable: `OT_GUARD_RECENT_CTIME=0` is read at import; a stray Environment=/drop-in/EnvironmentFile on ot-sweep.service turns the fix off with no trace; the summary row does not record the guard mode. Request: summary field `recent_guard: mtime+ctime|mtime-only` (plus RECENT_MIN) and a stderr warning when off.
3. ctime churn is over-protective only: ot_store.py stage / os.link dedup bump ctime of shared inodes, so a cold tree sharing hardlinked inodes with an active job dir keeps being refused while the other side is linked/chmodded. Safe direction; visible in the existing recent-write histogram. A tool running `chmod -R` hourly on a lane would pin it forever (none found in tools/fleet).
4. NFS / overlay / bind: NOT tested. Bind mounts share inodes. NFS ctime is server-side (client/server clock skew matters). The "birth time" remark in the comment is irrelevant to the code (only -cmin is used).
5. New idle test relies on a 0.6 s window and sleep(1.4): fine but timing-based; provide one shared "idle" helper so other fixtures do not hit finding 1.

## Not run
Real-host dry run; the other 6 hosts' md5; NFS/overlay; whole-repo tests beyond the fleet guard/sweep set; byte comparison of the interim patched copy against the PR head; intel2:/tmp/ff-sweep-ctime.diff not fetched.

Repro for the blocker: `git archive aa873481 -- tools/fleet`, then in tools/fleet `python3.12 -I -m pytest -q test_delete_safety.py test_guard_running_only.py`.


---
# ROUND 2 - head c491f1c14092decd1d4f24a1cf52ef3f95add134 (merged main 60e5b55f) - VERDICT: REQUEST-CHANGES (one design defect; everything else verified)

Method: path-limited archives (tools/fleet) of the head and of 60e5b55f, `diff -ru` main vs head (the real delta), 18 MB, deleted at the end. No --apply, no delete, ssh read-only (md5sum, systemctl show).

## (1) Tests - round-1 blocker FIXED
- The seam `G.CLOCK` is what makes the 3 fixtures idle; no test sets OT_GUARD_RECENT_CTIME=0. Mutations: guard ignores the seam (`CLOCK()` -> `time.time()`): ctime tests and test_recent_scan_that_does_not_finish_refuses fail. Fixture clock set to +0 days (ctime fresh) in test_delete_safety: fails; same in test_guard_running_only: test_recent_write_and_sealed_markers fails. All red.
- Main vs head, 53 guard/sweep/delete/keep/lease/autoclean/holder/pending/retirement/pre-delete files, per-file timeout 90 s (the author's totals differ because the file set differs): MAIN 551 passed / 2 failed; HEAD 566 passed / 2 failed (+15 = the new ctime file). The 2 failures are identical on both: test_delete_safety (ModuleNotFoundError merged_drc_queue) and test_pending_adoption_guard Newer::test_refuse_calls_it_before_the_protected_list. test_dr_holders.py hangs >90 s on BOTH (excluded, pre-existing). Reproduced: no regression from the PR.

## (2) Window - DESIGN DEFECT: the effective window for EVERY write is 180 min, not 15
The rule is `-newermt now-15m -o -newerct now-180m`. An ordinary write bumps ctime together with mtime, so any file written in the last 3 h is refused; the 15-min mtime clause is dead code. Measured with the seam on a plain freshly written file: refused at +5, +20, +60, +170 min; idle only at +190 min. So "ctime-only 180, mtime 15" is not what ships: idle reclaim of finished job dirs (the sweep's main business, plus the per-file callers of recent_write_refusal, ot_delete_guard.py:2018) is delayed by up to 3 h plus one sweep cycle for ALL data, on hosts that run near disk floors. A 12x latency change on the common path, not just for copies.
Things that assumed 15: the docstring ("an idle dir passes after 15 min"), OT_GUARD_RECENT_MIN, the histogram wording, and test_the_mtime_window_stays_15_minutes (passes only because ctime covers it).
Mutation proof: dropping the mtime clause (threshold in the future) leaves ALL tests green (survivor): the tests cannot tell.
Fix options: (a) keep ctime wide but exclude plain writes: `-newerct now-180m` as prefilter with `-printf '%T@ %C@\0'` and refuse when mtime < 15 min OR (ctime < 180 min AND ctime - mtime > 60 s), i.e. only ctime moves that are not writes; (b) accept the 3 h delay as policy, say it in the PR title/body, fix docstring/wording/test name and delete the dead mtime clause.

## (3) Summary row / warning
`recent_guard: "mtime+ctime"|"mtime-only"` sits next to `lane_post_guard`; stderr warning when OT_GUARD_RECENT_CTIME=0. Mutation (mode forced to mtime+ctime): mode tests red. Readers: grep over tools/fleet finds no consumer of lane_post_guard/recent_guard; the only readers of the summary key set are tests (marker_scan fields) and they pass. NOT checked: scripts under ~/coord outside the repo that may parse ot-sweep log.jsonl. The field is only in the --log row, not the liveness log. A stray env disable is now visible (row + stderr).

## (4) Interim copies
epyc7 and epyc9 (read-only ssh): ~/tools-patched/fleet-ctime-1217b/fleet/ot_delete_guard.py md5 3bbdc525d4943964f4e4d97c24f3b697 and ot_sweep.py md5 602e43cfefa2754be890610edcfa86b3, both equal to the same files extracted from c491f1c1. `systemctl --user show ot-sweep.service`: DropInPaths 50-markerguard.conf + 60-ctime-guard.conf; ExecStart = /usr/bin/python3 -I /home/ubuntu/tools-patched/fleet-ctime-1217b/fleet/ot_sweep.py ... --apply; Environment= empty. The other 5 hosts were not checked. These live copies carry the same 180-min-for-everything behaviour as finding (2): expect more `recent-write` refusals and slower reclaim from the next pass.

## (5) Mutants
The author's 9 mutants were not given to me; I did not run them. My 9 on the head: seam ignored, 2 fixture seams neutralised, ctime window narrowed (max -> mins), CTIME_MIN default 180 -> 15, ctime clause dropped, -newerct -> -newerat, mode inverted: all RED (8). Survivor: mtime clause dropped (see 2).

## Round-2 verdict
REQUEST-CHANGES on item (2) only. Round-1 blocker fixed, interim copies verified, summary field and warning fine. APPROVE once (2) is resolved: either implement (a), or state option (b) as policy in the PR and make docstring/wording/test name honest.


---
# ROUND 3 - head 116715a29dada479b3e801968c5b18b9f9d5fd37 (delta vs c491f1c1) - VERDICT: APPROVE (code); one non-code condition: refresh the PR body

Method: path-limited archives (tools/fleet) of both heads, `diff -ru`, synthetic fixtures with the G.CLOCK seam on ext4, no --apply, hosts read-only.

## Fixtures (clock seam; R = "written in the last", C = "copied, restored or relinked", idle = None)
- plain write: +5 R, +14 R, +20/+60/+170/+190 idle  (the round-2 defect is fixed)
- cp -a (old mtime, fresh ctime): +5/+20/+100/+170 C, +190 idle
- write then mtime set back 5 d: +20/+170 C, +190 idle; write then `touch -d now-61s`: +20/+100 C, +190 idle (the 61 s attack is caught)
- one old file chmod'd inside a tree: whole target refused (C) +20/+100/+170, idle +190; one file renamed within the tree: same; only a subdir chmod'd: same. Judgement: acceptable (3 h of extra protection for a tree someone just modified; over-protective direction only). Trees sharing hard-linked inodes with ot_store staging / dedup get the same 3 h pin whenever the other side is linked: bounded by that activity.
- mtime 2 h in the future: R (refused) until real time passes the mtime, then idle: safe direction.
- directory target: find walks the target and every entry; a ctime-ahead entry anywhere (including a subdir) refuses the whole target.
- Not clean in my fixture: "write then touch -d now-50s" (my fixture also aged the directory, so it read C); the sub-60 s skew boundary is not pinned by the PR's tests (see mutants).

## Tests
Same 53/54-file set, per-file 90 s timeout, test_dr_holders excluded (hangs on main too): HEAD 569 passed / 2 failed; the 2 are the same as on main (merged_drc_queue missing; pending_adoption Newer). New tests include plain-write idle at +20, mtime-set-back, chmod, wording, histogram: pass.

## Mutants (11 mine/author's classes, run on test_ot_delete_guard_ctime_1217 + delete_safety + running_only + kitscope, baseline failure excluded)
- mtime clause dropped: RED (7). Skew test dropped (`if True`): RED (2). Skew always false: RED (10). Skew sign flipped: RED (10). Window narrowed (max->mins): RED (3). Wording back to "written in": RED (5). ctime clause off: RED (10). C record ignored: RED (10). Sweep histogram class dropped: RED (1).
- SURVIVORS (2): (E) skew threshold default 60 -> 100000 s: all green, because the tests only use 5-day skews; the 60 s boundary (the very thing round 2 added) is not pinned: add a test with mtime = now-61 s (refused) and now-30 s after a write (R only), then idle at +20. (J) `ev result` not set to "hit" for a copied hit: cosmetic evidence field, untested.

## Perf
100k chmod'd old files in one tree: 0.19 s, find stdout 12 MB (about 120 B/record). The copied-class prints every ctime-fresh entry (no -quit for C records): a 5M-file freshly copied tree costs ~600 MB of captured stdout in the python process. Worth a note/limit (e.g. cap the records read, or `-quit` after the first record when `ct-mt` is already known large via a second `find -newerct ... ! -newermt <ctime-60s>`), not blocking.

## Wording / honesty
Docstring, refusal text ("copied, restored or relinked in the last 180 min (ctime ahead of mtime ...)"), test names, sweep stderr text and histogram class are consistent with the new rule. PR BODY IS STALE: it still says head c491f1c1 and "ANY tree touched in the last 180 min is now protected (idle reclaim delayed up to 3 h)", which is false for 116715a2. It must be refreshed before merge (that statement, the "(mtime or ctime)" wording and the counts). Not claimed any more than delivered otherwise: the body still says plainly what is not covered beyond 180 min.

## Installed copies
epyc7 and epyc13 (read-only): ~/tools-patched/fleet-ctime-1217c/fleet/ot_delete_guard.py md5 18eaaa391701bb28371fa46817e2785c, ot_sweep.py 4d9d2194dc6db1ac89fa6dbd05caf94c = md5 of the files extracted from 116715a2. DropInPaths 50-markerguard.conf + 60-ctime-guard.conf; ExecStart argv = /usr/bin/python3 -I /home/ubuntu/tools-patched/fleet-ctime-1217c/fleet/ot_sweep.py ... --apply; Environment= empty. Other 5 hosts not checked.

## Verdict
APPROVE the code. Conditions (non-blocking for the merge button but required): refresh the PR body; add the 61 s / 30 s boundary test (survivor E).

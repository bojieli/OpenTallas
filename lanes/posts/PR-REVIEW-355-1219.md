# PR-REVIEW-355-1219 -- head 62ec4efb543053ab2db7373d6b2c8b88fda8f89f -- VERDICT: REQUEST-CHANGES (one medium, rest low)

Method: path-limited git archive of tools/fleet for the PR head and origin/main into /tmp/r355/{pr,main}; no delete/replicate run; mutants on a private copy.

## Findings, ranked
1. MEDIUM - ptext passthrough REPLACES the fresh holder scan instead of adding to it (ot_delete_guard.py _partial_holder, line ~1118).
   Before #355 every partial check was live_usage_refusal(partial, fresh=True). Now any non-None ptext is used as given. Real callers that pass one:
   - ot_disk_autoprune.verdict: ptext = procs_text(), one /proc snapshot taken at batch start (ot_disk_autoprune.py:140), reused for the whole batch; it is a plain str, so it has no `.blind`
     attribute and the fail-closed "cannot read other users' processes" branch is lost.
   - kit_slim: ctx.ptext = g.live_text() (20 s cache, taken once per run, kit_slim.py:414), reused per candidate.
   A holder (the new cat, or an rsync) that starts after the snapshot is invisible: false delete of a live partial for these callers. An empty ptext ("" passed
   by a caller) is also taken as "no holder" and the new test test_a_caller_supplied_ptext_is_used... asserts exactly that (locks the hiding in).
   Fix: treat ptext as an additional source: refuse if live_usage_refusal(partial, ptext) OR the cached/fresh scan refuses (or only skip the fresh scan when ptext is
   non-empty AND was taken within the TTL). Keep the test, add "stale ptext + real holder still refuses".
2. LOW - 5 s cache can miss a holder that appears inside the window (answer None cached). Reachable path: ot-autoclean.py delete() calls guard_refuse(f) per file and
   then deletes directly (no fresh re-scan; ot-delete does re-scan fresh at ot-delete:107, so ot-delete callers are covered). Case: partial just mkdir'ed, scan lands
   between mkdir and cat start (or a manual rsync resumes into an old partial) -> None cached up to 5 s, autoclean may unlink files of the live partial in that window.
   Worst case: up to 5 s of per-file deletes in a partial; replicate's digest check then fails (CHECK-FAIL, rc 4), so loss is a wasted copy, not a silent bad tree.
   Before the PR this was a per-file fresh scan. Acceptable if documented; cheap hardening: do not cache None answers when the partial's mtime is < TTL, or cache only refusals.
3. LOW - holder start is not verified. Remote variant: ssh failure (ConnectTimeout, BatchMode) leaves no holder and nothing notices; local Popen is fine. Also no
   ServerAliveInterval, so on a half-open TCP link a remote cat can outlive the tool until sshd times out (bounded, no permanent pin).
4. LOW - test gaps (survivors, see below).

## Questions asked
(1) Holder lifetime: exists from mkdir to the finally after the rename (cwd = stage, then the final dir after mv; verified by the spy test: >=1 holder at every digest check, 0 after).
   SIGKILL of the tool: tested locally (child with cat holder, os.kill(self, 9)): cat gone within 1 s (stdin pipe EOF; python pipes are CLOEXEC, later children do not inherit the write end).
   Remote: ssh stdin EOF is forwarded to remote cat; same. No orphan holder pins a path forever; worst case is the half-open-link delay in finding 3. SIGINT runs finally; SIGTERM dies, pipe closes.
   rsync failure / CHECK-FAIL return normally and release (tested); partial then correctly unprotected (rule 6). pid reuse: guard keys on any process, not the pid in the name; a reused pid only reuses the stage name (pre-existing mkdir -p behaviour).
(2) See finding 2.   (3) See finding 1.
(4) Guard suites (test_ot_delete_guard*, test_guard_*, test_coord_branch_guard; archived_bytes needs auto_export, collection error on both): in my copy 1 failed / 201 passed on BOTH PR and main, same failing id
   (test_coord_branch_guard::test_normal_coord_commit_operations_still_work); I could not reproduce "9", but PR and main are identical, so nothing is introduced.
   Claimed "50 tests": pytest gives 38 (sealed_partial) + 6 (tree_replicate) = 44, all pass; the PR body says "44 + 6", i.e. 44 is the total. Cosmetic.
(5) Mutation (21 mutants, cleared pycache, the two touched test files): 18 RED incl. dot-escape, start 6/1/4, ptext ignored / not passed (both hops), cache never used / never expires / const keys, fresh dropped, ptext cached, holder never started / never released / cwd not stage / release nothing.
   SURVIVORS: (a) default TTL env value 5 -> 500000 (only tests that set TTL pass); (b) holder started AFTER the first rsync (tests look at the digest checks only); (c) release only on the non-exception path (no test raises inside replicate); (d) stdin not closed so the kill fallback runs (equivalent, harmless).
   Add: assert default PARTIAL_HOLD_TTL_S == 5 (or <= 10); a holder-present assertion inside rsync_cmd/sh; an exception-raising replicate test.

## What is good
Holder is a real process (rule 6), regex dot fix is covered, TTL cache is per partial, refusals cached conservatively, ot-delete keeps its own fresh pre-delete scan.

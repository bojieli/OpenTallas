# PR-REVIEW-256-GLANCE-1218 (independent, read-only)

Head verified with gh: 98caba147f5a175050f3d53f6c4e7b1db3778630 (OPEN), "yosys_eq: verdict line when a job dies, docstring fix, fake-yosys gate test (#176 follow-up)". Sources by path-limited archive of that sha; fake yosys plus one real yosys 0.68 run.

## VERDICT: APPROVE (test gaps only, non-blocking)

Both #176 findings are fixed and the claims hold.

- Tests: `tools/s81_slice/test_yosys_eq.py` 5 passed.
- Finding 1 (a job dies, exit 2 with no verdict): fixed. `|| true` on both status `sed` substitutions; a dying proof job now prints `xs4: NOT PROVEN rc=3 ()` and `YOSYS_EQ_GATE FAIL`, exit 1. The test is live: with the proof-sed `|| true` removed it goes red.
- A dying CONTROL job (the PR's test kills only xs4; I ran a fake yosys that exits 3 for xs4_ctl): prints `xs4_ctl: yosys rc=3 without an unproven-cell count: the control did not run to the verdict -> FAIL`, then `YOSYS_EQ_GATE FAIL`. Correct; the previously dead branch is now reachable.
- Finding 2 (docstring): corrected as described; it no longer claims a flip control.

## Mutants on run_eq.sh (10, against the PR's 5 tests)
RED 6: proof `|| true` removed; proof `bad=1` dropped; control-proven `bad=1` dropped; version gate removed; final `exit $bad` -> 0; verdict line forced to PASS.
INERT 4 (test gaps, not script defects):
1. control-sed `|| true` removed: no test kills a control job. I verified the behaviour by hand (above); add a `die:xs4_ctl` scenario.
2. proven count 0 allowed (`[1-9]` -> `[0-9]`): no zero-cell scenario.
3. "Equivalence successfully proven" message not required: no scenario with a count line but no message.
4. the control `did not run to the verdict` branch's `bad=1`: its exit code is untested (same scenario as 1).

## set -e interplay elsewhere in run_eq.sh (every command read)
- `rc=$(cat $n.rc)`: each job subshell always writes its rc file, so only a SIGKILL of that subshell would leave it missing; the script then exits 1 with a `cat` error and no verdict line. Narrow and fail-closed. Optional: `|| echo 255`.
- `cp ... "$O/lib/"`, `cp "$S/$f"`, `mkdir -p`: a failure aborts with the tool's own stderr and exit 1, no `YOSYS_EQ_GATE` line. These run before any proof; fail-closed and explicit enough.
- `ver=$("$Y" -V 2>&1 | head -1)`: pipeline status is head's, safe. `Y=$(command -v yosys || true)` guarded. `vn=$(echo | sed)` safe.
- `[ -n ${1:-} ] && {...} || { REFUSE }` is an and-or list, exempt from -e; correct.
- `wait` with no arguments returns 0; job failures travel in the rc files.
No other command can kill the script silently after the jobs have run.

## Real yosys, full run at this head
Yosys 0.68, before = `6ce99f7f130^`, after = tree at the PR head: rstop PROVEN (30093 / 0), xs4 PROVEN (38217 / 0), rstop_ctl UNPROVEN (2208), xs4_ctl UNPROVEN (1103), `YOSYS_EQ_GATE PASS`, exit 0. Identical to my earlier run and to the #176 PR text.

No live state, count or COUNT-CHANGES effect (writes only to the fresh outdir).

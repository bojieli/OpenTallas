# PR #383 review: flow-refresh record tied to a real committed wrapper version

- PR: https://github.com/bojieli/OpenTallas/pull/383 (hardening of the labelled M9 fallback from #373)
- Head reviewed: `e755a0188374e0a4248b3a20663c1fbfac3d60dd`; merge base with main `aed02596d0ec`
- An earlier head (`82466989bf0d`) was probed and withdrawn by the author before a verdict; its findings are at the end.
- Read-only: nothing merged, no PR comment, nothing written on the hub or on any build host. Real kits on four build hosts were sampled by piping a read-only script over ssh stdin.
- Method: path-limited `git archive` of head and base; the receipt and exception suites; the blob table rebuilt from git history; 4 reviewer probes; 43 source mutations, all run by me on this head.

## Verdict: APPROVE

The new rule does what it says, costs honest kits nothing on today's fleet, and the residual is stated correctly in the PR body. Three small follow-ups below.

## Verified (COORD points 1 to 4)

**(1) The 41 ids are the wrapper path's history.** `git log --format=%H <head> -- physical/common_flow/grt183_make.sh` gives 41 commits; `git rev-parse <commit>:<path>` gives 41 unique blob ids, and that set equals the shipped table exactly. `--full-history` (407 commits) yields the same 41 ids. Every entry is 12 lower-case hex. No table id is any other file in the head tree. The wrapper at the PR head (`ea4b7185c563`) is in the table. How it was generated: the PR ships no script, only a one-line recipe in the `known_wrapper_blobs` docstring. The recipe is reproducible (my rebuild is `/tmp/r347/scripts/blob_table_383.py`), but a small committed generator plus a test that the table equals the history would be better than a test that only checks the current wrapper.

**(2) The table is read from the tool's own directory.** `WRAPPER_BLOBS` is `grt183_make_blobs.txt` beside `m11_exception.py`, never a path under the kit. Probe: a `grt183_make_blobs.txt` dropped into the kit, naming an edited wrapper's blob, changes nothing (rc 2).

**(3) Behaviour.**

| Case | Result |
|---|---|
| honest record, rt version pruned (path does not exist) | rc 0, labelled |
| honest record with no `rt` field | rc 0 |
| `rt` = the kit dir; `rt` = `/` (my earlier probes) | rc 0: rt is no longer read, so these are just honest-shaped records |
| edited wrapper + a record naming its own blob | rc 2 |
| edited wrapper + a record naming the real wrapper's blob | rc 2 |
| blob of another repo file (`failfast_rules.py`) | not in the table |
| round-2 one-line echo (plain string) | rc 2 |
| stated residual: `rm` receipt + `touch` an unedited wrapper + echoed record with its blob id | rc 0, label and epoch in the row (as the PR body says) |

Fleet check: on epyc13, intel3, epyc7 and epyc9 the new rule passes 153 of 154 real kits that have a wrapper replacement record (47/47, 16/17, 61/61, 29/29). The one miss is a kit whose wrapper changed after its record. Under the withdrawn head 49 of 64 sampled honest records were refused.

**(4) The teardown ERROR.** `test_an_unlistable_arm_dir_admits_nothing` passes here at the head and at the merge base, alone and inside the suite; I could not reproduce an ERROR in my environment at either. What does fail at both head and base is a different test, `test_a_record_under_an_unconfirmed_struck_or_expired_row_keeps_the_old_stack_mark`: it has been red on main since #379, because its control row is a `counted` M11 row with a blank sha, which #379 made non-granting. That test needs a sha on the control row. Neither is caused by this PR.

## Findings (all follow-up grade)

1. LOW-MEDIUM: the older fallback is now the cheaper route. The `kit wrapper predates it` path (wrapper without the stamp) does not use the table. Probe: a kit whose `grt183_make.sh` is the bytes of another file has no stamp and gets that label, rc 0. So `rm` receipt + editing the stamp comment (two commands, known since #368) still yields a labelled row, cheaper than the three-command residual on the path this PR hardens. Applying the table there as well (an old-wrapper kit's wrapper must be a committed version) would close the edited-stamp route.
2. LOW: a missing table file raises `FileNotFoundError` out of the writer (probe) instead of a `REFUSED` line. Nothing is written, so it fails closed, but a tool copy deployed without the table would crash with a traceback.
3. LOW: table maintenance. A wrapper change needs a new line; the PR's test catches a missing current blob. An rt built from a commit whose wrapper is not in main's history would be refused (none seen on the fleet).

## Mutation: 43 applied, 36 red, 7 survived

| id | broken | reading |
|---|---|---|
| F18 | an existing receipt is ignored when the wrapper is newer | still untested, although the PR body states "an existing receipt still wins". The code is right (my earlier probe: receipt present + newer wrapper + verifying record + edited placement is refused by the receipt). Missing test |
| H02 | `new` compared on the first matching item instead of the last | untested: needs a record with two `grt183_make.sh` items |
| K05 | table matched by a 6-hex prefix | untested; would need a crafted near-collision |
| H11 | plain-string items "count" | equivalent: a string item has no `.get`, the record is skipped either way |
| K04 | table also read from a kit dir named by an env var | artificial mutant of mine, no test sets that variable; the real path is checked by the probe in (2) |
| F03 | wrapper mtime equal to the log counts as newer | masked by the record-newer-than-log check, as in #373 round 2 |
| F06 | unreadable evidence mtime allowed | equivalent, as before |

Red: table check removed, inverted, any 12 hex accepted; `new` unchecked; blob id not a git blob id; 40 hex; exact basename (endswith, substring); wrapper bytes not passed; rt consulted again; and all earlier guards of #368 / #373 (refusals, labels, zones, latest record, cancel cite, macro rule, wiring of the three row types).

## Withdrawn head `82466989bf0d` (for the record)

The rt-directory check there was vacuous (`rt` = the kit dir, or `/` plus the kit path, passed with the right blob id) and refused most honest records because rt versions are pruned within days. The author dropped it; the PR body now says why.

## Reproduce

`/tmp/r347/scripts/blob_table_383.py REPO HEAD`, `test_probes_383b.py` (run from `tools/die_plan` of the head tree), `sample_refresh_383b.py` (read-only, piped over ssh stdin), `spec_383b.py` with `mutate_cwd.py`, `mutation-run-383.log`. Tree copies deleted.

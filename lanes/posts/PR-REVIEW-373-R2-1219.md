# PR #373 review, round 2: labelled M9-receipt fallback for kits refreshed after their M9 failure

- PR: https://github.com/bojieli/OpenTallas/pull/373
- Head reviewed: `83b4d8a28181bb6027821888bb92468f5d1ff3a8` (round 1 was `554a5d0ca633`); merge base with main `e5e27d9c5130`
- Read-only: nothing merged, no PR comment. One slip to disclose: while sampling real `flow_refresh.jsonl` records on the hub I wrote a temporary file list to `/dev/shm` there and removed it in the same command. It was outside the coord tree and I confirmed it is gone, but it was a write on the hub host.
- Method: path-limited `git archive`; the receipt and exception suites (235 passed, run from `tools/die_plan`); 5 reviewer probes; 32 source mutations, all run by me on this head; a read-only sample of real refresh records and host time zones.

## Verdict: APPROVE

The round-1 blocker is closed, a plain touch no longer works, and the honest case still passes with real record shapes. The fallback is now no cheaper to abuse than the path that already existed after #368. Two things to add in a follow-up: the PR body does not state that the refresh record can be forged, and the record check can be tightened at no cost to honest kits (finding 1).

## Verified (COORD points 1 to 3)

| Point | Result |
|---|---|
| (1) cancel-row cite, new-wrapper kit, receipt deleted, wrapper untouched | refused (rc 2). Still refused with a refresh record and a newer wrapper. Old-wrapper kit on the same cite: rc 0, label `kit wrapper predates it` (as before) |
| (2) `rm` receipt + `touch` the wrapper, no refresh record | refused: "flow_refresh.jsonl has no record of a refresh that replaced it after the log: a touch is not a refresh" |
| (3) honest refreshed kit | accepted, label `wrapper refreshed after log; mtime rule) [flow_refresh record at epoch N]`, with the record in the shape the refresher writes (`t`, `stage`, `rt`, `host`, `replaced: [{file, src, old, new}]`) in UTC and in PST |
| time zones | UTC, GMT, PST, PDT accepted; `CET`, no zone and `+0000` are treated as absent (refused) |

Fleet check for (3): on the hub, real `flow_refresh.jsonl` records carry `t` as `YYYY-MM-DD HH:MM:SS PST` (hub) or `... UTC` (epyc7, epyc13, intel3 report UTC). Both are understood, so an honest refresh on any current host is read.

## Findings

### 1. The refresh record can be forged with one line (COORD point 4)

`flow_refresh.jsonl` is a plain file in the kit, appended by `tools/autopilot/kit_flow_refresh.py`. It is not signed or hashed, and the lane owns it. Probe `test_4_forged_refresh_record`: `rm` the receipt, `touch` the wrapper, and append `{"t": "<time> UTC", "replaced": ["grt183_make.sh"]}`. rc 0 with the `wrapper refreshed after log` label.

- Cost: three commands. After #368 the existing fallback path already took two (`rm` receipt + edit the stamp comment), so this PR adds no cheaper route.
- Detectability: the row carries the label and the record's epoch, both visible in the dry diff. A forged minimal line stands out against a real one, which has `stage`, `rt`, `host`, `sha` and a `replaced` entry with `src`, `old` and `new` blob ids.
- The checker does not use any of that. It accepts a bare file name string and compares only the name and the time. Cheap tightening that costs honest kits nothing: require the dict form with `src`, `old`, `new`; require `new` to equal the git blob id of the kit's current wrapper; require `rt` and `host`. Still forgeable by a lane that means it, but it then has to compute a blob id and copy the real field set.
- The PR body lists what the fallback requires but does not say the record is lane-writable. Please add that sentence, as #368's body now does for its residuals.

### 2. LOW

- Mutation survivors (below) show three untested details; the code is right in each.
- The PR also adds `test_pin_track_two_candidate_rtl.py`, which has nothing to do with this gate. It passes; it would be cleaner in its own PR.
- A build host in a zone outside the four known names would have its honest refresh treated as absent (refused). None exists today.

## Mutation: 32 applied, 28 red, 4 survived

| id | broken | reading |
|---|---|---|
| F06 | unreadable evidence mtime allowed at the wrapper test | equivalent: the checks after it refuse the same condition |
| F03 | wrapper mtime equal to the log counts as newer | now masked: the refresh record must still be strictly newer than the log, so the outcome only differs when the wrapper mtime equals the log exactly and a newer record exists |
| F18 | an existing receipt is ignored when the wrapper is newer | was red in round 1; now the fallback it drops into needs a refresh record, so no test sees it. Missing test: receipt present + newer wrapper + refresh record must still be judged by the receipt |
| N06 | wrapper matched by substring instead of basename | a record naming e.g. `grt183_make.sh.bak` would count; the PR's basename test does not cover a longer name |

Red: every round-1 guard (refusal, strictness direction, unreadable wrapper mtime, labels, macro rule, stamp test, message, waiver / full / provisional wiring, kit-log evidence time) and the new ones (cancel cite, record required, record must postdate the log, equal time, other file, unknown zone, PST offset, latest record decides, garbled line, epoch in the row, plain-string entries).

## Reproduce

`/tmp/r347/scripts/test_probes_373_r2.py` (run from `tools/die_plan` of the head tree), `spec_373_r2.py` with `mutate_cwd.py`, `mutation-run-373-r2.log`. Tree copy deleted.

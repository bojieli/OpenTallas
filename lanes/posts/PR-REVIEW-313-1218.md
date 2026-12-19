# Review PR #313 "ot-run: the disk-ETA / lane hold is advisory (owner 12-13)"
Head: e27cb678dd7f1ac4bfdeaabeb7db6fa7e42d714f   Reviewer: independent, read-only (git archive of head into /tmp, removed after)

## Verdict: APPROVE (at e27cb678), with non-blocking findings

## 1. Does it do what it claims
Yes. `drop_eta` (tools/fleet/ot-run ~1585) now keeps the host and emits one `ot-run: ADVISORY <host> (admitted, not held; ...)` line when `lane_hold_refusal` or `eta_refusal` fires, unless `ETA_HOLD` (env `OT_RUN_ETA_HOLD=1`, default "0"). Floors (`drop_low_disk`, `place --disk`, `HARD_SCRATCH_FLOOR_GB`) are untouched in the diff. The die-class exemption branch is untouched. The call site (~4271) now gets `eta_held == {}` by default, so the NOT-RUN "disk-ETA hold" and ETA-STAGE paths are dead by default (consistent with the body).

## 2. Mutation check (13 non-slow tests, `-k "not disk_rate_pushes"`; baseline 13 pass)
- default flipped to hold ("0"->"1"): 2 RED (env-switch, fresh-load tests)
- `if why and not ETA_HOLD` -> never advisory: 2 RED
- advisory say() line removed: 1 RED
- lane-hold term dropped from `why = lane_hold_refusal(...) or eta_refusal(...)`: STAYS GREEN (13 pass) -> F1

## 3. Can it block a launch / delete wrongly
Default: no. It strictly removes a non-memory gate. No delete path touched. Opt-in env restores the old hold only when explicitly set (a stray `OT_RUN_ETA_HOLD=1` in a lane env would silently re-arm it; acceptable, it is the documented switch).

## Findings (ranked)
- F1 (low, test weakness): `test_default_advisory_covers_the_lane_hold_too` does not prove the lane path. Its row is `row(400, 0)` (400 GB free, no fall), so it is admitted with or without the lane hold, and it asserts no ADVISORY line. The lane-hold mutant survives. Fix: pass `say=msgs.append` and assert `ADVISORY a` and "lane hold" in the line.
- F2 (low, misleading text): `disk_rate.py` `hold_top_lane` still writes the lane-hold file and posts "no new admission under it ... until space recovers". ot-run now ignores that file by default, so the ALERT text is false. It is no longer a gate (only ot-run read the file; it never kills). The PR body flags it; suggest a follow-up to reword or stop writing.
- F3 (info): the pre-existing `test_disk_rate_pushes...` (~277 s) was not run by me.

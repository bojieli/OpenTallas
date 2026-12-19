# Review PR #309 "agidock lookup: retry once, surface the exception line"
Head: cf069ac9b22038248b6d8457df07bd1712db2661   Reviewer: independent, read-only (git archive of head into /tmp, removed after; AGIdock not contacted, runner mocked)

## Verdict: APPROVE (at cf069ac9), findings non-blocking

## 1. Does it do what it claims
Yes. `agidock_lookup` (tools/autopilot/auto_export.py ~2550) loops two attempts; rc!=0, TimeoutExpired, OSError, or non-JSON stdout (ValueError) is retried after `AGI_RETRY_S` (env `OT_AGI_LOOKUP_RETRY_S`, 20 s). The final error is `AGIdock archive lookup failed twice (rc N): <last stderr line, <=200 chars>`; `build_guard_archived` caps the reason at 300 chars, so the cause survives. Valid-JSON-but-malformed answers go straight to the unchanged "malformed answer" raise (not retried). The ssh access path (agidock_ot key) is unchanged. The body is honest that the 12-18 failure was a deterministic IndentationError, so this is hardening, not that fix.
Tests: 7 new pass; test_auto_export.py 25 pass (1 failure, `test_rtx_pull_refresh_uses_configurable_hub_tool`, is a FileNotFound caused by my partial archive lacking a hub tool, not by the PR).

## 2. Mutation check (7 tests; baseline 7 pass)
- single attempt: 4 RED
- first stderr line instead of last: 2 RED
- exceptions not caught: 2 RED
- rc ignored (json.loads on a failed run): 2 RED
- sleep between attempts removed: STAYS GREEN (autouse fixture sets AGI_RETRY_S=0, no test asserts a sleep) -> F2

## 3. Can it delete wrongly / block wrongly
Fail-closed is preserved: after two failures the list is still UNVERIFIED and the guard refuses counted-DB deletes as before. The second attempt's answer passes the same shape validation, plus the later `r[1]=='ok'`, under_root and row_fresh filters, so a retry cannot admit a wrong "archived" row. Rule 6 (only a RUNNING process protects a path) and memory-only admission are not touched; no launch path involved.

## Findings (ranked)
- F1 (low, latency): worst case is now 2x(budget_s+900)+20 s per lookup when ssh hangs twice (was one timeout). Check this fits the drain's WALL_S (900 s default) / lock behaviour for `write_guard_archived` and the CLI path.
- F2 (low, test gap): nothing proves the retry waits `AGI_RETRY_S`. Suggest monkeypatching `time.sleep` to record and asserting one call on first failure, none on success.
- F3 (info): rc 0 with stdout `null` is treated as failure and retried; `last` is always set before use on the failure path (checked each branch).

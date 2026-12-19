# PR #330 review (12-19) -- head 80cb20f4320c20a426507fb8e32a5075a0b243ba -- VERDICT: APPROVE (non-blocking findings)

Method: path-limited git archive (tools/autopilot, tools/fleet, tools/die_plan) into /tmp/r330/a, mutants in a copy, nothing on the hub written.
Tests at head: 10 passed (lookup suites), 5 passed (test_disk_eta_hold_followup_1218; the 277 s disk_rate test was not run).

## Time-limit arithmetic (agidock_lookup)
- deadline = t_start + budget_s + 900 + AGI_RETRY_S. Attempt 1 timeout = budget_s + 900 (1020 s at the 120 s default). The 20 s sleep follows a failed attempt 1, then attempt 2 gets `deadline - now` (computed AFTER the sleep), so attempt1 + sleep + attempt2 <= 1040 s. Correct: sleep is inside the shared bound, not on top.
- Skip rule: attempt 2 is skipped when < 60 s of the deadline is left. Retry is therefore only possible when attempt 1 failed within 1040-20-60 = 960 s.
- F1 PARTLY met: worst case drops from 2060 s to 1040 s, but the drain WALL_S is 900 s (auto_export.py:44) and the first attempt alone is allowed 1020 s. The lookup still holds the drain lock past WALL_S by 140 s. The PR body says "the old single-timeout bound plus the sleep", i.e. it did not claim <= 900, but the F1 text it answers is "longer than 900 s drain WALL_S": that comparison still fails (1040 > 900). Not a regression; the remaining overrun was in the code before #309.
- Fail-closed kept: two failures (or one failure plus a skipped retry) raise RuntimeError; write_guard_archived catches it and writes '# archived-bytes-UNVERIFIED', so counted-db deletes stay refused (auto_export.py ~2744-2748). Verified by reading; the retry suite also passes.
- Not run against a live AGIdock lookup (as the author says); no hub write attempted.

## Mutants (each alone, copy of the head tree; 9 applied)
RED: guard removed (`if False`), second attempt full timeout, no sleep, deadline 2x, `left < 0`, `left < 1e9`, left = deadline - t_start, sleep moved after attempt 2. fleet side: lane-hold term dropped, ETA_HOLD test forced on/off, lane text reverted, startswith->True, ALERT text reverted (x2): 7/7 RED.
SURVIVOR: deadline without `+ AGI_RETRY_S` (green). Safe direction (tighter bound) but unpinned: nothing asserts the 1040 s figure the PR advertises. The `< AGI_MIN_RETRY_S` boundary (exactly 60 s) is also unpinned (only 0 and huge are killed).

## Findings (ranked)
1. (low) 1040 s still exceeds WALL_S 900; if the intent is "lookup must fit the drain wall", cap the first attempt at min(budget_s+900, WALL_S-something) or document that the overrun is accepted. Add a test pinning the sum <= budget_s+900+AGI_RETRY_S (the mutant above survives).
2. (low) When attempt 2 is skipped for lack of time the 20 s sleep has already been spent, and the error text says "failed twice" though only one attempt ran. Sleep only if a retry will run; word the message "failed (retry skipped)".
3. (low) time.time() (wall clock) used for a deadline; time.monotonic() avoids a clock step shortening/lengthening it. Tests monkeypatch time.time, so would need updating.
4. (info) The die-class (plan=True) path of drop_eta, which logs an ADMIT line from lane_hold_refusal, has no test in the new suite; unchanged code.

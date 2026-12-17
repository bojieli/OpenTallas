# RE-REVIEW-143 (Sonnet, 12-17): PR #143 stage2_close keep guard, head a69747729ec335ddede3596f10a5f16dc5ad94d2

VERDICT: APPROVE. D1, D2 and D3 are all closed, and I found no defect with a failing repro. Notes N1-N4 below are non-blocking.

Head verified with `gh pr view 143`: headRefOid a69747729ec3..., OPEN. Merge-base with origin/main is 56a6d41ce0e (#147). Files: odb_short_scan.py (+13/-2), stage2_close.py (+105/-6), test_stage2_close_keep_counts.py (+225, new).

Method: the head tree came from `git archive` of the head commit (it was already in the local object store; the full clone was too slow and I killed it by PID). It is extracted to /home/ubuntu/.claude/jobs/7fb75b18/tmp/rereview-143/src, with python 3.12 from the v312 venv. I never touched /home/ubuntu/OpenTallas or the review-pr3 working tree, only read-only `git archive` and `git show` from it.

## 1. Suites (run)
- test_stage2_close_keep_counts.py, test_stage2_close.py, test_stage2_close_unreadable_record.py, test_stage2_close_out_under_kit.py, test_stage2_close_infra_retry.py, test_odb_short_scan*.py and test_signoff_short_scan.py together: 191 passed, 4 failed.
- The 4 failures are queue-timing tests in test_stage2_close.py: test_queue_yields_while_stage1_waits_for_memory, test_at_most_two_stage2_jobs_per_host, test_queue_releases_duplicate_and_observes_completion_while_waiting and test_reserved_slot_runs_one_stage2_job_while_stage1_waits. They fail identically on main's 56a6d41ce0e stage2_close.py and odb_short_scan.py (84 passed, same 4 failed). The PR does not touch the queue, so they are pre-existing and environmental (a subprocess poll() is not None assertion on this host). N1.
- The PR's own 17 keep-count tests pass.

## 2. D1, D2, D3 reproduced against the new head (run)
My own fixtures are in the clone as test_zz_rereview_repro.py. They build records independently of the PR's `_rec` helper. All refuse:
- D2: a step adding 5,000 overlaps on an existing pair is refused, with `1 different-net pair(s) appear or grow, e.g. M2: n1 vs n2 3 -> 5003 overlaps`.
- D2, the '<open>' class: refused, with `overlaps on unconnected signal pins ('<open>') rise 10 -> 5010`.
- D3: a base with no checks.drc, and a base with a non-numeric count ("n/a"), both refuse a DRC-99 step. Message: `the base's router DRC count is unreadable: cannot show the step adds none`.
- D1: the PR's test_d1_run_restores_a_physically_worse_step_through_record_keep drives run() through one pads step and asserts `RESTORE: ... router DRC rises 0 -> 46`. Its twin test_d1_run_keeps_a_clean_step asserts KEEP. Mutation M22 (below) makes the first test go red, so D1 is now guarded.
- Edge probes:
  - Net order swapped is not a new pair.
  - The same pair split over two rows is summed (3+3 against base 5 is refused).
  - A step that changes FAIL to PASS is kept.
  - A bool or string count is coerced by `int()` and is harmless.
  - A fractional count is truncated (9.5 becomes 9, against a base of 5: refused).
  - A negative count on a new pair is ignored. The scanner never emits one, so I treat that as theoretical.

## 3. Mutation check (run): 24 mutations, 20 killed by the PR's suite
Each mutation was applied to a fresh copy of the head tree and test_stage2_close_keep_counts.py was run. RED means the mutation was caught. The harness is rereview-143/mut.py.

| ID | Mutation | Result |
|---|---|---|
| M01 | physical_regression call dropped | RED (11 tests) |
| M02 | DRC rise check off | RED |
| M03 | base-DRC-None check off | RED |
| M04 | drc_bound ignored | RED |
| M05 | open_signal_pins rise check off | RED |
| M06 | step missing open_signal_pins allowed | RED |
| M07 | '<open>' overlaps rise check off | RED |
| M08 | growth on an existing pair ignored (new pairs only) | RED |
| M09 | base pairs None allowed | RED |
| M10 | step pairs None allowed | RED |
| M11 | net order not sorted | RED |
| M12 | layer dropped from the pair key | RED |
| M13 | RECHECKED not an accepted binding | RED |
| M14 | row without a count tolerated | RED |
| M15 | scanner count always 1 | RED |
| M16 | PASS-with-no-list rule widened to every verdict | RED |
| M17 | '<open>' not excluded from pairs | RED |
| M19 | old short_fail guard removed | RED |
| M22 | run() call site `record_keep(...)` discarded (the D1 mutation) | RED |
| M23 | scan() omits pairs_full | RED |
| M18 | `t PASS and not t["pairs"]` changed to `t PASS` | survived: equivalent mutant (a PASS step with a non-empty pair set cannot occur) |
| M20 | unreadable-step-record guard removed | survived |
| M21 | measurement_gap guard removed | survived |
| M24 | pins-only report omits pairs_full | survived |

Survivors:
- N2: M20 and M21 survive even with test_stage2_close.py and test_stage2_close_unreadable_record.py run alongside. The same two guards (and the short_fail line) are inert on main's tests too (B19, B20 and B21, all survived on main's tree), so this is not a regression. The PR newly covers the short_fail line (M19 RED). The two untested guards now live in record_keep(), which the new tests could cover cheaply.
- N3: M24 means the pins-only report's `pairs_full` has no test. stage2_close only reads the full-scan report, so this does not affect the keep decision.

## 4. Interaction with merged #147 (run)
These use the #147 fake-odb fixtures (test_odb_short_scan_open_pg helpers) feeding real scanner reports, stats included, into record_keep. Scratch test: test_zz_rereview_interaction.py.
- Filler whose net-less supply pin lies on its own rail: the scan has 0 shorts, `pairs_full == []`, and the step is kept. This is not a refusal.
- Filler whose VDD pin lies on the VSS rail: the scan reports `pairs_full == [["M1","VDD","VSS",1]]` and the step is refused. With a PASS base the message is the older `the step's database has 1 shorts (short scan FAIL)`. With a FAIL base the pair guard gives `VDD vs VSS 0 -> 1`. My scratch assertion expected the second text in the PASS-base case, so that scratch test "failed" on the message wording only. Refusal itself is correct.
- A real unconnected signal pin: the pair is `["M1","<open>","VDD",1]` and stats `open_signal_pins=1`. An identical step is kept. A step with open_signal_pins 2 is refused (`unconnected signal pins rise 1 -> 2`).
- Because the '<open>' class is handled by count, a PASS-class base reading cannot hide a regression in either direction.

## 5. Fail-closed consequence (read-only survey, ssh, 12-17 ~02:00)
- The check runs inside stage2_close.py, and every unit pins its rt snapshot at launch (OT_TOOLSTALE_RT or the rt/current path resolved at start). No running process changes behaviour until it is relaunched.
- rt/current is now 041352ec29ab. On epyc9 it contains neither pairs_full nor physical_regression (grep count 0 for both). So #143 is not in any live rt yet, and this PR changes nothing for any unit until it merges and rt promotion succeeds.
- In-flight hd_lep0N_w_k2 (epyc7, SIGN-QC-HEAD-R2, PID 1312595, started 01:03:05, now at its first clock step i0_clock) is pinned to rt/b3c7144d3414. That rt has no pairs_full in its scanner and no new keep check. Its keep decisions stay the old blind FAIL-vs-PASS check (the exact weakness this PR fixes). Merging #143 does not rescue it, and does not break it either. To get the guard it must be relaunched on an rt that contains #147 and #143. If it keeps a pad ECO in the meantime, a human must check router DRC and pairs manually.
- Once units run on a post-#143 rt, signoff.py (same snapshot) writes records with complete `pairs_full`, so a step with a failing short scan can be kept when no pair appears or grows. The refusal case is a unit that reuses a base record scanned by an older scanner (`--first-signoff`, or an inherited base where pairs_full is None). That unit refuses any step whose short scan is not PASS, with `base's short scan FAIL has no complete per-pair overlap list`. A step that PASSes is still kept. #145 (a stored scan is reused only if this scanner version made it) means a fresh base is rescanned, so I expect this to be rare. unverified for the exact behaviour of #145 on such a base.
- Stage-2 units seen running (ps on the hosts):
  - epyc7: hd_lep0N_w_k2 (rt b3c7144d3414, above) and KV-PV1 kv3_pv_v1 (rt 07ece47e1873).
  - epyc9: S81-DISPATCH eco_t3le (dp_ot_s81sl_leaf__t3), PLACE-S81-LEAF d56 court (ot_s81sl_leaf__t56), KV-PV-STRAP kv3_pv_v6e and kv3_pv_v8, all on rt/current.
  - epyc13: KV-PC-STUCK kv3_pc (rt-data/cdbc1cca968a).
  - epyc14 and intel3: none.
  - intel2: AUTO-CLOSE col_h9_r1__t1 and ot_s81sl_leaf__t15, on rt/current.
- None of these gets the new guard until relaunch. The ones on rt/current resolve it when they next spawn signoff.py, so a mid-run promotion could produce a record with extra `pairs_full` for their old in-memory stage2_close. That is harmless, because the old code ignores the field.

## 6. Other observations
- N4: record_keep() only refuses. It never reports "unknown" distinctly in S2CLOSE.json beyond the RESTORE reason string. That is fine for the audit trail.
- The `"<open>" in (str(x[1]) + str(x[2]))` test would also drop a real net whose name contains the substring "<open>". Not realistic.
- No dependence on /home/ubuntu/OpenTallas state. No merge, push or comment was made.

Evidence files (intel2 copy of this post): ~/coord/lanes/posts/PR-REREVIEW-143-1217.md. Scratch tests and harness: /home/ubuntu/.claude/jobs/7fb75b18/tmp/rereview-143/ (mut.py, mut3.py, src/tools/die_plan/test_zz_rereview_*.py).

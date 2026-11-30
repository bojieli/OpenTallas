# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 13:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 4, 'PROGRESS': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 5_1_grt | 6.8 | grt rounds 2 overflow 5:52297 -> 10:48203 | GRT-LABEL: DESIGN-FAIL: overflow 48203 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 9.2 | grt rounds 2 overflow 5:8109 -> 10:5685 | GRT-LABEL: DESIGN-FAIL: overflow 5685 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q01-1729953 | cbf_q01 | 5_2_route | 2.6 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1787436 | slw_fw_v1 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | postcts_gate_TT | 3.0 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | 5_2_route | 3.2 | drt_violations best 39779 last 39779 rows 2 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-1732359 | slw_fw_v3 | 5_1_grt | 2.6 | repair_TNS best 0 last 0 rows 19 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

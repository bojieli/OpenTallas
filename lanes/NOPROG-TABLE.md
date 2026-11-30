# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 4, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 5_1_grt | 7.5 | grt rounds 1 overflow 5:50487 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-cbf_q01-1729953 | cbf_q01 | 5_2_route | 3.4 | last meaningful line 0.1 h ago (291/292 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | 5_2_route | 3.8 | last meaningful line 0.0 h ago (288/289 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | postcts_gate_TT | 10.0 | last meaningful line 0.1 h ago (837/837 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | 5_2_route | 3.9 | drt_violations best 182 last 182 rows 13 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1787436 | slw_fw_v1 | 5_1_grt | 3.2 | repair_TNS best 0 last 0 rows 6 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-slw_fw_v3-1732359 | slw_fw_v3 | 5_1_grt | 3.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |

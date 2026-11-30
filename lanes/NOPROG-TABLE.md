# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 13:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-cbf_q01-1729953 | cbf_q01 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:2297 -> 10:2006 | GRT-LABEL: DESIGN-FAIL: overflow 2006 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 8.7 | grt rounds 2 overflow 5:8109 -> 10:5685 | GRT-LABEL: DESIGN-FAIL: overflow 5685 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | tt_setup_repair_grt | 6.3 | repair_Viol best 158 last 158 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1787436 | slw_fw_v1 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (9873/9873 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-1732359 | slw_fw_v3 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | 5_2_route | 2.7 | drt_violations best 140273 last 140273 rows 1 | YOUNG: stage 0.9 h < 1 h |  |

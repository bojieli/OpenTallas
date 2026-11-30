# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 11:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 5_1_grt | 4.5 | grt rounds 1 overflow 5:52297 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 7.0 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q01-1729953 | cbf_q01 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (6448/6448 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1787436 | slw_fw_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-1732359 | slw_fw_v3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8227/8227 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | tt_setup_repair_grt | 0.9 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-native59-838409 | native59 | 3_3_place_gp | 1.0 | overflow best 0.1482 last 0.1482 rows 42 | YOUNG: stage 0.3 h < 1 h |  |

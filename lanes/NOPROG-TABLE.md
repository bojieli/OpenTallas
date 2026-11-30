# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 12:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-cbf_q01-1729953 | cbf_q01 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:2969 -> 10:2255 | GRT-LABEL: DESIGN-FAIL: overflow 2255 at round 10 > 1000 |  |
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 5_1_grt | 6.0 | grt rounds 2 overflow 5:52297 -> 10:48203 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 8.5 | grt rounds 2 overflow 5:8109 -> 10:5685 | GRT-LABEL: DESIGN-FAIL: overflow 5685 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1787436 | slw_fw_v1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (9644/9644 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-1732359 | slw_fw_v3 | pregrt_ff_hold | 1.8 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 2.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | hat_gate_before_TT | 2.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | 5_2_route | 2.4 | last meaningful line 0.1 h ago (287/288 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |

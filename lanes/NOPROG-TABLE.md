# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 11:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 6, 'NO-DATA': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 5_1_grt | 4.3 | grt rounds 1 overflow 5:52297 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 6.7 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q01-1729953 | cbf_q01 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5104/5104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-1732359 | slw_fw_v3 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (273/1282 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1471185-28747 | 1471185 | shorts | 0.7 |  | NO-DATA: empty log |  |
| intel1 | dpkit-native59-838409 | native59 | 3_3_place_gp | 0.8 | overflow best 0.7386 last 0.7386 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3541094 | sle_st_b_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |

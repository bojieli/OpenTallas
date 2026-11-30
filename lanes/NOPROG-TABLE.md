# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 9, 'NO-DATA': 2, 'PROGRESS': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 5_1_grt | 4.0 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 6.5 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1336808-30192 | 1336808 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-1471185-28747 | 1471185 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3819914 | slw_hc2 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-3810772 | cbn_q01 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3423918 | slw_hc2 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1345041 | sle_ctl | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (460/460 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-coll_core-1858490 | coll_core | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-native59-838409 | native59 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (1285/1285 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2997813 | sle_hc2 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3541094 | sle_st_b_v1 | 3_3_place_gp | 0.8 | overflow best 0.2136 last 0.2136 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | pregrt_ff_hold | 0.4 | repair_Violations best 0 last 0 rows 17 | PROGRESS: repair_Violations reached 0 |  |

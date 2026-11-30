# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 10:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 22, 'NO-DATA': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 6.2 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q01-1275049 | cbf_q01 | 3_3_place_gp | 0.5 | overflow best 0.1929 last 0.1929 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1163176 | slw_fw_v1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (366/366 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-1148833 | slw_fw_v3 | 3_5_place_dp | 0.7 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1513676 | slw_hc3 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1459676 | slw_su_l1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6051/6051 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1336808-30192 | 1336808 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1471185-28747 | 1471185 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q01_s2-4081211 | cbf_q01_s2 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-3897322 | cbn_q01 | 3_3_place_gp | 0.6 | overflow best 0.1182 last 0.1182 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3633680 | sle_stm_v1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3819914 | slw_hc2 | 3_3_place_gp | 0.7 | overflow best 0.5256 last 0.9984 rows 108 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-cbf_q00_s2-3829348 | cbf_q00_s2 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-3810772 | cbn_q01 | 3_3_place_gp | 0.5 | overflow best 0.2884 last 0.2884 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3423918 | slw_hc2 | 3_3_place_gp | 0.7 | overflow best 0.0984 last 0.0993 rows 425 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1345041 | sle_ctl | 3_3_place_gp | 0.7 | overflow best 0.1963 last 0.3029 rows 58 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1739017 | sle_hc2 | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1562732 | slw_st_b_v1 | 3_4_place_resized | 0.6 | repair_Remaining best 169427 last 169427 rows 240 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-cbf_q11-3541254 | cbf_q11 | 3_3_place_gp | 0.5 | overflow best 0.1414 last 0.1414 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-coll_core-1858490 | coll_core | 3_3_place_gp | 0.8 | overflow best 0.1639 last 0.1639 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-native59-838409 | native59 | 2_1_floorplan | 0.3 | repair_Viol best 18443 last 18443 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1325787 | sle_hc0 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2997813 | sle_hc2 | 3_3_place_gp | 0.6 | overflow best 0.1801 last 0.1801 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3541094 | sle_st_b_v1 | 3_3_place_gp | 0.5 | overflow best 0.759 last 0.759 rows 9 | YOUNG: stage 0.1 h < 1 h |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 1, 'YOUNG': 33, 'NO-DATA': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 6.0 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q01-1275049 | cbf_q01 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.783 last 0.783 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | pregrt_ff_hold | 3.5 | repair_TNS best 11833.8 last 11833.8 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1163176 | slw_fw_v1 | 3_3_place_gp | 0.4 | overflow best 0.4732 last 0.4732 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v3-1148833 | slw_fw_v3 | 3_3_place_gp | 0.4 | overflow best 0.0994 last 0.0994 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | otc-1336808-30192 | 1336808 | macros_only.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-886421-15650 | 886421 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-902045-24652 | 902045 | shorts | 0.7 |  | NO-DATA: empty log |  |
| epyc13 | otc-912243-15113 | 912243 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-hd_serdes-280381 | hd_serdes | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q01_s2-4081211 | cbf_q01_s2 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cldbcda913-3874445 | cbn_q00 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-3897322 | cbn_q01 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.269 last 0.269 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q11__cl5cc92dfe-4041843 | cbn_q11 | 3_3_place_gp | 0.3 | overflow best 0.1576 last 0.1576 rows 43 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3518108 | sle_fw_v2 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3612958 | sle_hc0 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (433/433 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3633680 | sle_stm_v1 | 3_3_place_gp | 0.5 | overflow best 0.2104 last 0.2105 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3819914 | slw_hc2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-3829348 | cbf_q00_s2 | 3_3_place_gp | 0.3 | overflow best 0.1618 last 0.1755 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-3648453 | cbn_q00 | 3_3_place_gp | 0.4 | overflow best 0.4251 last 0.4251 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-cbn_q01__cld9ff4c40-3810772 | cbn_q01 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8878 last 0.8947 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3500049 | sle_hc0 | 3_3_place_gp | 0.5 | overflow best 0.0992 last 0.0992 rows 52 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3320177 | slw_fe_v1 | 3_4_place_resized | 0.5 | last meaningful line 0.1 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-3423918 | slw_hc2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-1710884 | cbn_q00 | 3_3_place_gp | 0.2 | overflow best 0.1848 last 0.1848 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-1517871 | cbn_q01 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1345041 | sle_ctl | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1867 last 0.1886 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_hc0__cl05696ed1-1562708 | sle_hc0 | 3_3_place_gp | 0.3 | overflow best 0.213 last 0.213 rows 44 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1739017 | sle_hc2 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9882 last 0.9882 rows 21 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-sle_st_a_v1__cl67389ecd-1941128 | sle_st_a_v1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (356/356 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1562732 | slw_st_b_v1 | 3_3_place_gp | 0.3 | overflow best 0.7569 last 0.7569 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-cbf_q11-3541254 | cbf_q11 | 3_3_place_gp | 0.3 | overflow best 0.5216 last 0.5216 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-cbx_q10__cl89936551-3290653 | cbx_q10 | 3_3_place_gp | 0.3 | overflow best 0.3182 last 0.3182 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-coll_core-1858490 | coll_core | 3_3_place_gp | 0.5 | overflow best 0.4546 last 0.4546 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-native59-838409 | native59 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-1325787 | sle_hc0 | 3_3_place_gp | 0.6 | overflow best 0.6674 last 0.6674 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2997813 | sle_hc2 | 3_3_place_gp | 0.3 | overflow best 0.8745 last 0.8745 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3541094 | sle_st_b_v1 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (3610/3610 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |

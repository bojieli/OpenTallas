# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 23, 'NO-DATA': 1, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-cbf_q01-3105912 | cbf_q01 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:2297 -> 10:2006 | GRT-LABEL: DESIGN-FAIL: overflow 2006 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q01_s2-2967865 | cbf_q01_s2 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:29511 -> 10:1943 | GRT-LABEL: DESIGN-FAIL: overflow 1943 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 4.5 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc13 | academic-w14a-n84-native-ap-9cd | academic-w14a-n84-native-ap-9cd | diagnostic_FF | 2.2 | last meaningful line 2.0 h ago (50/50 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00_s2-3119737 | cbf_q00_s2 | 5_1_grt | 2.7 | last meaningful line 0.8 h ago (271/1279 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2819207 | cbn_q00 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (1979/2005 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-3332408 | cbn_q01 | hat_gate_before_FF | 2.4 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl5cc92dfe-2749541 | cbn_q11 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-native59-3331861 | native59 | pregrt_ff_hold | 2.4 | repair_TNS best 63.45 last 63.45 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-2819299 | sle_hc0 | pregrt_ff_hold | 3.0 | repair_TNS best 3056.05 last 3056.05 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2957785 | sle_hc0 | tt_setup_measure | 2.8 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2997829 | sle_hc2 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2819844 | sle_hc2 | pregrt_ff_hold | 3.0 | repair_TNS best 9235.07 last 9235.07 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3098689 | sle_st_b_v1 | pregrt_ff_hold | 2.7 | repair_TNS best 10482.1 last 10482.1 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3233100 | slw_fw_v1 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (9724/9724 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-3332462 | slw_hc2 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (6728/6728 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-2452997 | slw_su_l1 | 5_2_route | 3.4 | drt_violations best 140273 last 140273 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-278518-28762 | 278518 | merged_0 | 0.4 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-286211-13135 | 286211 | macros_only_3 | 0.4 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-290022-29038 | 290022 | merged_1 | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-62767-3840 | 62767 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3407310 | cbf_q00 | postcts_gate_TT | 2.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-3408227 | cbf_q00 | postcts_gate_TT | 2.5 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-784400 | cbf_q11 | hat_gate_before_FF | 1.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-2717650 | slw_fw_v3 | hat_gate_before_FF | 3.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__cla2a78701-2007301 | slw_su_l1 | 5_2_route | 2.7 | last meaningful line 0.0 h ago (275/276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l1__clcc9d0155-2015337 | slw_su_l1 | 5_2_route | 2.7 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | 4_2_tapbal_grt | 2.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2997415 | slw_st_b_v1 | pregrt_ff_hold | 2.8 | repair_Violations best 0 last 0 rows 18 | PROGRESS: repair_Violations reached 0 |  |

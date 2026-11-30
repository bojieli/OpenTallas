# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 09:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 15, 'NO-DATA': 3, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-cbf_q00_s2-3119737 | cbf_q00_s2 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:90446 -> 10:46169 | GRT-LABEL: DESIGN-FAIL: overflow 46169 at round 10 > 1000 |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 5_1_grt | 5.2 | grt rounds 2 overflow 5:4607 -> 10:3477 | GRT-LABEL: DESIGN-FAIL: overflow 3477 at round 10 > 1000 |  |
| epyc13 | dpkit-cbf_q01-3105912 | cbf_q01 | 5_2_route | 3.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q01_s2-2967865 | cbf_q01_s2 | hat_gate_after_TT | 3.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2819207 | cbn_q00 | postcts_gate_TT | 3.7 | last meaningful line 0.0 h ago (67736/67736 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-3332408 | cbn_q01 | 5_1_grt | 3.2 | last meaningful line 0.0 h ago (2029/2046 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl5cc92dfe-2749541 | cbn_q11 | 5_2_route | 3.8 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3574842 | hd_lep0N | tt_setup_repair | 2.8 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-native59-3331861 | native59 | pregrt_ff_hold | 3.2 | repair_Violations best 679 last 679 rows 8 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2997829 | sle_hc2 | tt_setup_repair_grt | 3.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3098689 | sle_st_b_v1 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3233100 | slw_fw_v1 | pregrt_ff_hold | 3.3 | repair_TNS best 21040.3 last 21040.3 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-3332462 | slw_hc2 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (6817/6817 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-278518-28762 | 278518 | shorts | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-290022-29038 | 290022 | shorts | 1.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-656403-30617 | 656403 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-3407310 | cbf_q00 | 5_2_route | 3.2 | last meaningful line 0.0 h ago (270/271 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-3408227 | cbf_q00 | 5_2_route | 3.2 | last meaningful line 0.1 h ago (276/277 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-784400 | cbf_q11 | postcts_gate_FF | 2.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-2717650 | slw_fw_v3 | hat_gate_after_TT | 3.7 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-2819299 | sle_hc0 | 5_1_grt | 3.7 | repair_TNS best 0 last 0 rows 13 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2957785 | sle_hc0 | 5_1_grt | 3.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2819844 | sle_hc2 | 5_1_grt | 3.7 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2997415 | slw_st_b_v1 | 5_1_grt | 3.5 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

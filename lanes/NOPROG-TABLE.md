# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 07:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 1, 'YOUNG': 97, 'NO-DATA': 15, 'KEEP': 45, 'PROGRESS': 21, 'PAUSED': 49}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 13.4 | last meaningful line 10.8 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 10.8 h | REPORT-ONLY: lane-own kit (S81-DSDV decides; never |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 27.9 | last meaningful line 17.8 h ago (13479/13479 lines) | NO-PROGRESS: no new non-iteration log line for 17.8 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 31.2 | last meaningful line 14.7 h ago (12655/12655 lines) | NO-PROGRESS: no new non-iteration log line for 14.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 17.1 | overflow best 0.2118 last 0.2923 rows 1311 | before-window best 0.2118, window best 0.2196 | NO-PROGRESS: overflow best 0.2196 vs 0.2118 before window: < 2 % in 6 h | CANCELLED |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:12428 -> 10:3250 | GRT-LABEL: DESIGN-FAIL: overflow 3250 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-384482 | coll_core | 5_2_route | 7.1 | drt_violations best 776 last 776 rows 4 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-43146 | hd_lep0N | 3_3_place_gp | 0.8 | overflow best 0.4554 last 0.4554 rows 8 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3788648 | sle_ctl | 3_1_place_gp_skip_io | 1.1 | overflow best 0.1135 last 0.1135 rows 49 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1029834 | slw_st_a_v1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (351/351 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-3567866 | slw_su_c | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1054806-14749 | 1054806 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_480899_pg_12202 | so_480899_pg_12202 | pg_check | 2.9 | last meaningful line 1.0 h ago (1041/1041 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 1.4 | last meaningful line 0.1 h ago (844/844 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_18 | tiles_qc8r_tiles_t11_18 | drt | 1.1 | last meaningful line 0.0 h ago (833/833 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_19 | tiles_qc8r_tiles_t11_19 | drt | 0.8 | last meaningful line 0.0 h ago (787/787 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_20 | tiles_qc8r_tiles_t11_20 | drt | 0.5 | last meaningful line 0.0 h ago (588/588 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_21 | tiles_qc8r_tiles_t11_21 | drt | 0.9 | last meaningful line 0.0 h ago (708/708 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_37 | tiles_qc8r_tiles_t11_37 | drt | 0.2 | last meaningful line 0.0 h ago (520/520 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_6 | tiles_qc8r_tiles_t11_6 | drt | 0.2 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_16 | tiles_qc8r_tiles_t14_16 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 0.9 | last meaningful line 0.1 h ago (712/712 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 0.0 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-3696911 | cbf_q01_s2 | 5_2_route | 4.0 | drt_violations best 54556 last 54556 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | kvarea-coretx-r4 | kvarea-coretx-r4 | eq | 5.6 | last meaningful line 0.0 h ago (83474/83474 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc14 | otc-3315776-31968 | 3315776 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-938341-19550 | 938341 | gate_b.ys | 2.6 | last meaningful line 2.3 h ago (219621/219621 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-1440168 | s2eco-dp_ot_s81sl_leaf__t30 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v2__cl7b3062fa-1879081 | s2eco-dp_sle_stm_v2 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (7/7 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t11_6 | tiles_chain3_tiles_t11_6 | drt | 0.1 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t21_17 | tiles_chain3_tiles_t21_17 | drt | 0.1 | last meaningful line 0.0 h ago (623/623 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t23_14 | tiles_chain3_tiles_t23_14 | drt | 0.0 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t27_14 | tiles_chain3_tiles_t27_14 | drt | 0.3 | last meaningful line 0.0 h ago (1073/1073 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t29_22 | tiles_chain3_tiles_t29_22 | drt | 0.0 | last meaningful line 0.0 h ago (410/410 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t9_3 | tiles_chain3_tiles_t9_3 | drt | 0.0 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3364943 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 5.9 | last meaningful line 0.3 h ago (79/79 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3367497 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 5.9 | last meaningful line 2.0 h ago (336/1343 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3874750 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 4_1_cts | 12.3 | last meaningful line 0.8 h ago (16048/16048 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 5_2_route | 17.4 | last meaningful line 0.7 h ago (361/362 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3538886 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 7.7 | last meaningful line 1.2 h ago (356/357 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-997415 | s2eco-dp_kv3_hgi_v4 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chain3_tiles_t10_19 | tiles_chain3_tiles_t10_19 | drt | 0.1 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t13_27 | tiles_chain3_tiles_t13_27 | drt | 2.4 | last meaningful line 0.1 h ago (1655/1655 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t14_25 | tiles_chain3_tiles_t14_25 | drt | 0.4 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t17_14 | tiles_chain3_tiles_t17_14 | drt | 0.1 | last meaningful line 0.0 h ago (709/709 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t17_17 | tiles_chain3_tiles_t17_17 | drt | 0.1 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t18_24 | tiles_chain3_tiles_t18_24 | drt | 0.0 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t19_25 | tiles_chain3_tiles_t19_25 | drt | 0.0 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t23_22 | tiles_chain3_tiles_t23_22 | drt | 0.0 | last meaningful line 0.0 h ago (566/566 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t25_19 | tiles_chain3_tiles_t25_19 | drt | 0.1 | last meaningful line 0.0 h ago (649/649 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t27_15 | tiles_chain3_tiles_t27_15 | drt | 0.1 | last meaningful line 0.0 h ago (546/546 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t7_22 | tiles_chain3_tiles_t7_22 | drt | 0.2 | last meaningful line 0.0 h ago (651/651 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t9_21 | tiles_chain3_tiles_t9_21 | drt | 0.1 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 1.2 | last meaningful line 0.1 h ago (660/660 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 1.1 | last meaningful line 0.1 h ago (766/766 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_8 | tiles_qc8r_tiles_t10_8 | drt | 0.8 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.8 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_25 | tiles_qc8r_tiles_t11_25 | drt | 1.4 | last meaningful line 0.0 h ago (958/958 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_4 | tiles_qc8r_tiles_t11_4 | drt | 0.4 | last meaningful line 0.0 h ago (526/526 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t12_12 | tiles_qc8r_tiles_t12_12 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 0.7 | last meaningful line 0.1 h ago (763/763 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3638894 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 7.5 | last meaningful line 5.0 h ago (338/1348 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-683515 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.8403 last 0.851 rows 19 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_su_c-1796298 | sle_su_c | 3_3_place_gp | 1.4 | overflow best 0.2418 last 0.2418 rows 24 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2049471 | slw_su_c | 3_3_place_gp | 1.3 | overflow best 0.5196 last 0.5196 rows 9 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t30-2876647 | s2eco-dp_ot_s81sl_leaf__t30 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3487862 | s2eco-dp_sle_fe_v2 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chain3_tiles_t10_4 | tiles_chain3_tiles_t10_4 | drt | 0.0 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t12_22 | tiles_chain3_tiles_t12_22 | drt | 0.0 | last meaningful line 0.0 h ago (607/607 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t13_26 | tiles_chain3_tiles_t13_26 | drt | 2.2 | last meaningful line 0.0 h ago (627/627 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t17_12 | tiles_chain3_tiles_t17_12 | drt | 0.2 | last meaningful line 0.0 h ago (827/827 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t19_9 | tiles_chain3_tiles_t19_9 | drt | 0.1 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t22_10 | tiles_chain3_tiles_t22_10 | drt | 0.4 | last meaningful line 0.0 h ago (877/877 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t28_21 | tiles_chain3_tiles_t28_21 | drt | 0.2 | last meaningful line 0.0 h ago (612/612 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t2_6 | tiles_chain3_tiles_t2_6 | drt | 0.1 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t3_23 | tiles_chain3_tiles_t3_23 | drt | 0.1 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t8_20 | tiles_chain3_tiles_t8_20 | drt | 0.1 | last meaningful line 0.0 h ago (417/417 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 1.5 | last meaningful line 0.0 h ago (788/788 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_34 | tiles_qc8r_tiles_t10_34 | drt | 1.1 | last meaningful line 0.0 h ago (772/772 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_41 | tiles_qc8r_tiles_t10_41 | drt | 0.2 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_34 | tiles_qc8r_tiles_t11_34 | drt | 0.6 | last meaningful line 0.0 h ago (772/772 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_40 | tiles_qc8r_tiles_t11_40 | drt | 1.5 | last meaningful line 0.0 h ago (1043/1043 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_8 | tiles_qc8r_tiles_t11_8 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_13 | tiles_qc8r_tiles_t12_13 | drt | 0.8 | last meaningful line 0.0 h ago (843/843 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 0.4 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-222758 | bk_sel__t2 | 3_3_place_gp | 1.3 | overflow best 0.3298 last 0.6563 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1174308 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-3738948 | ot_s81sl_leaf__t56 | 3_3_place_gp | 1.9 | overflow best 0.3002 last 0.4801 rows 195 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3229640 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_LP__t2-736699 | s2eco-dp_dsdv_slice_lepe_mu_LP__t2 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3151170 | s2eco-dp_ot_s81sl_leaf__t12 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chain3_tiles_t10_24 | tiles_chain3_tiles_t10_24 | drt | 0.0 | last meaningful line 0.0 h ago (588/588 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t22_4 | tiles_chain3_tiles_t22_4 | drt | 0.2 | last meaningful line 0.0 h ago (804/804 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t4_10 | tiles_chain3_tiles_t4_10 | drt | 0.3 | last meaningful line 0.0 h ago (987/987 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t8_24 | tiles_chain3_tiles_t8_24 | drt | 0.0 | last meaningful line 0.0 h ago (623/623 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t8_9 | tiles_chain3_tiles_t8_9 | drt | 0.1 | last meaningful line 0.0 h ago (483/483 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 0.6 | last meaningful line 0.0 h ago (704/704 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_35 | tiles_qc8r_tiles_t11_35 | drt | 0.1 | last meaningful line 0.0 h ago (318/318 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_42 | tiles_qc8r_tiles_t11_42 | drt | 0.6 | last meaningful line 0.0 h ago (851/851 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_14 | tiles_qc8r_tiles_t12_14 | drt | 0.1 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_2 | tiles_qc8r_tiles_t12_2 | drt | 0.4 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 0.2 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | acl-3249002 | acl | s2close.queue | 0.7 | last meaningful line 0.5 h ago (20/20 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | 5_2_route | 8.3 | last meaningful line 0.8 h ago (299/300 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-3542529 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (7269/7269 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-63306 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 9.9 | last meaningful line 5.0 h ago (339/1349 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_4_place_resized | 19.3 | last meaningful line 1.3 h ago (472/472 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_pc_v3-2791390 | s2eco-dp_kv3_pc_v3 | - | 7.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2017027 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 4.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-2976307 | s2eco-dp_serdes__t12 | - | 10.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-692805 | s2eco-dp_serdes__t16 | - | 8.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-412023 | s2eco-dp_serdes__t2 | - | 5.3 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_2_route | 16.5 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | stage1 | 16.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_2_route | 16.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_897614_ff_36761 | so_897614_ff_36761 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_897614_tt_36761 | so_897614_tt_36761 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | 5_2_route | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_2_route | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3056373 | col_h9_r0_p6__t1 | 5_2_route | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-967207 | col_h9_r1__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1200643 | col_h9_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1410399 | col_h9_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3265774_ff_10322 | so_3265774_ff_10322 | stage1 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3265774_tt_10322 | so_3265774_tt_10322 | stage1 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 5_2_route | 15.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 5_2_route | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 5_2_route | 10.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1759267 | col_h9_r0_p3__t1 | 5_2_route | 11.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-hd_lep0N-3452393 | hd_lep0N | 5_2_route | 7.9 | drt_violations best 584 last 764 rows 18 | before-window best 82194, window best 584 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 37.8 | last meaningful line 6.7 h ago (1418/2427 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-3031461 | slw_sc_v1 | 5_2_route | 9.9 | drt_violations best 8073 last 8073 rows 3 | before-window best 69546, window best 8073 | PROGRESS: drt_violations improved 88.4 % in window |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3031691 | slw_sc_v1 | 5_2_route | 9.9 | drt_violations best 8008 last 8008 rows 3 | before-window best 70105, window best 8008 | PROGRESS: drt_violations improved 88.6 % in window |  |
| epyc14 | dpkit-slw_sc_v3-3032776 | slw_sc_v3 | 5_2_route | 9.9 | drt_violations best 9602 last 9602 rows 2 | before-window best 68144, window best 9602 | PROGRESS: drt_violations improved 85.9 % in window |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_2_route | 26.1 | drt_violations best 3254 last 3254 rows 3 | before-window best 64408, window best 3254 | PROGRESS: drt_violations improved 94.9 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 13.3 | drt_violations best 74293 last 74293 rows 1 | before-window best 74293, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3096395 | qfd_qc_su_lane_w_l0_we96f11 | 5_1_grt | 6.1 | repair_TNS best 0 last 0 rows 221 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3095979 | qfd_qc_su_lane_w_l1_w0e61bf | 5_1_grt | 6.1 | repair_TNS best 0 last 0 rows 216 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3096103 | qfd_qc_su_lane_w_l2_w3e1dda | 5_1_grt | 6.1 | repair_TNS best 0 last 0 rows 246 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3096853 | qfd_qc_su_lane_w_l3_w3a64f4 | 5_1_grt | 6.1 | repair_TNS best 0 last 0 rows 86 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-coll_core-377664 | coll_core | 5_2_route | 7.2 | drt_violations best 83818 last 83818 rows 1 | before-window best 83818, window best 83818 | PROGRESS: drt_violations: active iteration at 23838 < best completed total 83818 (in-itera |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 31.1 | last meaningful line 2.8 h ago (15318/15318 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 23.5 | last meaningful line 0.7 h ago (165/165 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 31.1 | last meaningful line 3.5 h ago (15009/15009 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 31.1 | last meaningful line 3.5 h ago (17821/17821 lines) | PROGRESS: log still growing |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 5_1_grt | 10.4 | repair_TNS best 0 last 0 rows 196 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 5_1_grt | 10.4 | repair_TNS best 0 last 0 rows 197 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 5_1_grt | 10.4 | repair_TNS best 0 last 0 rows 260 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 5_1_grt | 10.4 | repair_TNS best 0 last 0 rows 219 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 5_2_route | 13.3 | drt_violations best 58858 last 58858 rows 1 | before-window best 58858, window best 58858 | PROGRESS: drt_violations: active iteration at 17987 < best completed total 58858 (in-itera |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-4134190 | cbn_q01 | 3_1_place_gp_skip_io | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3743347 | cbn_q01 | 3_5_place_dp | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-899399 | coll_ft | 5_1_grt | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-2615462 | kv3_hgi_v5 | 5_2_route | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3833100 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-895402 | sle_st_a_v2 | 2_1_floorplan | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 24.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-2369893 | cbn_q01 | 3_1_place_gp_skip_io | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1616505 | col_h9_r1__t1 | 5_2_route | 6.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1884861 | col_h9_r1__t1 | 5_2_route | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1895560 | col_h9_r1__t1 | 5_2_route | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 32.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v2__pv4242de79-2712458 | sle_st_a_v2 | 5_1_grt | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_a_v2__pv4242de79-2933032 | sle_st_a_v2 | 3_3_place_gp | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-1891744 | slw_hc2 | 3_3_place_gp | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-3184221 | kv3_hgi_v1 | 5_2_route | 8.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 26.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 25.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1872230 | s81disp-tap-t23-drt | - | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t4-drt-492892 | s81disp-tap-t4-drt | - | 4.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t50-drt-492538 | s81disp-tap-t50-drt | - | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-143930 | cbn_q00 | 3_1_place_gp_skip_io | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1015401 | cbn_q11 | 5_2_route | 6.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t8-2268961 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 5_1_grt | 14.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 23.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-756765 | s2eco-dp_kv3_io_cor_v1 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3004702 | s2eco-dp_ot_s81sl_leaf__t58 | - | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 12.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504 | qfd_dv_s5_ctl_repair4_leaf_nopr | 5_2_route | 12.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 10.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 13.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-t10-drt-1004918 | s81disp-tap-t10-drt | - | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 13.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |

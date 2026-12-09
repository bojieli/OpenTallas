# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'GRT-LABEL': 1, 'YOUNG': 103, 'NO-DATA': 16, 'KEEP': 47, 'PROGRESS': 18, 'PAUSED': 49}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 13.1 | last meaningful line 10.5 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 10.5 h | REPORT-ONLY: lane-own kit (S81-DSDV decides; never |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 27.7 | last meaningful line 17.5 h ago (13479/13479 lines) | NO-PROGRESS: no new non-iteration log line for 17.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 30.9 | last meaningful line 14.4 h ago (12655/12655 lines) | NO-PROGRESS: no new non-iteration log line for 14.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 16.9 | overflow best 0.2118 last 0.2893 rows 1287 | before-window best 0.2118, window best 0.2156 | NO-PROGRESS: overflow best 0.2156 vs 0.2118 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 2.7 | grt rounds 2 overflow 5:12428 -> 10:3250 | GRT-LABEL: DESIGN-FAIL: overflow 3250 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-4134190 | cbn_q01 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8753 last 0.8753 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-3743347 | cbn_q01 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-384482 | coll_core | 5_2_route | 6.8 | drt_violations best 9378 last 9378 rows 3 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-43146 | hd_lep0N | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-2615462 | kv3_hgi_v5 | 5_2_route | 1.6 | last meaningful line 0.1 h ago (356/357 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3833100 | ot_s81sl_leaf__t32 | 3_3_place_gp | 0.8 | overflow best 0.306 last 0.5657 rows 47 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3788648 | sle_ctl | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8 last 0.8165 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3458862 | sle_hc2 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-3567866 | slw_su_c | 3_3_place_gp | 1.0 | overflow best 0.2165 last 0.2165 rows 39 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-175453 | s2eco-dp_ot_s81sl_leaf__t54 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc10 | so_480899_pg_12202 | so_480899_pg_12202 | pg_check | 2.6 | last meaningful line 0.7 h ago (1041/1041 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 1.1 | last meaningful line 0.1 h ago (840/840 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_18 | tiles_qc8r_tiles_t11_18 | drt | 0.8 | last meaningful line 0.0 h ago (707/707 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_19 | tiles_qc8r_tiles_t11_19 | drt | 0.5 | last meaningful line 0.0 h ago (775/775 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_20 | tiles_qc8r_tiles_t11_20 | drt | 0.3 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_21 | tiles_qc8r_tiles_t11_21 | drt | 0.7 | last meaningful line 0.1 h ago (702/702 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_38 | tiles_qc8r_tiles_t11_38 | drt | 1.2 | last meaningful line 0.0 h ago (924/924 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 0.7 | last meaningful line 0.1 h ago (708/708 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 1.8 | last meaningful line 0.0 h ago (916/916 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_27 | tiles_qc8r_tiles_t14_27 | drt | 0.6 | last meaningful line 0.0 h ago (843/843 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-3696911 | cbf_q01_s2 | 5_2_route | 3.7 | last meaningful line 0.5 h ago (368/369 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-3031461 | slw_sc_v1 | 5_2_route | 9.6 | drt_violations best 10723 last 10723 rows 2 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v3-3032776 | slw_sc_v3 | 5_2_route | 9.6 | drt_violations best 9602 last 9602 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc14 | kvarea-coretx-r4 | kvarea-coretx-r4 | eq | 5.4 | last meaningful line 0.2 h ago (83254/83254 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | otc-3096834-27490 | 3096834 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-784659-20638 | 784659 | gate_b.ys | 2.5 | last meaningful line 2.2 h ago (198246/198246 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-938341-19550 | 938341 | gate_b.ys | 2.3 | last meaningful line 2.0 h ago (219621/219621 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-1440168 | s2eco-dp_ot_s81sl_leaf__t30 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v2__cl7b3062fa-1879081 | s2eco-dp_sle_stm_v2 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t10_21 | tiles_chain3_tiles_t10_21 | drt | 0.1 | last meaningful line 0.0 h ago (613/613 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t16_18 | tiles_chain3_tiles_t16_18 | drt | 0.1 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t19_16 | tiles_chain3_tiles_t19_16 | drt | 0.0 | last meaningful line 0.0 h ago (507/507 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t26_15 | tiles_chain3_tiles_t26_15 | drt | 0.0 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t27_14 | tiles_chain3_tiles_t27_14 | drt | 0.0 | last meaningful line 0.0 h ago (530/530 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t2_27 | tiles_chain3_tiles_t2_27 | drt | 0.2 | last meaningful line 0.0 h ago (997/997 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3364943 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 5.6 | last meaningful line 0.2 h ago (79/79 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3367497 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 5.6 | last meaningful line 1.8 h ago (336/1343 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3874750 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 5.3 | last meaningful line 0.3 h ago (78/78 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 4_1_cts | 12.1 | last meaningful line 0.5 h ago (16048/16048 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 5_2_route | 17.1 | last meaningful line 0.5 h ago (361/362 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3538886 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 7.4 | last meaningful line 1.0 h ago (356/357 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-997415 | s2eco-dp_kv3_hgi_v4 | - | 8.6 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chain3_tiles_t13_25 | tiles_chain3_tiles_t13_25 | drt | 2.7 | last meaningful line 0.0 h ago (991/991 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t13_27 | tiles_chain3_tiles_t13_27 | drt | 2.2 | last meaningful line 0.1 h ago (1545/1545 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t14_25 | tiles_chain3_tiles_t14_25 | drt | 0.2 | last meaningful line 0.0 h ago (618/618 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t23_13 | tiles_chain3_tiles_t23_13 | drt | 0.2 | last meaningful line 0.0 h ago (654/654 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t23_19 | tiles_chain3_tiles_t23_19 | drt | 0.1 | last meaningful line 0.0 h ago (597/597 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t26_22 | tiles_chain3_tiles_t26_22 | drt | 0.3 | last meaningful line 0.0 h ago (934/934 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t26_5 | tiles_chain3_tiles_t26_5 | drt | 0.0 | last meaningful line 0.0 h ago (664/664 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t27_13 | tiles_chain3_tiles_t27_13 | drt | 0.0 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t28_7 | tiles_chain3_tiles_t28_7 | drt | 0.0 | last meaningful line 0.0 h ago (564/564 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t3_24 | tiles_chain3_tiles_t3_24 | drt | 0.2 | last meaningful line 0.0 h ago (667/667 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t4_25 | tiles_chain3_tiles_t4_25 | drt | 0.1 | last meaningful line 0.0 h ago (772/772 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t8_7 | tiles_chain3_tiles_t8_7 | drt | 0.1 | last meaningful line 0.0 h ago (631/631 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 0.9 | last meaningful line 0.1 h ago (656/656 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 0.9 | last meaningful line 0.1 h ago (648/648 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_8 | tiles_qc8r_tiles_t10_8 | drt | 0.5 | last meaningful line 0.0 h ago (580/580 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.6 | last meaningful line 0.0 h ago (525/525 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_25 | tiles_qc8r_tiles_t11_25 | drt | 1.1 | last meaningful line 0.0 h ago (780/780 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_4 | tiles_qc8r_tiles_t11_4 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t12_15 | tiles_qc8r_tiles_t12_15 | drt | 0.5 | last meaningful line 0.0 h ago (724/724 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 0.5 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-377664 | coll_core | 5_2_route | 6.9 | drt_violations best 83818 last 83818 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3638894 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 7.3 | last meaningful line 4.8 h ago (338/1348 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-683515 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.9097 last 0.9097 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_su_c-1796298 | sle_su_c | 3_3_place_gp | 1.2 | overflow best 0.4749 last 0.4749 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2049471 | slw_su_c | 3_3_place_gp | 1.1 | overflow best 0.5581 last 0.5581 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t30-2876647 | s2eco-dp_ot_s81sl_leaf__t30 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3487862 | s2eco-dp_sle_fe_v2 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chain3_tiles_t13_26 | tiles_chain3_tiles_t13_26 | drt | 2.0 | last meaningful line 0.0 h ago (574/574 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t19_15 | tiles_chain3_tiles_t19_15 | drt | 0.0 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t20_21 | tiles_chain3_tiles_t20_21 | drt | 0.1 | last meaningful line 0.0 h ago (611/611 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t22_10 | tiles_chain3_tiles_t22_10 | drt | 0.1 | last meaningful line 0.0 h ago (593/593 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t24_25 | tiles_chain3_tiles_t24_25 | drt | 0.1 | last meaningful line 0.0 h ago (787/787 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t28_11 | tiles_chain3_tiles_t28_11 | drt | 0.1 | last meaningful line 0.0 h ago (459/459 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t2_18 | tiles_chain3_tiles_t2_18 | drt | 0.0 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t4_24 | tiles_chain3_tiles_t4_24 | drt | 0.3 | last meaningful line 0.0 h ago (687/687 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t5_14 | tiles_chain3_tiles_t5_14 | drt | 0.1 | last meaningful line 0.0 h ago (575/575 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t7_13 | tiles_chain3_tiles_t7_13 | drt | 0.2 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t7_9 | tiles_chain3_tiles_t7_9 | drt | 0.2 | last meaningful line 0.0 h ago (571/571 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 1.2 | last meaningful line 0.0 h ago (662/662 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_34 | tiles_qc8r_tiles_t10_34 | drt | 0.9 | last meaningful line 0.0 h ago (652/652 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_7 | tiles_qc8r_tiles_t10_7 | drt | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_34 | tiles_qc8r_tiles_t11_34 | drt | 0.3 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_40 | tiles_qc8r_tiles_t11_40 | drt | 1.3 | last meaningful line 0.0 h ago (905/905 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_1 | tiles_qc8r_tiles_t12_1 | drt | 0.6 | last meaningful line 0.0 h ago (970/970 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_13 | tiles_qc8r_tiles_t12_13 | drt | 0.6 | last meaningful line 0.0 h ago (713/713 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1174308 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_LP__t2-736699 | s2eco-dp_dsdv_slice_lepe_mu_LP__t2 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3151170 | s2eco-dp_ot_s81sl_leaf__t12 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1322311_short_9caefad63b | so_1322311_short_9caefad63b | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chain3_tiles_t13_24 | tiles_chain3_tiles_t13_24 | drt | 0.0 | last meaningful line 0.0 h ago (757/757 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t18_8 | tiles_chain3_tiles_t18_8 | drt | 0.3 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t1_16 | tiles_chain3_tiles_t1_16 | drt | 0.1 | last meaningful line 0.0 h ago (550/550 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t26_18 | tiles_chain3_tiles_t26_18 | drt | 0.2 | last meaningful line 0.0 h ago (820/820 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t4_10 | tiles_chain3_tiles_t4_10 | drt | 0.1 | last meaningful line 0.0 h ago (617/617 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t4_17 | tiles_chain3_tiles_t4_17 | drt | 0.2 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 0.4 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_17 | tiles_qc8r_tiles_t11_17 | drt | 1.5 | last meaningful line 0.0 h ago (985/985 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_42 | tiles_qc8r_tiles_t11_42 | drt | 0.4 | last meaningful line 0.0 h ago (721/721 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_16 | tiles_qc8r_tiles_t12_16 | drt | 0.4 | last meaningful line 0.0 h ago (762/762 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_2 | tiles_qc8r_tiles_t12_2 | drt | 0.1 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_26 | tiles_qc8r_tiles_t14_26 | drt | 0.1 | last meaningful line 0.0 h ago (563/563 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | acl-3249002 | acl | s2close.queue | 0.4 | last meaningful line 0.3 h ago (20/20 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | 5_2_route | 8.0 | last meaningful line 0.5 h ago (299/300 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-3542529 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 5.3 | last meaningful line -0.0 h ago (5946/5946 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-63306 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 9.7 | last meaningful line 4.8 h ago (339/1348 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_4_place_resized | 19.0 | last meaningful line 1.0 h ago (472/472 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_pc_v3-2791390 | s2eco-dp_kv3_pc_v3 | - | 7.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2017027 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 4.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t12-2976307 | s2eco-dp_serdes__t12 | - | 10.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-692805 | s2eco-dp_serdes__t16 | - | 8.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-412023 | s2eco-dp_serdes__t2 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_2_route | 16.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | generate_abstract | 16.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_2_route | 16.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-1383190 | col_h9_r0_p6__t1 | stage1 | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_586209_ff_94950 | so_586209_ff_94950 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_586209_tt_94950 | so_586209_tt_94950 | abstract_exact | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_675272_short_807207d7bc | so_675272_short_807207d7bc | generate_abstract | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3056373 | col_h9_r0_p6__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3152764 | col_h9_r1__t1 | abstract_exact | 9.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-967207 | col_h9_r1__t1 | 5_2_route | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1200643 | col_h9_r1__t1 | 5_2_route | 6.5 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1410399 | col_h9_r1__t1 | 5_2_route | 6.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_2873622_pg_99491 | so_2873622_pg_99491 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 5_2_route | 15.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 5_2_route | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1759267 | col_h9_r0_p3__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-3452393 | hd_lep0N | 5_2_route | 7.7 | drt_violations best 584 last 764 rows 18 | before-window best 82194, window best 584 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 37.5 | last meaningful line 6.5 h ago (1418/2427 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3031691 | slw_sc_v1 | 5_2_route | 9.6 | drt_violations best 8008 last 8008 rows 3 | before-window best 70105, window best 8008 | PROGRESS: drt_violations improved 88.6 % in window |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_2_route | 25.9 | drt_violations best 7003 last 7003 rows 2 | before-window best 64408, window best 7003 | PROGRESS: drt_violations improved 89.1 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 13.1 | drt_violations best 74293 last 74293 rows 1 | before-window best 74293, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3096395 | qfd_qc_su_lane_w_l0_we96f11 | 5_1_grt | 5.8 | repair_TNS best 0 last 0 rows 196 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3095979 | qfd_qc_su_lane_w_l1_w0e61bf | 5_1_grt | 5.8 | repair_TNS best 0 last 0 rows 190 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3096103 | qfd_qc_su_lane_w_l2_w3e1dda | 5_1_grt | 5.8 | repair_TNS best 0 last 0 rows 216 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3096853 | qfd_qc_su_lane_w_l3_w3a64f4 | 5_1_grt | 5.8 | repair_TNS best 0 last 0 rows 54 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 30.9 | last meaningful line 2.5 h ago (15318/15318 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 23.2 | last meaningful line 0.8 h ago (164/164 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 30.9 | last meaningful line 3.3 h ago (15009/15009 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 30.9 | last meaningful line 3.3 h ago (17821/17821 lines) | PROGRESS: log still growing |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 5_1_grt | 10.2 | repair_TNS best 0 last 0 rows 157 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 5_1_grt | 10.2 | repair_TNS best 0 last 0 rows 158 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 5_1_grt | 10.2 | repair_TNS best 0 last 0 rows 223 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 5_1_grt | 10.2 | repair_TNS best 0 last 0 rows 181 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 5_2_route | 13.0 | drt_violations best 58858 last 58858 rows 1 | before-window best 58858, window best 58858 | PROGRESS: drt_violations: active iteration at 23952 < best completed total 58858 (in-itera |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 24.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-2369893 | cbn_q01 | 3_1_place_gp_skip_io | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbn_q11__cl5cc92dfe-2325891 | cbn_q11 | 3_3_place_gp | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1616505 | col_h9_r1__t1 | 5_2_route | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1884861 | col_h9_r1__t1 | 5_2_route | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1895560 | col_h9_r1__t1 | 5_2_route | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 32.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1885400 | sle_hc0 | 3_5_place_dp | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_a_v2__pv4242de79-2712458 | sle_st_a_v2 | 5_1_grt | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_a_v2__pv4242de79-2933032 | sle_st_a_v2 | 2_1_floorplan | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-1891744 | slw_hc2 | 3_3_place_gp | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-3184221 | kv3_hgi_v1 | 5_2_route | 7.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 26.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 25.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1872230 | s81disp-tap-t23-drt | - | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t4-drt-492892 | s81disp-tap-t4-drt | - | 4.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t50-drt-492538 | s81disp-tap-t50-drt | - | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-143930 | cbn_q00 | 3_1_place_gp_skip_io | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1015401 | cbn_q11 | 5_2_route | 5.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t8-2268961 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 5_1_grt | 14.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-2417594 | slw_st_a_v1 | 3_5_place_dp | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 23.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-756765 | s2eco-dp_kv3_io_cor_v1 | - | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3004702 | s2eco-dp_ot_s81sl_leaf__t58 | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 12.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-bk_sel__t2-222758 | bk_sel__t2 | 3_1_place_gp_skip_io | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-3738948 | ot_s81sl_leaf__t56 | 3_3_place_gp | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3229640 | svc_hi_dsdv_svc_rs__t4_att | 3_4_place_resized | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504 | qfd_dv_s5_ctl_repair4_leaf_nopr | 5_1_grt | 11.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 10.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 12.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-t10-drt-1004918 | s81disp-tap-t10-drt | - | 5.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 12.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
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

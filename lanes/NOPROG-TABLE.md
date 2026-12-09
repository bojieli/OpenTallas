# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 98, 'NO-DATA': 16, 'KEEP': 43, 'PROGRESS': 14, 'PAUSED': 61}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 25.7 | last meaningful line 15.5 h ago (13479/13479 lines) | NO-PROGRESS: no new non-iteration log line for 15.5 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 28.9 | last meaningful line 12.4 h ago (12655/12655 lines) | NO-PROGRESS: no new non-iteration log line for 12.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1780345 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 10.0 | grt rounds 2 overflow 5:62526 -> 10:34686 | GRT-LABEL: DESIGN-FAIL: overflow 34686 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-384482 | coll_core | 5_2_route | 4.8 | drt_violations best 81311 last 81311 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1091732 | hd_lep0N | 3_3_place_gp | 0.8 | overflow best 0.2324 last 0.2452 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N-3452393 | hd_lep0N | 5_2_route | 5.7 | drt_violations best 586 last 586 rows 14 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-175453 | s2eco-dp_ot_s81sl_leaf__t54 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc10 | so_480899_pg_12202 | so_480899_pg_12202 | pg_check | 0.6 | last meaningful line 0.3 h ago (35/35 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t0_20 | tiles_qc8r_tiles_t0_20 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_0 | tiles_qc8r_tiles_t10_0 | drt | 0.2 | last meaningful line 0.0 h ago (672/672 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_1 | tiles_qc8r_tiles_t10_1 | drt | 0.5 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_10 | tiles_qc8r_tiles_t10_10 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_11 | tiles_qc8r_tiles_t10_11 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t10_24 | tiles_qc8r_tiles_t10_24 | drt | 1.1 | last meaningful line 0.1 h ago (840/840 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_13 | tiles_qc8r_tiles_t11_13 | drt | 0.7 | last meaningful line 0.0 h ago (963/963 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_20 | tiles_qc8r_tiles_t14_20 | drt | 0.3 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 35.5 | last meaningful line 4.5 h ago (1418/2426 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-3696911 | cbf_q01_s2 | 5_2_route | 1.7 | last meaningful line 0.2 h ago (356/357 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-3031461 | slw_sc_v1 | 5_2_route | 7.6 | drt_violations best 69546 last 69546 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3031691 | slw_sc_v1 | 5_2_route | 7.6 | drt_violations best 70105 last 70105 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v3-3032776 | slw_sc_v3 | 5_2_route | 7.6 | drt_violations best 68144 last 68144 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | kvarea-coretx-r4 | kvarea-coretx-r4 | eq | 3.4 | last meaningful line 0.5 h ago (82249/82249 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-1247153-14589 | 1247153 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1352439-19562 | 1352439 | gate_b.ys | 4.3 | last meaningful line 3.2 h ago (173344/173344 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | otc-474262-29089 | 474262 | gold_b.ys | 0.8 | last meaningful line 0.5 h ago (110458/110458 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-784659-20638 | 784659 | gate_b.ys | 0.5 | last meaningful line 0.2 h ago (198246/198246 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-938341-19550 | 938341 | gate_b.ys | 0.3 | last meaningful line 0.1 h ago (219621/219621 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_588155_ff_49749 | so_588155_ff_49749 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | so_588155_tt_49749 | so_588155_tt_49749 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | so_783615_short_24d4199ede | so_783615_short_24d4199ede | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t0_19 | tiles_chain3_tiles_t0_19 | drt | 0.1 | last meaningful line 0.0 h ago (752/752 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t20_23 | tiles_chain3_tiles_t20_23 | drt | 0.2 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t21_22 | tiles_chain3_tiles_t21_22 | drt | 0.3 | last meaningful line 0.0 h ago (906/906 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t23_10 | tiles_chain3_tiles_t23_10 | drt | 0.2 | last meaningful line 0.0 h ago (710/710 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t4_3 | tiles_chain3_tiles_t4_3 | drt | 0.1 | last meaningful line -0.0 h ago (805/805 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t7_20 | tiles_chain3_tiles_t7_20 | drt | 0.2 | last meaningful line 0.0 h ago (731/731 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_trim_t23_25 | tiles_qc8r_trim_t23_25 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_2_route | 23.9 | drt_violations best 64408 last 64408 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 4_1_cts | 10.1 | last meaningful line 0.3 h ago (16010/16010 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 5_1_grt | 15.1 | last meaningful line 0.1 h ago (1517/1523 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3538886 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 5.4 | last meaningful line 0.3 h ago (350/351 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3096395 | qfd_qc_su_lane_w_l0_we96f11 | 5_1_grt | 3.8 | repair_Viol best 810 last 810 rows 361 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3095979 | qfd_qc_su_lane_w_l1_w0e61bf | 5_1_grt | 3.8 | repair_Viol best 804 last 804 rows 298 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3096103 | qfd_qc_su_lane_w_l2_w3e1dda | 5_1_grt | 3.8 | repair_Viol best 865 last 865 rows 703 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-997415 | s2eco-dp_kv3_hgi_v4 | - | 6.6 |  | NO-DATA: no log found |  |
| epyc7 | tiles_chain3_tiles_t13_25 | tiles_chain3_tiles_t13_25 | drt | 0.7 | last meaningful line 0.0 h ago (551/551 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t13_27 | tiles_chain3_tiles_t13_27 | drt | 0.2 | last meaningful line 0.0 h ago (1043/1043 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t15_8 | tiles_chain3_tiles_t15_8 | drt | 0.1 | last meaningful line 0.0 h ago (782/782 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t18_18 | tiles_chain3_tiles_t18_18 | drt | 0.2 | last meaningful line 0.0 h ago (481/481 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t22_8 | tiles_chain3_tiles_t22_8 | drt | 0.2 | last meaningful line 0.0 h ago (711/711 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t28_13 | tiles_chain3_tiles_t28_13 | drt | 0.1 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t4_7 | tiles_chain3_tiles_t4_7 | drt | 0.1 | last meaningful line 0.0 h ago (605/605 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t4_8 | tiles_chain3_tiles_t4_8 | drt | 0.1 | last meaningful line 0.0 h ago (502/502 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t6_15 | tiles_chain3_tiles_t6_15 | drt | 0.2 | last meaningful line 0.0 h ago (849/849 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t7_21 | tiles_chain3_tiles_t7_21 | drt | 0.0 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t7_23 | tiles_chain3_tiles_t7_23 | drt | 0.2 | last meaningful line 0.0 h ago (802/802 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t9_22 | tiles_chain3_tiles_t9_22 | drt | 0.1 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t0_18 | tiles_qc8r_tiles_t0_18 | drt | 1.1 | last meaningful line 0.0 h ago (860/860 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_18 | tiles_qc8r_tiles_t10_18 | drt | 0.6 | last meaningful line 0.0 h ago (783/783 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_2 | tiles_qc8r_tiles_t10_2 | drt | 0.3 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_25 | tiles_qc8r_tiles_t10_25 | drt | 0.9 | last meaningful line 0.1 h ago (656/656 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_27 | tiles_qc8r_tiles_t10_27 | drt | 1.0 | last meaningful line 0.0 h ago (970/970 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_3 | tiles_qc8r_tiles_t10_3 | drt | 0.4 | last meaningful line 0.0 h ago (632/632 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t10_35 | tiles_qc8r_tiles_t10_35 | drt | 0.9 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_16 | tiles_qc8r_tiles_t11_16 | drt | 0.6 | last meaningful line 0.0 h ago (649/649 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1015401 | cbn_q11 | 5_2_route | 3.7 | drt_violations best 63519 last 63519 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-377664 | coll_core | 5_2_route | 4.9 | drt_violations best 83818 last 83818 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3638894 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.3 | last meaningful line 2.8 h ago (338/1345 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 21.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3004766-15060 | 3004766 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t30-2876647 | s2eco-dp_ot_s81sl_leaf__t30 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3487862 | s2eco-dp_sle_fe_v2 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc8 | so_3719108_short_763afe62a6 | so_3719108_short_763afe62a6 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t0_14 | tiles_chain3_tiles_t0_14 | drt | 0.0 | last meaningful line 0.0 h ago (518/518 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t12_14 | tiles_chain3_tiles_t12_14 | drt | 0.3 | last meaningful line 0.0 h ago (726/726 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t13_17 | tiles_chain3_tiles_t13_17 | drt | 0.1 | last meaningful line 0.0 h ago (820/820 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t14_27 | tiles_chain3_tiles_t14_27 | drt | 0.6 | last meaningful line 0.1 h ago (964/964 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t15_15 | tiles_chain3_tiles_t15_15 | drt | 0.1 | last meaningful line 0.0 h ago (797/797 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t16_16 | tiles_chain3_tiles_t16_16 | drt | 0.3 | last meaningful line 0.0 h ago (652/652 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t1_20 | tiles_chain3_tiles_t1_20 | drt | 0.1 | last meaningful line 0.0 h ago (487/487 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t1_7 | tiles_chain3_tiles_t1_7 | drt | 0.2 | last meaningful line 0.0 h ago (746/746 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t4_9 | tiles_chain3_tiles_t4_9 | drt | 0.1 | last meaningful line 0.0 h ago (534/534 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t9_9 | tiles_chain3_tiles_t9_9 | drt | 0.2 | last meaningful line 0.0 h ago (543/543 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 1.2 | last meaningful line 0.0 h ago (722/722 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_30 | tiles_qc8r_tiles_t10_30 | drt | 0.3 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_34 | tiles_qc8r_tiles_t10_34 | drt | 0.9 | last meaningful line 0.1 h ago (650/650 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t10_7 | tiles_qc8r_tiles_t10_7 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t13_38 | tiles_qc8r_tiles_t13_38 | drt | 0.6 | last meaningful line 0.0 h ago (774/774 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3229640 | svc_hi_dsdv_svc_rs__t4_att | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_LP__t2-736699 | s2eco-dp_dsdv_slice_lepe_mu_LP__t2 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3151170 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chain3_tiles_t17_15 | tiles_chain3_tiles_t17_15 | drt | 0.3 | last meaningful line 0.0 h ago (596/596 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t21_15 | tiles_chain3_tiles_t21_15 | drt | 0.1 | last meaningful line 0.0 h ago (553/553 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t3_18 | tiles_chain3_tiles_t3_18 | drt | 0.1 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t7_27 | tiles_chain3_tiles_t7_27 | drt | 0.2 | last meaningful line 0.0 h ago (1009/1009 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t8_23 | tiles_chain3_tiles_t8_23 | drt | 0.1 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_17 | tiles_qc8r_tiles_t0_17 | drt | 1.0 | last meaningful line 0.0 h ago (838/838 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_12 | tiles_qc8r_tiles_t10_12 | drt | 0.7 | last meaningful line 0.0 h ago (707/707 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_21 | tiles_qc8r_tiles_t10_21 | drt | 0.8 | last meaningful line 0.0 h ago (1031/1031 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_36 | tiles_qc8r_tiles_t10_36 | drt | 0.8 | last meaningful line 0.0 h ago (969/969 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 0.4 | last meaningful line 0.0 h ago (516/516 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_0 | tiles_qc8r_tiles_t11_0 | drt | 0.3 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-3542529 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 3.3 | last meaningful line 0.3 h ago (61/61 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-63306 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 7.7 | last meaningful line 2.8 h ago (339/1346 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (243/243 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | kvpc-clk2-r828e1c2a5 | kvpc-clk2-r828e1c2a5 | reroute | 4.4 | last meaningful line 0.2 h ago (350/350 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | kvpc-clk2-r877307f5d | kvpc-clk2-r877307f5d | reroute | 4.4 | last meaningful line 0.0 h ago (2496/2496 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2017027 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 2.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-412023 | s2eco-dp_serdes__t2 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | so_3647336_ff_47932 | so_3647336_ff_47932 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_3647336_tt_47932 | so_3647336_tt_47932 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_2_route | 14.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 5_2_route | 14.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_2_route | 14.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2087058_short_00efc9910a | so_2087058_short_00efc9910a | generate_abstract | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3068325 | col_h9_r0_p4__t1 | abstract_exact | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3056373 | col_h9_r0_p6__t1 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3133859 | col_h9_r1__t1 | 5_2_route | 7.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1196165_short_a02c739d90 | so_1196165_short_a02c739d90 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2179513 | col_h10_r2__t1 | 5_2_route | 10.0 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 5_1_grt | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 5_2_route | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 5_2_route | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1759267 | col_h9_r0_p3__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 21.3 | last meaningful line 10.2 h ago (1531/2541 lines) | PROGRESS: computing (0.96 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 11.1 | drt_violations best 74293 last 74293 rows 1 | before-window best 74293, window best 74293 | PROGRESS: drt_violations: active iteration at 29267 < best completed total 74293 (in-itera |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3096853 | qfd_qc_su_lane_w_l3_w3a64f4 | 5_1_grt | 3.8 | repair_TNS best 0 last 0 rows 65 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 11.1 | last meaningful line 8.5 h ago (59/59 lines) | PROGRESS: computing (1 cores), quiet 8.52 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 4_1_cts | 12.3 | last meaningful line 0.8 h ago (9379/9379 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 28.9 | last meaningful line 0.5 h ago (15318/15318 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 21.2 | last meaningful line 0.7 h ago (160/160 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 28.9 | last meaningful line 1.3 h ago (15009/15009 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 28.9 | last meaningful line 1.3 h ago (17821/17821 lines) | PROGRESS: log still growing |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 5_1_grt | 8.2 | repair_TNS best 0 last 0 rows 113 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 5_1_grt | 8.2 | repair_TNS best 0 last 0 rows 114 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 5_1_grt | 8.2 | repair_TNS best 0 last 0 rows 152 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 5_1_grt | 8.2 | repair_TNS best 0 last 0 rows 143 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 5_2_route | 11.0 | drt_violations best 58858 last 58858 rows 1 | before-window best 58858, window best 58858 | PROGRESS: drt_violations: active iteration at 48905 < best completed total 58858 (in-itera |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-510518 | col_h9_r0_p6__t1 | 5_2_route | 10.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-506568 | col_h9_r0_p6__t1 | generate_abstract | 10.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-1447765 | col_h9_r0_p6__t1 | 6_report | 10.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-1164164 | col_h9_r0_p6__t1 | 5_2_route | 10.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-1383190 | col_h9_r0_p6__t1 | 5_2_route | 10.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | stage1 | 14.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1535248 | kv3_hgi_v5 | 4_1_cts | 7.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | s81disp-tap-t54-drt-449017 | s81disp-tap-t54-drt | - | 10.6 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 22.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1616505 | col_h9_r1__t1 | 5_2_route | 3.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1884861 | col_h9_r1__t1 | 5_2_route | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1895560 | col_h9_r1__t1 | 5_2_route | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3152764 | col_h9_r1__t1 | 5_2_route | 7.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-967207 | col_h9_r1__t1 | 5_2_route | 4.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1200643 | col_h9_r1__t1 | 5_2_route | 4.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1410399 | col_h9_r1__t1 | 5_2_route | 4.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 30.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3364943 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3367497 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3874750 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 3.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-3184221 | kv3_hgi_v1 | 5_2_route | 5.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 24.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 23.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1872230 | s81disp-tap-t23-drt | - | 6.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t4-drt-492892 | s81disp-tap-t4-drt | - | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t50-drt-492538 | s81disp-tap-t50-drt | - | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t55-drt-1871443 | s81disp-tap-t55-drt | - | 6.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 10.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-hd_mesh-1992549 | hd_mesh | 5_2_route | 10.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-596636 | ot_s81sl_leaf__t24 | s2close.queue | 14.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-1631534 | ot_s81sl_leaf__t57 | 5_1_grt | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504 | qfd_dv_s5_ctl_repair4_leaf_nopr | 3_3_place_gp | 9.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 10.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt5-drt-413972 | s81disp-tap-kvt5-drt | - | 10.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-t10-drt-1004918 | s81disp-tap-t10-drt | - | 3.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 10.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | 5_2_route | 6.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_3_place_gp | 17.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-2053391 | ot_s81sl_leaf__t32 | 3_3_place_gp | 8.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 14.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_3_place_gp | 14.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_kv3_pc_v3-2791390 | s2eco-dp_kv3_pc_v3 | - | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_serdes__t12-2976307 | s2eco-dp_serdes__t12 | - | 8.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_serdes__t16-692805 | s2eco-dp_serdes__t16 | - | 6.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-94934b6a | s2eco-ot_s81sl_leaf__t15-94934b6a | - | 11.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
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

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 21:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'YOUNG': 73, 'NO-DATA': 28, 'KEEP': 24, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 27.5 | overflow best 0.217 last 0.503 rows 5167 | before-window best 0.217, window best 0.3806 | NO-PROGRESS: overflow best 0.3806 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 27.6 | overflow best 0.2268 last 0.4825 rows 3860 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 44.6 | last meaningful line 21.4 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | otc-3637786-24722 | 3637786 | s2close.queue | 15.1 | last meaningful line 15.0 h ago (32/32 lines) | NO-PROGRESS: no new non-iteration log line for 15.0 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-178467 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-125331 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.8 | last meaningful line 0.3 h ago (84/84 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-135271 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.5 | overflow best 0.6543 last 0.6543 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mus_C__t1-167940 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (7395/7395 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1297679 | kv3_hg_v1__r889141819 | 3_4_place_resized | 2.2 | last meaningful line 0.1 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-2851519 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.3 h ago (564/564 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-22744 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (548/548 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v3-3884137 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-583386 | kv3_pc_v1 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (8199/8199 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-3410120 | kv3_pv_v1 | 3_3_place_gp | 1.0 | overflow best 0.0998 last 0.0998 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v3-238857 | kv3_pv_v3 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (9738/9738 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-3982717 | kv3_pv_v4n | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7933 last 0.7933 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4ne-2886297 | kv3_pv_v4ne | 3_4_place_resized | 1.4 | last meaningful line 0.2 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t36-1029574 | ot_s81sl_leaf__t36 | 5_2_route | 2.4 | last meaningful line 0.5 h ago (313/314 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-582250 | ot_s81sl_leaf__t5 | 5_2_route | 2.6 | drt_violations best 26080 last 26080 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-727993 | sle_ctl | 5_2_route | 2.5 | last meaningful line 0.3 h ago (320/321 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5_att-185614 | svc_hi_dsdv_svc_rs__t5_att | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (1511/1511 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-t4_dx15-510547 | t4_dx15 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8318 last 0.8318 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-t4_dx5-724188 | t4_dx5 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9627 last 0.9627 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-t6_cap1500-274380 | t6_cap1500 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.7337 last 0.7337 rows 26 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-t6_dx5-266948 | t6_dx5 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7337 last 0.7337 rows 26 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | otc-1174182-20291 | 1174182 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-959776-31398 | 959776 | parent | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | s81colmerge_arml_merge | s81colmerge_arml_merge | route | 2.8 | last meaningful line 0.2 h ago (127/128 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | so_2345465_ff_60019 | so_2345465_ff_60019 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2345465_tt_60019 | so_2345465_tt_60019 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | unruffled_leavitt | unruffled_leavitt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-555835 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (333/349 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1292088 | kv3_hub_C | 5_2_route | 2.8 | drt_violations best 132994 last 132994 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-3672072 | ot_s81sl_leaf__t38 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6588 last 0.6588 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t3-1424129 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 2.7 | last meaningful line 0.1 h ago (489/489 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2281207 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.7398 last 0.7398 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | klegacy-ot_s81sl_xrt1_rfjtall-2012239 | ot_s81sl_xrt1_rfjtall | 5_2_route | 2.1 | last meaningful line 0.0 h ago (242/243 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1560256-24660 | 1560256 | drt | 2.6 | last meaningful line 0.1 h ago (984/984 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-1615166-10308 | 1615166 | drt | 2.5 | last meaningful line 0.1 h ago (833/833 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-1638310-26834 | 1638310 | drt | 2.5 | last meaningful line 0.1 h ago (1013/1013 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | otc-1741433-14535 | 1741433 | drt | 2.4 | last meaningful line 0.6 h ago (1014/1014 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-1816487-11025 | 1816487 | drt | 2.3 | last meaningful line 0.2 h ago (819/819 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1913269-25695 | 1913269 | drt | 2.2 | last meaningful line 0.6 h ago (1015/1015 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_hd_lep0N_w-3851715 | s2eco-dp_hd_lep0N_w | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | s81bksel_pinfix | s81bksel_pinfix | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 2.6 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-3818286 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.87 last 0.8713 rows 21 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1-440910 | kv3_pv_v1 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (359/363 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-3551375 | kv3_pv_v2ne | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (207/207 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2594864-24082 | 2594864 | tcl_trim | 0.8 | last meaningful line 0.3 h ago (38/38 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2660008-26134 | 2660008 | crop | 0.8 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2283086 | kv3_pv_v1e | 5_1_grt | 1.6 | last meaningful line 1.0 h ago (275/1284 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3e-366708 | kv3_pv_v3e | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-1040523 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 0.0 h ago (943/943 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-2848574 | ot_s81sl_leaf__t36 | 5_2_route | 2.3 | drt_violations best 45423 last 45423 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-rs__t3-743576 | rs__t3 | 5_1_grt | 2.9 | last meaningful line 0.1 h ago (1470/1484 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2767776 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.6 | overflow best 0.6476 last 0.6476 rows 23 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-2357425 | svc_lo_dsdv_svc_rs__t7 | 2_1_floorplan | 0.9 | last meaningful line 0.0 h ago (1525/1525 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1281281 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 1.8 | overflow best 0.2335 last 0.2335 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-1064592-6347 | 1064592 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (70/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1380405-20356 | 1380405 | s2close.queue | 2.6 | last meaningful line 2.5 h ago (6/6 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-261808-21350 | 261808 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-364002 | s2eco-dp_kv3_pv_v4 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | so_1323869_ff_83046 | so_1323869_ff_83046 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1323869_tt_83046 | so_1323869_tt_83046 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-943217 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.7 | overflow best 0.6504 last 0.6504 rows 24 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075626 | kv3_pc_v1 | 5_2_route | 2.7 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1075690 | kv3_pc_v1 | 5_2_route | 2.7 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2807478 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.3 h ago (508/508 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-3370597 | ot_s81sl_leaf__t6 | 5_2_route | 3.7 | drt_violations best 8895 last 8895 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-rs__t6-433830 | rs__t6 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (10599/10599 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1343230 | sle_ctl | 5_2_route | 2.5 | last meaningful line 0.3 h ago (315/316 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-106759 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.2 | last meaningful line 0.8 h ago (100/100 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 1.8 | overflow best 0.7666 last 0.7666 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | otc-3287198-6457 | 3287198 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3323494-12647 | 3323494 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-2854695 | s2eco-dp_kv3_pc | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3125884 | s2eco-dp_ot_s81sl_leaf__t3 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_sle_stm_v2__cl55be2264-2192370 | s2eco-dp_sle_stm_v2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2357081 | s2eco-dp_slw_su_c | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1780812 | s2wide_1780812 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_1781712 | s2wide_1781712 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | s2wide_2457572 | s2wide_2457572 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | so_1564143_ff_80476 | so_1564143_ff_80476 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_1564143_tt_80476 | so_1564143_tt_80476 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_2869700_ff_94843 | so_2869700_ff_94843 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1534/1534 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2869700_tt_94843 | so_2869700_tt_94843 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1534/1534 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_370726_short_83da8c7d6e | so_370726_short_83da8c7d6e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_930042_ff_52246 | so_930042_ff_52246 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (14/14 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_930042_tt_52246 | so_930042_tt_52246 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (14/14 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_931578_ff_97487 | so_931578_ff_97487 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (2196/2196 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_942569_ff_2693 | so_942569_ff_2693 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_942569_tt_2693 | so_942569_tt_2693 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1124462-5761 | 1124462 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1429089-25962 | 1429089 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1448458-16917 | 1448458 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-1450245-13884 | 1450245 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-2635942 | s2eco-dp_kv3_hg_v1p6 | - | 2.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-1321237 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t3-3072343 | s2eco-dp_serdes__t3 | - | 4.3 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1145348-22511 | 1145348 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1985884-24507 | 1985884 | macros_only_36 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1994925-13353 | 1994925 | macros_only_34 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1997060-3341 | 1997060 | macros_only_7 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2002905-27480 | 2002905 | deck_pin | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2004969-21995 | 2004969 | landing | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2014760-13701 | 2014760 | macros_only_3 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2015783-10802 | 2015783 | macros_only_36 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2023514-21940 | 2023514 | macros_only_43 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2029338-16327 | 2029338 | macros_only_9 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2031973-24096 | 2031973 | macros_only_36 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032308-16895 | 2032308 | macros_only_41 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2032666-10921 | 2032666 | macros_only_8 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2035030-2491 | 2035030 | macros_only_43 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2040601-10051 | 2040601 | macros_only_43 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2049242-17250 | 2049242 | macros_only_40 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2053761-12693 | 2053761 | def | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2069285-24182 | 2069285 | macros_only_43 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r8b421e514-1151391 | kv3_pc | 5_1_grt | 2.3 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 18.5 | last meaningful line 10.0 h ago (1306/2323 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

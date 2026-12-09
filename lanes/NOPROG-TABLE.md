# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 13:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 65, 'NO-DATA': 35, 'KEEP': 45, 'PROGRESS': 8, 'PAUSED': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3364943 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 12.6 | grt rounds 2 overflow 5:111509 -> 10:81933 | GRT-LABEL: DESIGN-FAIL: overflow 81933 at round 10 > 1000 |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-3542529 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 12.3 | grt rounds 2 overflow 5:43886 -> 10:40473 | GRT-LABEL: DESIGN-FAIL: overflow 40473 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3305772 | cbn_q01 | 5_2_route | 5.2 | drt_violations best 64014 last 64014 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-2197603 | cbn_q01 | 6_report | 6.0 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1829996 | hd_lep0N | 5_2_route | 6.2 | drt_violations best 48 last 48 rows 9 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3684886 | ot_s81sl_leaf__t8 | 3_3_place_gp | 4.9 | overflow best 0.2993 last 0.6283 rows 590 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3315838 | sle_ctl | 4_1_cts | 5.1 | last meaningful line 0.2 h ago (16166/16166 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2189255 | sle_hc2 | 5_2_route | 6.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1354586-17713 | 1354586 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-3358153 | s2eco-dp_ot_s81sl_leaf__t54 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (14/14 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-1015535 | s2eco-dp_serdes__t1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1318002_ff_66203 | so_1318002_ff_66203 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1318002_tt_66203 | so_1318002_tt_66203 | 5_2_route | 0.2 | last meaningful line 0.0 h ago (348/348 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_1418390_ff_48658 | so_1418390_ff_48658 | signoff_stage2_20261209_213653 | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_1418390_tt_48658 | so_1418390_tt_48658 | signoff_stage2_20261209_213653 | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_1418867_ff_39406 | so_1418867_ff_39406 | signoff_stage2_20261209_213655 | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | so_1418867_tt_39406 | so_1418867_tt_39406 | signoff_stage2_20261209_213655 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3650630 | sle_hc0 | 5_2_route | 6.3 | last meaningful line 0.1 h ago (284/285 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-336142-3931 | 336142 | s2close.queue14 | 0.4 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-414491-15350 | 414491 | s2close.queue14 | 5.3 | last meaningful line 5.3 h ago (4/4 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | otc-474161-20536 | 474161 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-3011809 | s2eco-dp_slw_sc_v3 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-lepwest-m9reroute2 | s2eco-lepwest-m9reroute2 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_m8o_t15_40 | tiles_qc8r_m8o_t15_40 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_m8o_t15_41 | tiles_qc8r_m8o_t15_41 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_m8o_t15_42 | tiles_qc8r_m8o_t15_42 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | 5_2_route | 3.5 | last meaningful line 0.6 h ago (345/346 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 1_synth | 0.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-387180 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.6 | last meaningful line 0.1 h ago (7431/7431 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-551688 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v1__cl42bc8b12-1098587 | kv3_hgi_v1 | 5_2_route | 3.1 | drt_violations best 39640 last 39640 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 3_3_place_gp | 0.6 | overflow best 0.3036 last 0.428 rows 3 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-1043052 | svc_hi_dsdv_svc_rs__t2 | 5_2_route | 6.2 | last meaningful line 0.5 h ago (1311/1312 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-1613939 | tt_ctlm | 5_2_route | 2.6 | drt_violations best 4293 last 4293 rows 3 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | mystifying_shtern | mystifying_shtern | s2close.queue | 0.7 | last meaningful line 0.3 h ago (41/41 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1350475-4076 | 1350475 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1350843-31795 | 1350843 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1351258-6256 | 1351258 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1351385-30987 | 1351385 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1351561-17560 | 1351561 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1351819-2093 | 1351819 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-1583283-16107 | 1583283 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_gunit__t1-50180 | s2eco-dp_gunit__t1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-2365051 | s2eco-dp_kv3_hgi_v4 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | s81disp-tap-t23-drt-1563118 | s81disp-tap-t23-drt | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | s81disp-tap-t4-drt-1543031 | s81disp-tap-t4-drt | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | s81disp-tap-t50-drt-1299416 | s81disp-tap-t50-drt | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | thirsty_bassi | thirsty_bassi | s2close.queue | 0.5 | last meaningful line 0.3 h ago (40/40 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_37 | tiles_qc8r_tiles_t14_37 | drt | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | angry_herschel | angry_herschel | s2close.queue | 0.7 | last meaningful line 0.5 h ago (41/41 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3998694 | kv3_hub_Wi | 3_3_place_gp | 3.5 | overflow best 0.1428 last 0.1428 rows 43 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1055953 | kv3_pv_v12e | 3_3_place_gp | 0.7 | overflow best 0.1464 last 0.1464 rows 37 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 5_2_route | 21.3 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-3168876 | slw_st_a_v1 | 5_2_route | 5.9 | drt_violations best 55559 last 55559 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3186197 | slw_st_a_v1 | 5_2_route | 5.9 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1451415-28419 | 1451415 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-1591253 | s2eco-dp_kv3_io_cor_v1 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3004702 | s2eco-dp_ot_s81sl_leaf__t58 | - | 8.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-1635394 | s2eco-dp_sle_fe_v2 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chain3_tiles_t13_26 | tiles_chain3_tiles_t13_26 | drt | 0.7 | last meaningful line 0.0 h ago (438/438 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | determined_chatterjee | determined_chatterjee | s2close.queue | 0.5 | last meaningful line 0.3 h ago (20/20 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_ctl_n-1736869 | hd_ctl_n | 3_3_place_gp | 0.4 | overflow best 0.1861 last 0.2412 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_ctl_n-2038348 | hd_ctl_n | 3_3_place_gp | 0.2 | overflow best 0.1857 last 0.2549 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_host_n-1882430 | hd_host_n | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_w-1865316 | hd_host_w | 3_3_place_gp | 0.3 | overflow best 0.7165 last 0.7165 rows 9 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-1275314 | hd_lep0N_w | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-1315377 | hd_lep0N_w | 3_3_place_gp | 0.5 | overflow best 0.2626 last 0.2626 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-hd_spn-1252777 | hd_spn | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_spn-1777682 | hd_spn | 3_3_place_gp | 0.3 | overflow best 0.174 last 0.1741 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-hd_spn_end-1351553 | hd_spn_end | 3_5_place_dp | 0.5 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_spn_end-1831621 | hd_spn_end | 3_3_place_gp | 0.3 | overflow best 0.3056 last 0.3058 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-hd_spn_eshim_rx-1598389 | hd_spn_eshim_rx | 5_2_route | 0.4 | drt_violations best 394 last 394 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-hd_st_k5-1902337 | hd_st_k5 | 3_3_place_gp | 0.3 | overflow best 0.3075 last 0.3075 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-hd_st_n4-1679570 | hd_st_n4 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_st_n4-2002319 | hd_st_n4 | 3_3_place_gp | 0.2 | overflow best 0.4187 last 0.4237 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_st_str-1967906 | hd_st_str | 3_3_place_gp | 0.2 | overflow best 0.1477 last 0.1477 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_turn_b-1716811 | hd_turn_b | 5_2_route | 0.4 | drt_violations best 2851 last 2851 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1817631 | ot_s81sl_leaf__t14 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9019 last 0.9151 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2513752 | ot_s81sl_leaf__t37 | 5_2_route | 6.2 | drt_violations best 43357 last 43357 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-1026942 | ot_s81sl_leaf__t43 | 3_3_place_gp | 0.6 | overflow best 0.6294 last 0.6294 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2514503 | ot_s81sl_leaf__t56 | 5_2_route | 6.2 | drt_violations best 50611 last 50611 rows 1 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2514706 | ot_s81sl_leaf__t57 | 5_2_route | 6.2 | drt_violations best 39880 last 39880 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2803629 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 6.0 | last meaningful line 3.0 h ago (382/1392 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | gracious_sanderson | gracious_sanderson | s2close.queue | 0.7 | last meaningful line 0.3 h ago (41/41 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-3201823 | s2eco-dp_ot_s81sl_leaf__t34 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t40__cl86ea32b3-582213 | s2eco-dp_ot_s81sl_leaf__t40 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t18_24 | tiles_qc8r_tiles_t18_24 | drt | 2.0 | last meaningful line 0.1 h ago (1042/1042 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_5_place_dp | 26.0 | last meaningful line 3.3 h ago (86/86 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-4021739 | kv3_pc_v1 | 5_2_route | 3.2 | last meaningful line 0.2 h ago (289/290 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-2885082 | sle_su_c | 5_1_grt | 5.3 | last meaningful line 0.5 h ago (293/1300 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1859687-11638 | 1859687 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1891978-6987 | 1891978 | s2close.queue | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_pc_v3-1658851 | s2eco-dp_kv3_pc_v3 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-3620613 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 2.2 |  | NO-DATA: no log found |  |
| intel2 | so_1874511_pg_99697 | so_1874511_pg_99697 | pg_check | 0.3 | last meaningful line 0.1 h ago (32/32 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | so_2159486_short_a90a370d58 | so_2159486_short_a90a370d58 | scan | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | so_2566458_pg_35553 | so_2566458_pg_35553 | pg_check | 2.6 | last meaningful line 0.9 h ago (38/38 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1884861 | col_h9_r1__t1 | 5_2_route | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1895560 | col_h9_r1__t1 | abstract_exact | 12.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-295960 | col_h9_r1__t1 | 5_2_route | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-309067 | col_h9_r1__t1 | 5_2_route | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-312988 | col_h9_r1__t1 | 5_2_route | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-733321 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-745711 | col_h9_r1__t1 | 5_2_route | 5.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 5_2_route | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-1431234 | col_h9_r1__t1 | 5_2_route | 4.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1978212 | col_h9_r1__t1 | 5_2_route | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-967207 | col_h9_r1__t1 | abstract_exact | 13.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-192849 | col_h9_r2__t1 | 5_2_route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2516059 | col_h9_r1__t1 | 5_2_route | 3.0 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-2669974 | col_h9_r1__t1 | 5_2_route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2520064 | col_h9_r1__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3586857_ff_42686 | so_3586857_ff_42686 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3586857_tt_42686 | so_3586857_tt_42686 | s2close.queue | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | otc-1982958-28380 | 1982958 | 5_1_grt | 6.1 | last meaningful line 4.8 h ago (1530/2537 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3538886 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 14.4 | drt_violations best 94680 last 94680 rows 1 | before-window best 94680, window best 94680 | PROGRESS: drt_violations: active iteration at 56700 < best completed total 94680 (in-itera |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3351380 | slw_st_a_v2 | 5_2_route | 5.9 | drt_violations best 0 last 0 rows 7 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 37.9 | last meaningful line 9.5 h ago (15318/15318 lines) | PROGRESS: computing (0.98 cores), quiet 9.53 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 30.2 | last meaningful line 0.0 h ago (277/277 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 37.9 | last meaningful line 10.3 h ago (17821/17821 lines) | PROGRESS: computing (0.98 cores), quiet 10.28 h < 12 h: silence is not a stall while the C |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | generate_abstract | 15.0 | last meaningful line 0.6 h ago (27/27 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 4_1_cts | 5.8 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 3.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl5cc92dfe-49788 | cbn_q11 | 5_2_route | 5.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-66004 | sle_st_a_v2 | 5_2_route | 5.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-96082 | slw_hc2 | 5_2_route | 5.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_2_route | 5.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 33.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 32.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 9.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 5.5 |  | PAUSED: Docker reports the container paused |  |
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

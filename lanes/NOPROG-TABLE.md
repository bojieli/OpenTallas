# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 08:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'YOUNG': 127, 'NO-DATA': 20, 'KEEP': 36, 'PROGRESS': 17, 'PAUSED': 82}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 14.6 | last meaningful line 12.0 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-DSDV decides; never |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 32.4 | last meaningful line 15.9 h ago (12655/12655 lines) | NO-PROGRESS: no new non-iteration log line for 15.9 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3638894 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 8.8 | grt rounds 2 overflow 5:61120 -> 10:51964 | GRT-LABEL: DESIGN-FAIL: overflow 51964 at round 10 > 1000 |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-63306 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.2 | grt rounds 2 overflow 5:42103 -> 10:40048 | GRT-LABEL: DESIGN-FAIL: overflow 40048 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 4.2 | grt rounds 3 overflow 5:12428 -> 10:3250 -> 15:953 | GRT-LABEL: DESIGN-FAIL: overflow 3250 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-384482 | coll_core | abstract_exact | 8.3 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-1829996 | hd_lep0N | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (9728/9728 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2152840 | hd_lep0N | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-1875135 | kv3_hgi_v5 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3833100 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.3 | overflow best 0.3014 last 0.3841 rows 346 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3788648 | sle_ctl | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (151/151 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2189255 | sle_hc2 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2201768 | sle_st_a_v2 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (5861/5861 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2212148 | slw_st_a_v1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (6753/6753 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-2202305 | slw_su_c | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-1982958-28380 | 1982958 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (1409/1409 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-2008759-13729 | 2008759 | route | 0.6 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-2801778-28118 | 2801778 | short | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-2084229 | s2eco-dp_ot_s81sl_leaf__t54 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | so_480899_pg_12202 | so_480899_pg_12202 | pg_check | 4.1 | last meaningful line 2.2 h ago (1041/1041 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_21 | tiles_qc8r_tiles_t11_21 | drt | 0.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_33 | tiles_qc8r_tiles_t11_33 | drt | 0.9 | last meaningful line 0.1 h ago (644/644 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_37 | tiles_qc8r_tiles_t11_37 | drt | 1.5 | last meaningful line 0.0 h ago (961/961 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_18 | tiles_qc8r_tiles_t14_18 | drt | 0.3 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 0.2 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 1.3 | last meaningful line 0.1 h ago (780/780 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_7 | tiles_qc8r_tiles_t14_7 | drt | 0.6 | last meaningful line 0.0 h ago (652/652 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_0 | tiles_qc8r_tiles_t15_0 | drt | 0.5 | last meaningful line 0.0 h ago (653/653 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_3 | tiles_qc8r_tiles_t15_3 | drt | 0.3 | last meaningful line 0.0 h ago (337/337 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_41 | tiles_qc8r_tiles_t15_41 | drt | 0.0 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-3696911 | cbf_q01_s2 | 5_2_route | 5.2 | drt_violations best 54556 last 54556 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-3031461 | slw_sc_v1 | stage1 | 11.1 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3031691 | slw_sc_v1 | abstract_exact | 11.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v3-3032776 | slw_sc_v3 | generate_abstract | 11.1 | last meaningful line 0.2 h ago (51/51 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-187404-17921 | 187404 | s2close.queue14 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-223978-14367 | 223978 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-232112-18707 | 232112 | s2close.queue14 | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-232115-7358 | 232115 | s2close.queue14 | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-66793-30340 | 66793 | trim | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_spn_wshim_rx-26554 | s2eco-dp_hd_spn_wshim_rx | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_st_n3_turn-47050 | s2eco-dp_hd_st_n3_turn | s2close.queue14 | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-1440168 | s2eco-dp_ot_s81sl_leaf__t30 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v2__cl7b3062fa-1879081 | s2eco-dp_sle_stm_v2 | s2close.queue | 2.8 | last meaningful line 2.8 h ago (7/7 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | so_166137_short_d756502a5b | so_166137_short_d756502a5b | abstract_exact | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | so_3975957_short_0191423414 | so_3975957_short_0191423414 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_4093090_pg_73662 | so_4093090_pg_73662 | generate_abstract | 0.1 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t14_27 | tiles_chain3_tiles_t14_27 | drt | 1.0 | last meaningful line 0.0 h ago (1142/1142 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t11_9 | tiles_qc8r_tiles_t11_9 | drt | 0.1 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_11 | tiles_qc8r_tiles_t12_11 | drt | 0.2 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_25 | tiles_qc8r_tiles_t12_25 | drt | 0.5 | last meaningful line 0.0 h ago (587/587 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_3 | tiles_qc8r_tiles_t12_3 | drt | 0.7 | last meaningful line 0.0 h ago (968/968 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_34 | tiles_qc8r_tiles_t12_34 | drt | 0.4 | last meaningful line 0.1 h ago (641/641 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_35 | tiles_qc8r_tiles_t12_35 | drt | 0.4 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_39 | tiles_qc8r_tiles_t12_39 | drt | 0.7 | last meaningful line 0.0 h ago (726/726 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_40 | tiles_qc8r_tiles_t12_40 | drt | 0.7 | last meaningful line 0.0 h ago (850/850 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_6 | tiles_qc8r_tiles_t12_6 | drt | 0.5 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t13_13 | tiles_qc8r_tiles_t13_13 | drt | 0.7 | last meaningful line 0.0 h ago (981/981 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_13 | tiles_qc8r_tiles_t15_13 | drt | 0.5 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_14 | tiles_qc8r_tiles_t15_14 | drt | 0.5 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_15 | tiles_qc8r_tiles_t15_15 | drt | 0.5 | last meaningful line 0.0 h ago (600/600 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_39 | tiles_qc8r_tiles_t15_39 | drt | 0.0 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 5_2_route | 18.6 | last meaningful line 1.0 h ago (365/366 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-1105966-9870 | 1105966 | route | 0.7 | last meaningful line 0.1 h ago (315/315 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-997415 | s2eco-dp_kv3_hgi_v4 | - | 10.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1930832_short_18cc192ff6 | so_1930832_short_18cc192ff6 | STAGE1_ADVISORY | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t14_25 | tiles_chain3_tiles_t14_25 | drt | 1.7 | last meaningful line 0.0 h ago (1121/1121 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t20_22 | tiles_chain3_tiles_t20_22 | drt | 0.2 | last meaningful line 0.0 h ago (676/676 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t12_10 | tiles_qc8r_tiles_t12_10 | drt | 0.3 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 2.0 | last meaningful line 0.2 h ago (1019/1019 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_34 | tiles_qc8r_tiles_t14_34 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_6 | tiles_qc8r_tiles_t14_6 | drt | 0.5 | last meaningful line 0.0 h ago (584/584 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_16 | tiles_qc8r_tiles_t15_16 | drt | 0.4 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_17 | tiles_qc8r_tiles_t15_17 | drt | 0.4 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_2 | tiles_qc8r_tiles_t15_2 | drt | 0.4 | last meaningful line 0.0 h ago (583/583 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-683515 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 3.1 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2049471 | slw_su_c | 3_3_place_gp | 2.6 | overflow best 0.098 last 0.098 rows 48 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-2196248-28391 | 2196248 | route | 0.6 | last meaningful line 0.0 h ago (289/289 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2209417-3443 | 2209417 | route | 0.6 | last meaningful line 0.1 h ago (356/356 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2246960-5868 | 2246960 | route | 0.6 | last meaningful line 0.1 h ago (199/199 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2292569-27721 | 2292569 | route | 0.6 | last meaningful line 0.1 h ago (326/326 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_1931737_pg_56424 | so_1931737_pg_56424 | pg_check | 0.1 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t10_17 | tiles_chain3_tiles_t10_17 | drt | 0.1 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t13_26 | tiles_chain3_tiles_t13_26 | drt | 3.5 | last meaningful line 0.0 h ago (765/765 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t20_20 | tiles_chain3_tiles_t20_20 | drt | 0.1 | last meaningful line 0.1 h ago (402/402 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t21_15 | tiles_chain3_tiles_t21_15 | drt | 0.1 | last meaningful line 0.0 h ago (555/555 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t21_21 | tiles_chain3_tiles_t21_21 | drt | 0.1 | last meaningful line 0.0 h ago (543/543 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t21_22 | tiles_chain3_tiles_t21_22 | drt | 0.1 | last meaningful line 0.0 h ago (608/608 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t21_8 | tiles_chain3_tiles_t21_8 | drt | 0.1 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t22_11 | tiles_chain3_tiles_t22_11 | drt | 0.1 | last meaningful line 0.0 h ago (462/462 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t22_21 | tiles_chain3_tiles_t22_21 | drt | 0.1 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_30 | tiles_qc8r_tiles_t11_30 | drt | 1.2 | last meaningful line 0.0 h ago (716/716 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_34 | tiles_qc8r_tiles_t11_34 | drt | 1.8 | last meaningful line 0.1 h ago (1038/1038 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_8 | tiles_qc8r_tiles_t11_8 | drt | 1.4 | last meaningful line 0.1 h ago (717/717 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_21 | tiles_qc8r_tiles_t12_21 | drt | 0.7 | last meaningful line 0.0 h ago (530/530 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 0.7 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_38 | tiles_qc8r_tiles_t12_38 | drt | 0.7 | last meaningful line 0.1 h ago (710/710 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t13_16 | tiles_qc8r_tiles_t13_16 | drt | 0.7 | last meaningful line 0.0 h ago (592/592 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t13_27 | tiles_qc8r_tiles_t13_27 | drt | 0.7 | last meaningful line 0.0 h ago (775/775 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t13_29 | tiles_qc8r_tiles_t13_29 | drt | 0.7 | last meaningful line 0.0 h ago (776/776 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t13_35 | tiles_qc8r_tiles_t13_35 | drt | 0.7 | last meaningful line 0.0 h ago (835/835 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_23 | tiles_qc8r_tiles_t14_23 | drt | 1.6 | last meaningful line 0.0 h ago (834/834 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_29 | tiles_qc8r_tiles_t14_29 | drt | 0.7 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_3 | tiles_qc8r_tiles_t14_3 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_35 | tiles_qc8r_tiles_t14_35 | drt | 0.7 | last meaningful line 0.0 h ago (647/647 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_1 | tiles_qc8r_tiles_t15_1 | drt | 0.5 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_20 | tiles_qc8r_tiles_t15_20 | drt | 0.3 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2513752 | ot_s81sl_leaf__t37 | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (317/321 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2514503 | ot_s81sl_leaf__t56 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (311/325 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2803629 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2703834_ff_1600 | so_2703834_ff_1600 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_2703834_tt_1600 | so_2703834_tt_1600 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_2957758_short_b82fabb6a3 | so_2957758_short_b82fabb6a3 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chain3_tiles_t14_26 | tiles_chain3_tiles_t14_26 | drt | 0.9 | last meaningful line 0.0 h ago (744/744 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t22_24 | tiles_chain3_tiles_t22_24 | drt | 0.0 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t22_8 | tiles_chain3_tiles_t22_8 | drt | 0.0 | last meaningful line -0.0 h ago (465/465 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t10_6 | tiles_qc8r_tiles_t10_6 | drt | 1.9 | last meaningful line 0.1 h ago (964/964 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_10 | tiles_qc8r_tiles_t11_10 | drt | 0.8 | last meaningful line 0.0 h ago (827/827 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t11_32 | tiles_qc8r_tiles_t11_32 | drt | 0.6 | last meaningful line 0.0 h ago (779/779 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_17 | tiles_qc8r_tiles_t12_17 | drt | 0.2 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_19 | tiles_qc8r_tiles_t12_19 | drt | 0.8 | last meaningful line 0.0 h ago (920/920 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_22 | tiles_qc8r_tiles_t12_22 | drt | 0.6 | last meaningful line 0.0 h ago (574/574 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t12_4 | tiles_qc8r_tiles_t12_4 | drt | 0.6 | last meaningful line 0.0 h ago (716/716 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t13_34 | tiles_qc8r_tiles_t13_34 | drt | 0.6 | last meaningful line 0.0 h ago (698/698 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_2 | tiles_qc8r_tiles_t14_2 | drt | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 1.4 | last meaningful line 0.0 h ago (766/766 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_36 | tiles_qc8r_tiles_t14_36 | drt | 0.6 | last meaningful line 0.0 h ago (845/845 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_37 | tiles_qc8r_tiles_t14_37 | drt | 0.6 | last meaningful line 0.0 h ago (886/886 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_38 | tiles_qc8r_tiles_t14_38 | drt | 0.6 | last meaningful line 0.0 h ago (708/708 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_4 | tiles_qc8r_tiles_t14_4 | drt | 0.6 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | acl-3249002 | acl | s2close.queue | 1.9 | last meaningful line 1.8 h ago (20/20 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | 5_2_route | 9.5 | drt_violations best 101576 last 101576 rows 1 | YOUNG: evidence 7.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-1130431 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-1521519 | dsdv_slice_lepw_mus_C__t1 | 1_1_yosys_canonicalize | 0.5 | last meaningful line 0.0 h ago (178/178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-3542529 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 6.8 | last meaningful line 0.2 h ago (222/222 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_4_place_resized | 20.5 | last meaningful line 2.5 h ago (472/472 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 1_2_yosys | 0.3 | last meaningful line 0.2 h ago (354/354 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | kvarea-coretx-ev | kvarea-coretx-ev | ev.outer | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1377864-23997 | 1377864 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | otc-1526743-23610 | 1526743 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v3-2791390 | s2eco-dp_kv3_pc_v3 | - | 9.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2017027 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 5.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-692805 | s2eco-dp_serdes__t16 | - | 9.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-412023 | s2eco-dp_serdes__t2 | - | 6.6 |  | NO-DATA: no log found |  |
| intel2 | so_2159486_ff_85729 | so_2159486_ff_85729 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2159486_tt_85729 | so_2159486_tt_85729 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_2_route | 17.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_2_route | 18.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2663848_ff_27422 | so_2663848_ff_27422 | signoff_stage2_20261209_160649 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2663848_tt_27422 | so_2663848_tt_27422 | signoff_stage2_20261209_160649 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 5_2_route | 16.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 5_2_route | 11.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 39.0 | last meaningful line 8.0 h ago (1418/2428 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc14 | kvarea-coretx-r4 | kvarea-coretx-r4 | eq | 6.9 | last meaningful line 0.1 h ago (84129/84129 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 4_1_cts | 13.6 | last meaningful line 0.3 h ago (16108/16108 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 14.6 | drt_violations best 5634 last 5634 rows 3 | before-window best 74293, window best 5634 | PROGRESS: drt_violations improved 92.4 % in window |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3096395 | qfd_qc_su_lane_w_l0_we96f11 | 5_1_grt | 7.3 | repair_TNS best 0 last 0 rows 157 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3095979 | qfd_qc_su_lane_w_l1_w0e61bf | 5_1_grt | 7.3 | repair_TNS best 0 last 0 rows 154 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3096103 | qfd_qc_su_lane_w_l2_w3e1dda | 5_1_grt | 7.3 | repair_TNS best 0 last 0 rows 183 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3096853 | qfd_qc_su_lane_w_l3_w3a64f4 | 5_1_grt | 7.3 | repair_TNS best 0 last 0 rows 8 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1015401 | cbn_q11 | 5_2_route | 7.2 | drt_violations best 4583 last 4583 rows 3 | before-window best 63519, window best 4583 | PROGRESS: drt_violations improved 92.8 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 32.4 | last meaningful line 4.0 h ago (15318/15318 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 32.4 | last meaningful line 4.8 h ago (15009/15009 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 32.4 | last meaningful line 4.8 h ago (17821/17821 lines) | PROGRESS: log still growing |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 5_1_grt | 11.7 | repair_TNS best 0 last 0 rows 78 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 5_1_grt | 11.7 | repair_TNS best 0 last 0 rows 84 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 5_1_grt | 11.7 | repair_TNS best 0 last 0 rows 146 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 5_1_grt | 11.7 | repair_TNS best 0 last 0 rows 105 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 5_2_route | 14.5 | drt_violations best 3830 last 3830 rows 3 | before-window best 58858, window best 3830 | PROGRESS: drt_violations improved 93.5 % in window |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-2197603 | cbn_q01 | 4_1_cts | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-1580846 | cbx_q10 | 3_5_place_dp | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-2198415 | cbx_q10 | 4_1_cts | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-899399 | coll_ft | 5_2_route | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-2615462 | kv3_hgi_v5 | 5_2_route | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2179554 | sle_st_a_v2 | 4_1_cts | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | s81disp-tap-t54-drt-1770664 | s81disp-tap-t54-drt | - | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 25.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-2369893 | cbn_q01 | 3_5_place_dp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q11__cl5cc92dfe-49788 | cbn_q11 | 5_1_grt | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_2_route | 11.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1616505 | col_h9_r1__t1 | 5_2_route | 7.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1884861 | col_h9_r1__t1 | 5_2_route | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1895560 | col_h9_r1__t1 | 5_2_route | 7.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-967207 | col_h9_r1__t1 | 5_2_route | 8.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1200643 | col_h9_r1__t1 | 5_2_route | 8.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1410399 | col_h9_r1__t1 | 5_2_route | 7.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 33.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3650630 | sle_hc0 | 4_1_cts | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-66004 | sle_st_a_v2 | 5_1_grt | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-96082 | slw_hc2 | 4_1_cts | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_1_grt | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1390637 | dsdv_slice_lepe_mu_C__t1 | 1_1_yosys_canonicalize | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3364943 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3367497 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3874750 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 6.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-3184221 | kv3_hgi_v1 | 5_2_route | 9.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl42bc8b12-1580726 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 27.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 27.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-1043052 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3538886 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 8.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1099474-747 | 1099474 | route | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1103793-9291 | 1103793 | route | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1107204-17617 | 1107204 | route | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1329516-22003 | 1329516 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1338472-19774 | 1338472 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1851649-9896 | 1851649 | 5_2_route | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1872230 | s81disp-tap-t23-drt | - | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t4-drt-492892 | s81disp-tap-t4-drt | - | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t50-drt-492538 | s81disp-tap-t50-drt | - | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-143930 | cbn_q00 | 3_4_place_resized | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-coll_core-377664 | coll_core | 5_2_route | 8.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-2540849 | kv3_hub_Wi | 2_1_floorplan | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-3984102 | kv3_pv_v12e | 2_1_floorplan | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t8-2268961 | ot_s81sl_leaf__t8 | 3_3_place_gp | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 5_1_grt | 15.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-3168876 | slw_st_a_v1 | 4_1_cts | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3186197 | slw_st_a_v1 | 4_1_cts | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3351380 | slw_st_a_v2 | 4_1_cts | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 24.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-756765 | s2eco-dp_kv3_io_cor_v1 | - | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3004702 | s2eco-dp_ot_s81sl_leaf__t58 | - | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3487862 | s2eco-dp_sle_fe_v2 | - | 6.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 14.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1174308 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2294961 | ot_s81sl_leaf__t37 | 3_3_place_gp | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2514706 | ot_s81sl_leaf__t57 | 5_1_grt | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2818532 | ot_s81sl_leaf__t57 | 2_4_floorplan_pdn | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 29.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 24.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2600102-30263 | 2600102 | route | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2610403-1019 | 2610403 | route | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 12.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 14.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t10-drt-1004918 | s81disp-tap-t10-drt | - | 6.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 14.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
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

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-09 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'YOUNG': 127, 'NO-DATA': 21, 'KEEP': 37, 'PROGRESS': 15, 'PAUSED': 84}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 15.1 | last meaningful line 12.5 h ago (59/59 lines) | NO-PROGRESS: no new non-iteration log line for 12.5 h | REPORT-ONLY: lane-own kit (S81-DSDV decides; never |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 32.9 | last meaningful line 16.4 h ago (12655/12655 lines) | NO-PROGRESS: no new non-iteration log line for 16.4 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-3638894 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 9.3 | grt rounds 2 overflow 5:61120 -> 10:51964 | GRT-LABEL: DESIGN-FAIL: overflow 51964 at round 10 > 1000 |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-63306 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 11.7 | grt rounds 2 overflow 5:42103 -> 10:40048 | GRT-LABEL: DESIGN-FAIL: overflow 40048 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 4.7 | grt rounds 3 overflow 5:12428 -> 10:3250 -> 15:953 | GRT-LABEL: DESIGN-FAIL: overflow 3250 at round 10 > 1000 |  |
| epyc10 | dpkit-cbn_q01__clab6e67f2-3305772 | cbn_q01 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-coll_core-384482 | coll_core | abstract_exact | 8.8 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-coll_ft__cla4a25d77-899399 | coll_ft | s2close.queue | 1.9 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-hd_lep0N-1829996 | hd_lep0N | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (9906/9906 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2152840 | hd_lep0N | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-1875135 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (6271/6271 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-2615462 | kv3_hgi_v5 | 5_2_route | 3.6 | last meaningful line 0.2 h ago (372/373 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3833100 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.8 | overflow best 0.2975 last 0.3214 rows 438 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3315838 | sle_ctl | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2189255 | sle_hc2 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2201768 | sle_st_a_v2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6044/6044 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2212148 | slw_st_a_v1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (6852/6852 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_c__cl92142dac-2202305 | slw_su_c | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-1982958-28380 | 1982958 | 5_1_grt | 1.1 | last meaningful line 0.2 h ago (1412/1412 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2008759-13729 | 2008759 | route | 1.1 | last meaningful line 0.1 h ago (422/422 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-2084229 | s2eco-dp_ot_s81sl_leaf__t54 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | so_480899_pg_12202 | so_480899_pg_12202 | pg_check | 4.6 | last meaningful line 2.7 h ago (1041/1041 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_21 | tiles_qc8r_tiles_t11_21 | drt | 0.7 | last meaningful line 0.1 h ago (704/704 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t11_33 | tiles_qc8r_tiles_t11_33 | drt | 1.4 | last meaningful line 0.1 h ago (770/770 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_21 | tiles_qc8r_tiles_t14_21 | drt | 0.7 | last meaningful line 0.1 h ago (708/708 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_24 | tiles_qc8r_tiles_t14_24 | drt | 1.8 | last meaningful line 0.0 h ago (841/841 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_7 | tiles_qc8r_tiles_t14_7 | drt | 1.1 | last meaningful line 0.0 h ago (1030/1030 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t14_8 | tiles_qc8r_tiles_t14_8 | drt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_0 | tiles_qc8r_tiles_t15_0 | drt | 1.0 | last meaningful line 0.0 h ago (1071/1071 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_4 | tiles_qc8r_tiles_t15_4 | drt | 0.4 | last meaningful line 0.0 h ago (526/526 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_41 | tiles_qc8r_tiles_t15_41 | drt | 0.5 | last meaningful line 0.0 h ago (724/724 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t15_42 | tiles_qc8r_tiles_t15_42 | drt | 0.4 | last meaningful line 0.0 h ago (809/809 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-3696911 | cbf_q01_s2 | 5_2_route | 5.7 | drt_violations best 54556 last 54556 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-3031461 | slw_sc_v1 | abstract_exact | 11.6 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3031691 | slw_sc_v1 | abstract_exact | 11.6 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v3-3032776 | slw_sc_v3 | abstract_exact | 11.6 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-187404-17921 | 187404 | s2close.queue14 | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-414491-15350 | 414491 | s2close.queue14 | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-689142-11988 | 689142 | trim | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-315716 | s2eco-dp_hd_lep0N_w | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_hd_st_n3_turn-47050 | s2eco-dp_hd_st_n3_turn | s2close.queue14 | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-1440168 | s2eco-dp_ot_s81sl_leaf__t30 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v2__cl7b3062fa-1879081 | s2eco-dp_sle_stm_v2 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (7/7 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | so_636296_short_b91de604e8 | so_636296_short_b91de604e8 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_636368_short_1696dd57a1 | so_636368_short_1696dd57a1 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_t14_27 | tiles_chain3_tiles_t14_27 | drt | 1.5 | last meaningful line 0.1 h ago (1158/1158 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_11 | tiles_qc8r_tiles_t12_11 | drt | 0.7 | last meaningful line 0.0 h ago (898/898 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_25 | tiles_qc8r_tiles_t12_25 | drt | 1.0 | last meaningful line 0.0 h ago (906/906 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_34 | tiles_qc8r_tiles_t12_34 | drt | 0.9 | last meaningful line 0.0 h ago (839/839 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_35 | tiles_qc8r_tiles_t12_35 | drt | 0.9 | last meaningful line 0.0 h ago (830/830 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t12_6 | tiles_qc8r_tiles_t12_6 | drt | 1.0 | last meaningful line 0.0 h ago (950/950 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_12 | tiles_qc8r_tiles_t15_12 | drt | 0.2 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_13 | tiles_qc8r_tiles_t15_13 | drt | 1.0 | last meaningful line 0.0 h ago (921/921 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_15 | tiles_qc8r_tiles_t15_15 | drt | 1.0 | last meaningful line 0.0 h ago (864/864 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_38 | tiles_qc8r_tiles_t15_38 | drt | 0.5 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t15_39 | tiles_qc8r_tiles_t15_39 | drt | 0.2 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_0 | tiles_qc8r_tiles_t16_0 | drt | 0.4 | last meaningful line 0.0 h ago (594/594 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_23 | tiles_qc8r_tiles_t16_23 | drt | 0.2 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_24 | tiles_qc8r_tiles_t16_24 | drt | 0.2 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t16_34 | tiles_qc8r_tiles_t16_34 | drt | 0.0 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 5_2_route | 19.1 | last meaningful line 0.3 h ago (369/370 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | otc-1103793-9291 | 1103793 | route | 1.2 | last meaningful line 0.0 h ago (358/358 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1105966-9870 | 1105966 | route | 1.2 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_hgi_v4-997415 | s2eco-dp_kv3_hgi_v4 | - | 10.6 |  | NO-DATA: no log found |  |
| epyc7 | so_1930832_short_18cc192ff6 | so_1930832_short_18cc192ff6 | s2close.queue | 0.6 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_chain3_tiles_t14_25 | tiles_chain3_tiles_t14_25 | drt | 2.2 | last meaningful line 0.0 h ago (1299/1299 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t11_12 | tiles_qc8r_tiles_t11_12 | drt | 0.6 | last meaningful line 0.0 h ago (573/573 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_17 | tiles_qc8r_tiles_t14_17 | drt | 0.5 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_34 | tiles_qc8r_tiles_t14_34 | drt | 0.6 | last meaningful line 0.0 h ago (776/776 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_40 | tiles_qc8r_tiles_t14_40 | drt | 0.0 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t14_6 | tiles_qc8r_tiles_t14_6 | drt | 1.0 | last meaningful line 0.0 h ago (1041/1041 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_16 | tiles_qc8r_tiles_t15_16 | drt | 0.9 | last meaningful line 0.0 h ago (787/787 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_17 | tiles_qc8r_tiles_t15_17 | drt | 0.9 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t15_19 | tiles_qc8r_tiles_t15_19 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q11__cl49ae4555-1015401 | cbn_q11 | 6_report | 7.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2049471 | slw_su_c | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-105560-24786 | 105560 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-105564-5650 | 105564 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chain3_tiles_t13_26 | tiles_chain3_tiles_t13_26 | drt | 4.0 | last meaningful line 0.0 h ago (824/824 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t23_7 | tiles_chain3_tiles_t23_7 | drt | 0.3 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t26_14 | tiles_chain3_tiles_t26_14 | drt | 0.2 | last meaningful line 0.0 h ago (721/721 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t26_16 | tiles_chain3_tiles_t26_16 | drt | 0.2 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t26_21 | tiles_chain3_tiles_t26_21 | drt | 0.1 | last meaningful line 0.0 h ago (640/640 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t26_4 | tiles_chain3_tiles_t26_4 | drt | 0.1 | last meaningful line 0.0 h ago (451/451 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t26_6 | tiles_chain3_tiles_t26_6 | drt | 0.1 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t27_11 | tiles_chain3_tiles_t27_11 | drt | 0.1 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chain3_tiles_t5_5 | tiles_chain3_tiles_t5_5 | drt | 0.1 | last meaningful line 0.0 h ago (640/640 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_30 | tiles_qc8r_tiles_t11_30 | drt | 1.7 | last meaningful line 0.1 h ago (852/852 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_34 | tiles_qc8r_tiles_t11_34 | drt | 0.3 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t11_8 | tiles_qc8r_tiles_t11_8 | drt | 1.9 | last meaningful line 0.1 h ago (723/723 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_21 | tiles_qc8r_tiles_t12_21 | drt | 1.2 | last meaningful line 0.0 h ago (731/731 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_24 | tiles_qc8r_tiles_t12_24 | drt | 1.2 | last meaningful line 0.0 h ago (910/910 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t12_38 | tiles_qc8r_tiles_t12_38 | drt | 1.2 | last meaningful line 0.0 h ago (1027/1027 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t13_16 | tiles_qc8r_tiles_t13_16 | drt | 1.2 | last meaningful line 0.0 h ago (724/724 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_29 | tiles_qc8r_tiles_t14_29 | drt | 1.2 | last meaningful line 0.0 h ago (850/850 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_3 | tiles_qc8r_tiles_t14_3 | drt | 0.6 | last meaningful line 0.0 h ago (756/756 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t14_35 | tiles_qc8r_tiles_t14_35 | drt | 1.2 | last meaningful line 0.0 h ago (903/903 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_1 | tiles_qc8r_tiles_t15_1 | drt | 1.0 | last meaningful line 0.0 h ago (977/977 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_20 | tiles_qc8r_tiles_t15_20 | drt | 0.8 | last meaningful line 0.0 h ago (518/518 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_24 | tiles_qc8r_tiles_t15_24 | drt | 0.3 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_36 | tiles_qc8r_tiles_t15_36 | drt | 0.6 | last meaningful line 0.0 h ago (459/459 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_40 | tiles_qc8r_tiles_t15_40 | drt | 0.5 | last meaningful line 0.0 h ago (453/453 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t15_8 | tiles_qc8r_tiles_t15_8 | drt | 0.1 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t16_1 | tiles_qc8r_tiles_t16_1 | drt | 0.3 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t16_3 | tiles_qc8r_tiles_t16_3 | drt | 0.1 | last meaningful line -0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3678037 | ot_s81sl_leaf__t14 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9033 last 0.9248 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2513752 | ot_s81sl_leaf__t37 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (317/1330 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-3618972 | ot_s81sl_leaf__t41 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3528 last 0.3528 rows 35 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-3618699 | ot_s81sl_leaf__t43 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.75 last 0.75 rows 25 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2514503 | ot_s81sl_leaf__t56 | 5_2_route | 1.2 | last meaningful line 0.0 h ago (174/174 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3466545 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.4914 last 0.4914 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2803629 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.0 | overflow best 0.5894 last 0.5894 rows 29 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | otc-3884503-2332 | 3884503 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2703834_ff_1600 | so_2703834_ff_1600 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2703834_tt_1600 | so_2703834_tt_1600 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chain3_tiles_t14_26 | tiles_chain3_tiles_t14_26 | drt | 1.4 | last meaningful line 0.0 h ago (877/877 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | tiles_chain3_tiles_t27_22 | tiles_chain3_tiles_t27_22 | drt | 0.0 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_2 | tiles_qc8r_tiles_t14_2 | drt | 0.6 | last meaningful line 0.1 h ago (703/703 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_25 | tiles_qc8r_tiles_t14_25 | drt | 1.9 | last meaningful line 0.1 h ago (952/952 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_31 | tiles_qc8r_tiles_t14_31 | drt | 0.4 | last meaningful line 0.0 h ago (640/640 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_32 | tiles_qc8r_tiles_t14_32 | drt | 0.3 | last meaningful line 0.0 h ago (617/617 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_33 | tiles_qc8r_tiles_t14_33 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_38 | tiles_qc8r_tiles_t14_38 | drt | 1.1 | last meaningful line 0.0 h ago (982/982 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t14_4 | tiles_qc8r_tiles_t14_4 | drt | 1.1 | last meaningful line 0.0 h ago (924/924 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_18 | tiles_qc8r_tiles_t15_18 | drt | 0.3 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_23 | tiles_qc8r_tiles_t15_23 | drt | 0.1 | last meaningful line 0.0 h ago (241/241 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_34 | tiles_qc8r_tiles_t15_34 | drt | 0.3 | last meaningful line 0.0 h ago (319/319 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_37 | tiles_qc8r_tiles_t15_37 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t15_6 | tiles_qc8r_tiles_t15_6 | drt | 0.4 | last meaningful line 0.0 h ago (457/457 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_2 | tiles_qc8r_tiles_t16_2 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t16_36 | tiles_qc8r_tiles_t16_36 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | acl-3249002 | acl | s2close.queue | 2.4 | last meaningful line 2.3 h ago (20/20 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-1130431 | dsdv_slice_lepw_mus_C__t1 | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-1521519 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 1.0 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-3542529 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 7.3 | last meaningful line 0.3 h ago (342/343 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_4_place_resized | 21.0 | last meaningful line 3.0 h ago (472/472 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 6_report | 15.0 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_su_c-2885082 | sle_su_c | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | kvarea-coretx-ev | kvarea-coretx-ev | ev.outer | 1.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-1526743-23610 | 1526743 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_pc_v3-2791390 | s2eco-dp_kv3_pc_v3 | - | 9.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_kv_leaf__t3-2017027 | s2eco-dp_ot_s81sl_kv_leaf__t3 | - | 6.0 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t16-692805 | s2eco-dp_serdes__t16 | - | 10.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_serdes__t2-412023 | s2eco-dp_serdes__t2 | - | 7.1 |  | NO-DATA: no log found |  |
| intel2 | so_2159486_ff_85729 | so_2159486_ff_85729 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_2159486_tt_85729 | so_2159486_tt_85729 | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 6_report | 18.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | abstract_exact | 18.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_3288670_short_1ae3ac6465 | so_3288670_short_1ae3ac6465 | abstract_exact | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | 5_2_route | 11.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-295960 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-655093 | col_h9_r1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 5_2_route | 17.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 5_2_route | 11.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | kvarea-coretx-r4 | kvarea-coretx-r4 | eq | 7.4 | last meaningful line 0.1 h ago (84346/84346 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 4_1_cts | 14.1 | last meaningful line 0.2 h ago (16136/16136 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 15.1 | drt_violations best 1 last 1 rows 15 | before-window best 74293, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3096395 | qfd_qc_su_lane_w_l0_we96f11 | 5_1_grt | 7.8 | repair_TNS best 0 last 0 rows 249 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3095979 | qfd_qc_su_lane_w_l1_w0e61bf | 5_1_grt | 7.8 | repair_TNS best 0 last 0 rows 244 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3096103 | qfd_qc_su_lane_w_l2_w3e1dda | 5_1_grt | 7.8 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3096853 | qfd_qc_su_lane_w_l3_w3a64f4 | 5_1_grt | 7.8 | repair_TNS best 0 last 0 rows 90 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 32.9 | last meaningful line 4.5 h ago (15318/15318 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 32.9 | last meaningful line 5.3 h ago (15009/15009 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 32.9 | last meaningful line 5.3 h ago (17821/17821 lines) | PROGRESS: log still growing |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 5_1_grt | 12.2 | repair_TNS best 0 last 0 rows 132 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 5_1_grt | 12.2 | repair_TNS best 0 last 0 rows 141 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 5_1_grt | 12.2 | repair_TNS best 0 last 0 rows 200 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 5_1_grt | 12.2 | repair_TNS best 0 last 0 rows 162 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-cbf_q00_s2-915763 | cbf_q00_s2 | 5_2_route | 10.0 | drt_violations best 101576 last 101576 rows 1 | before-window best 101576, window best 101576 | PROGRESS: drt_violations: active iteration at 77051 < best completed total 101576 (in-iter |  |
| epyc10 | dpkit-cbn_q01__cldd6ea846-2197603 | cbn_q01 | 4_1_cts | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-cbx_q10__cl89936551_h-2198415 | cbx_q10 | 4_1_cts | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-2179554 | sle_st_a_v2 | 4_1_cts | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | s81disp-tap-t54-drt-1770664 | s81disp-tap-t54-drt | - | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 26.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-2369893 | cbn_q01 | 3_5_place_dp | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbn_q11__cl5cc92dfe-49788 | cbn_q11 | 5_1_grt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_2_route | 11.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-1616505 | col_h9_r1__t1 | 5_2_route | 7.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1884861 | col_h9_r1__t1 | 5_2_route | 7.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-1895560 | col_h9_r1__t1 | 5_2_route | 7.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-309067 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-312988 | col_h9_r1__t1 | 2_1_floorplan | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-967207 | col_h9_r1__t1 | 5_2_route | 8.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1200643 | col_h9_r1__t1 | 5_2_route | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1410399 | col_h9_r1__t1 | 5_3_fillcell | 8.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 34.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-hd_st_n3_transit-366161 | hd_st_n3_transit | 3_3_place_gp | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3650630 | sle_hc0 | 5_1_grt | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-66004 | sle_st_a_v2 | 5_1_grt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-96082 | slw_hc2 | 4_1_cts | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_1_grt | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_spn_wshim_rx-26554 | s2eco-dp_hd_spn_wshim_rx | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1390637 | dsdv_slice_lepe_mu_C__t1 | 2_4_floorplan_pdn | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3364943 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3367497 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-3874750 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 7.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-3184221 | kv3_hgi_v1 | 5_2_route | 9.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl42bc8b12-1580726 | kv3_hgi_v1 | 3_3_place_gp | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 28.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 27.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-1043052 | svc_hi_dsdv_svc_rs__t2 | 3_3_place_gp | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3538886 | svc_hi_dsdv_svc_rs__t2_att | 5_2_route | 9.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1107204-17617 | 1107204 | route | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1851649-9896 | 1851649 | 5_2_route | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1872230 | s81disp-tap-t23-drt | - | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t4-drt-492892 | s81disp-tap-t4-drt | - | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t50-drt-492538 | s81disp-tap-t50-drt | - | 6.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-143930 | cbn_q00 | 3_5_place_dp | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-coll_core-377664 | coll_core | 5_2_route | 8.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-683515 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hub_Wi-2540849 | kv3_hub_Wi | 2_1_floorplan | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pv_v12e-3984102 | kv3_pv_v12e | 2_3_floorplan_tapcell | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t8-2268961 | ot_s81sl_leaf__t8 | 3_3_place_gp | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 5_1_grt | 16.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-3168876 | slw_st_a_v1 | 4_1_cts | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-3186197 | slw_st_a_v1 | 4_1_cts | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3351380 | slw_st_a_v2 | 4_1_cts | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2196248-28391 | 2196248 | route | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2209417-3443 | 2209417 | route | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 25.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2246960-5868 | 2246960 | route | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2292569-27721 | 2292569 | route | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-756765 | s2eco-dp_kv3_io_cor_v1 | - | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3004702 | s2eco-dp_ot_s81sl_leaf__t58 | - | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3487862 | s2eco-dp_sle_fe_v2 | - | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 14.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-1174308 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2294961 | ot_s81sl_leaf__t37 | 3_3_place_gp | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2514706 | ot_s81sl_leaf__t57 | 5_1_grt | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2818532 | ot_s81sl_leaf__t57 | 3_3_place_gp | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 29.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 25.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2600102-30263 | 2600102 | route | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2610403-1019 | 2610403 | route | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 12.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t10-drt-1004918 | s81disp-tap-t10-drt | - | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 14.7 |  | PAUSED: Docker reports the container paused |  |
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

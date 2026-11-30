# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 5, 'YOUNG': 175, 'NO-DATA': 13, 'KEEP': 12, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:79887 -> 10:67629 | GRT-LABEL: DESIGN-FAIL: overflow 67629 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:2259 -> 10:1976 | GRT-LABEL: DESIGN-FAIL: overflow 1976 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1718031 | ot_s81sl_leaf__t52 | 5_1_grt | 1.7 | grt rounds 3 overflow 5:89227 -> 10:38830 -> 15:30922 | GRT-LABEL: DESIGN-FAIL: overflow 38830 at round 10 > 1000 |  |
| epyc2 | dpkit-cbf_q00__cl1b5a6458-2941058 | cbf_q00 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:2299 -> 10:1523 | GRT-LABEL: DESIGN-FAIL: overflow 1523 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 6.5 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc10 | blkdrc-ctx-A | blkdrc-ctx-A | B.otrun | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-B | blkdrc-ctx-B | B.otrun | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-C | blkdrc-ctx-C | B.otrun | 1.4 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | blkkvsr-pre-pv_only-4140791 | blkkvsr-pre-pv_only | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | blkkvsr-v-1274215 | blkkvsr-v | 4_1_cts | 1.9 | repair_Violations best 2249 last 2277 rows 85 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-glue-1265880 | glue | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (1979/2019 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | tt_setup_repair | 1.7 | last meaningful line 0.4 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl7479a5ec-260689 | sle_sc_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 4.9 | drt_violations best 15512 last 15512 rows 3 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 4.8 | drt_violations best 21170 last 21170 rows 2 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 5.4 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-2963461 | cbn_q00 | 3_3_place_gp | 0.6 | overflow best 0.607 last 0.607 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-3483750 | cbn_q00 | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-3614465 | cbx_q10 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3016927 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8562 last 0.9091 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 1.6 | last meaningful line 0.2 h ago (19124/19124 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | postcts_gate_TT | 6.2 | last meaningful line 0.2 h ago (109210/109210 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | postcts_gate_TT | 6.2 | last meaningful line 0.0 h ago (111513/111513 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | postcts_gate_TT | 6.2 | last meaningful line 0.1 h ago (105372/105372 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | 5_1_grt | 3.5 | last meaningful line 0.1 h ago (2028/2034 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-3760394 | slice_station__t24 | 5_1_grt | 3.5 | repair_TNS best 130729 last 130729 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slice_station__t45-3771291 | slice_station__t45 | 5_1_grt | 3.4 | repair_TNS best 40146.9 last 40146.9 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 5_1_grt | 4.6 | last meaningful line 0.1 h ago (181/181 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | pregrt_ff_hold | 4.0 | repair_TNS best 164818 last 164818 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (13126/13126 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 2.8 | repair_TNS best 1.16865e+06 last 1.16865e+06 rows 754 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (1005/1022 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | hat_gate_before_TT | 3.6 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2570944 | slw_su_c | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (10127/10127 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3847975 | slw_su_c | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3917117-12610 | 3917117 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3917120-26352 | 3917120 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3932709-8192 | 3932709 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3935134-19280 | 3935134 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3936937-11607 | 3936937 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3956991-17400 | 3956991 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3961744-2905 | 3961744 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tooldef-abq-2730697 | tooldef-abq | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (273/273 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | blkdrc-pg-new | blkdrc-pg-new | mgd_new.otrun | 0.2 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | defectrn-hc3pvfd | defectrn-hc3pvfd | - | 2.2 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-hd_host_e-2027005 | hd_host_e | tt_setup_repair | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_io_cor_v1-1616834 | kv3_io_cor_v1 | 4_1_cts | 0.6 | last meaningful line -0.0 h ago (5515/5515 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8e-1819322 | kv3_pv_v8e | 4_1_cts | 0.4 | repair_Viol best 2084 last 2084 rows 828 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | hold_gate | 1.7 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2261632 | sle_st_a_v1 | 2_1_floorplan | 0.0 | repair_Viol best 2328 last 2328 rows 150 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | pregrt_ff_hold | 1.7 | repair_TNS best 17801 last 17801 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | 5_2_route | 3.4 | drt_violations best 20202 last 20202 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-1097912 | slw_hc0 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | eco2-base-617974 | eco2-base | - | 1.3 |  | NO-DATA: no log found |  |
| epyc2 | kvst-grtonly-kv3_pv_v4e-2005753 | kvst-grtonly-kv3_pv_v4e | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-1841848 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (202/204 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc2 | otc-2074129-3504 | 2074129 | signoff | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-2346276-25125 | 2346276 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-2347177-24855 | 2347177 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1-3730230 | eco_20261129_200512_2214452-i1 | 5_2_route | 2.1 | last meaningful line 0.0 h ago (263/264 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | qcscstm-adj0b | qcscstm-adj0b | 5_1_grt | 0.6 | repair_Remaining best 283962 last 283962 rows 138 | YOUNG: stage 0.6 h < 1 h |  |
| epyc2 | qcscstm-cf0b | qcscstm-cf0b | 5_1_grt | 0.6 | last meaningful line 0.3 h ago (192/201 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | postcts_gate_FF | 2.9 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | pregrt_ff_hold | 3.8 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.2 h < 2.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 15.7 | last meaningful line 4.0 h ago (4/4 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 4.1 | last meaningful line 0.1 h ago (8698/8698 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | tt_setup_measure_grt | 5.4 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | postcts_gate_FF | 6.2 | last meaningful line -0.0 h ago (54721/54721 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | 5_1_grt | 4.0 | last meaningful line 0.0 h ago (989/993 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_2_route | 4.6 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_2_route | 4.6 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | postcts_gate_TT | 4.1 | last meaningful line 0.1 h ago (1696/1696 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | 6_report | 4.6 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | 5_2_route | 3.4 | last meaningful line 0.2 h ago (260/261 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | 4_1_cts | 4.0 | last meaningful line 0.3 h ago (10184/10184 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | 5_1_grt | 4.6 | last meaningful line 0.5 h ago (1286/2372 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | 4_1_cts | 3.8 | last meaningful line 0.2 h ago (5241/5241 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | pregrt_ff_hold | 4.1 | repair_TNS best 10041.4 last 10041.4 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | 5_1_grt | 3.6 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | 5_1_grt | 3.6 | last meaningful line 0.1 h ago (1139/1156 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | eco2-base-3849312 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-811932 | eco2-base | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-1495908 | cbf_q00_s2 | 3_3_place_gp | 0.6 | overflow best 0.5156 last 0.5156 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-717857 | cbn_q00 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | pregrt_ff_hold | 3.5 | repair_TNS best 116579 last 116579 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-coll_core-1084016 | coll_core | 3_3_place_gp | 0.8 | overflow best 0.2005 last 0.2005 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | pregrt_ff_hold | 4.2 | repair_TNS best 36953.2 last 36953.2 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | pregrt_ff_hold | 4.5 | repair_TNS best 543.309 last 543.309 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | postcts_gate_TT | 4.5 | last meaningful line 0.3 h ago (42420/42420 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | 5_2_route | 4.9 | drt_violations best 62826 last 62826 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | pregrt_ff_hold | 4.0 | repair_TNS best 155210 last 155210 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | postcts_gate_FF | 4.2 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | postcts_gate_FF | 3.3 | last meaningful line 0.0 h ago (1091/1091 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t24__cleece78ec-3586552 | slice_station__t24 | 6_1_fill | 3.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | 4_1_cts | 3.5 | last meaningful line 0.3 h ago (6784/6784 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clb036e152-2324580 | slw_st_a_v1 | 3_3_place_gp | 0.2 | overflow best 0.6599 last 0.6599 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | postcts_gate_TT | 3.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-2335499 | slw_st_a_v2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (8344/8344 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | postcts_gate_TT | 3.5 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | pregrt_ff_hold | 3.6 | repair_TNS best 18041.4 last 18041.4 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | pregrt_ff_hold | 3.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | pregrt_ff_hold | 3.3 | repair_TNS best 8362.21 last 8362.21 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1147229 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-1298484 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-2494518-1625 | 2494518 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 5.4 | repair_TNS best 849322 last 849322 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | dpkit-cbf_q01_s2-2158810 | cbf_q01_s2 | 3_3_place_gp | 0.7 | overflow best 0.1913 last 0.1937 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | 5_1_grt | 4.2 | repair_Remaining best 175668 last 175668 rows 205 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | hat_gate_before_FF | 3.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-419849 | cbn_q01 | postcts_gate_TT | 4.4 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1e-2271484 | kv3_pv_v1e | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3603990 | kv3_pv_v4 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3895947 | kv3_pv_v4 | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1508538 | kv3_pv_v6ne | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (9232/9232 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1915268 | kv3_pv_v6ne | 3_3_place_gp | 0.8 | overflow best 0.098 last 0.098 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-593539 | ot_s81sl_leaf__t53 | pregrt_ff_hold | 1.3 | repair_TNS best 814790 last 814790 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc9 | dpkit-sle_fe_v2-1889275 | sle_fe_v2 | 3_4_place_resized | 0.8 | last meaningful line 0.1 h ago (391/391 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-1384185 | sle_fw_v2 | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1279/1333 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | 5_1_grt | 4.2 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1396543 | slw_fe_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 5_1_grt | 4.6 | repair_TNS best 230178 last 230178 rows 6 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (8235/8235 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | postcts_gate_TT | 3.8 | last meaningful line 0.2 h ago (42703/42703 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | postcts_gate_TT | 3.8 | last meaningful line 0.1 h ago (42649/42649 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1615033 | slw_st_b_v1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | pregrt_ff_hold | 3.5 | repair_TNS best 789.609 last 789.609 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 3.7 |  | NO-DATA: no log found |  |
| intel1 | blkkvsr-a-1447555 | blkkvsr-a | 4_1_cts | 1.9 | repair_Violations best 127 last 132 rows 88 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-cbx_q10__cl89936551-3657768 | cbx_q10 | 2_1_floorplan | 0.1 | repair_Viol best 4612 last 4612 rows 399 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (274/275 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | pregrt_ff_hold | 5.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-hd_lep0N-3615811 | hd_lep0N | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (8729/8729 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | 5_2_route | 2.9 | last meaningful line 0.1 h ago (256/257 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v5-3966909 | kv3_hgi_v5 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3452239 | kv3_pc | 3_4_place_resized | 1.6 | last meaningful line 0.1 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2290594 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9965 last 0.9965 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3628458 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.5297 last 0.5297 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2833595 | kv3_pc_v1 | 3_3_place_gp | 1.7 | overflow best 0.2059 last 0.2059 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-kv3_pv-325307 | kv3_pv | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (6255/6255 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12e-4124656 | kv3_pv_v12e | 3_3_place_gp | 1.5 | overflow best 0.0991 last 0.0991 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-kv3_pv_v3-3934078 | kv3_pv_v3 | 3_3_place_gp | 1.6 | overflow best 0.2121 last 0.2121 rows 36 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-kv3_sys_c-2459181 | kv3_sys_c | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 5_1_grt | 5.2 | last meaningful line 0.0 h ago (252/254 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 6.2 | drt_violations best 89 last 89 rows 6 | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (6126/6126 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (2035/2070 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | 5_1_grt | 3.8 | last meaningful line 0.2 h ago (1326/2088 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | postcts_gate_FF | 3.5 | last meaningful line 0.0 h ago (59547/59547 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 3.6 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 3.6 |  | NO-DATA: no log found |  |
| intel1 | otc-3796933-20186 | 3796933 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | blkkvsr-c-2555702 | blkkvsr-c | 4_1_cts | 1.9 | repair_Violations best 83 last 102 rows 55 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00__cl870de686-2485268 | cbf_q00 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1246/1246 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q00__cldbcda913-20418 | cbn_q00 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-gunit__t1-362668 | gunit__t1 | 3_5_place_dp | 1.3 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-368197 | kv3_hgi | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-3649299 | kv3_hgi_v4 | 2_1_floorplan | 0.2 | repair_Viol best 1096 last 1096 rows 902 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v7-2528081 | kv3_hgi_v7 | 3_3_place_gp | 0.9 | overflow best 0.4931 last 0.4931 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Eo-3646749 | kv3_hub_Eo | 3_3_place_gp | 1.6 | overflow best 0.0988 last 0.0988 rows 130 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-3412683 | kv3_hub_Wi | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_io_cor_v1-1593218 | kv3_io_cor_v1 | 3_3_place_gp | 0.5 | overflow best 0.1873 last 0.3284 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3257418 | kv3_pc | 3_5_place_dp | 1.7 | last meaningful line 0.3 h ago (43/43 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-4078620 | kv3_pc | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r882954158-1758496 | kv3_pc | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1579328 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.1278 last 0.1278 rows 46 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3313838 | kv3_pc_v1 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1274160 | kv3_pc_v1 | 3_3_place_gp | 1.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3315225 | kv3_pc_v1 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3085541 | kv3_pc_v1 | 3_4_place_resized | 1.8 | last meaningful line -0.0 h ago (381/381 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2e-2116897 | kv3_pv_v2e | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7867 last 0.7999 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-4032099 | kv3_pv_v2n | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v3e-2680496 | kv3_pv_v3e | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4-2162932 | kv3_pv_v4 | 3_4_place_resized | 1.0 | repair_Remaining best 158862 last 158862 rows 96 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v4e-2310184 | kv3_pv_v4e | 2_2_floorplan_macro | 0.3 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v4ne-2818651 | kv3_pv_v4ne | 3_3_place_gp | 0.9 | overflow best 0.5667 last 0.5667 rows 6 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v5e-617320 | kv3_pv_v5e | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-862466 | kv3_pv_v6e | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-3552059 | kv3_pv_v6n | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-native59-2626237 | native59 | 2_1_floorplan | 0.9 | last meaningful line 0.2 h ago (1285/1285 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-283256 | serdes__t14 | 3_3_place_gp | 1.3 | overflow best 0.3689 last 0.3689 rows 84 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-340081 | serdes__t15 | 3_3_place_gp | 1.3 | overflow best 0.868 last 0.9681 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (5644/5644 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-112778 | slw_fw_v1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.0993 last 0.0993 rows 52 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-slw_fw_v3-2591076 | slw_fw_v3 | 3_3_place_gp | 0.9 | overflow best 0.0996 last 0.0996 rows 39 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 16.6 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | prd-eco_20261129_202441_1118725-i1-622065 | eco_20261129_202441_1118725-i1 | 5_1_grt | 1.2 | last meaningful line 0.6 h ago (292/462 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | pregrt_ff_hold | 3.5 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3885708 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 1.6 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-1208861 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_2_route | 5.7 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 5_2_route | 5.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-1603573 | col_h9_r1__t1 | 4_1_cts | 0.5 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_2_route | 5.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1789872 | col_h9_r1__t1 | pregrt_ff_hold | 3.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-3258978 | col_h9_r1__t1 | 4_1_cts | 0.4 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 16.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-4050110 | col_h9_r1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc13 | dpkit-hd_lep0N-3812138 | hd_lep0N | 4_2_tapbal_grt | 3.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 17.4 | drt_violations best 2917 last 2917 rows 17 | before-window best 8758, window best 2917 | PROGRESS: drt_violations improved 66.7 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 17.3 | drt_violations best 2 last 2 rows 50 | before-window best 4, window best 2 | PROGRESS: drt_violations improved 50.0 % in window |  |
| epyc2 | qcscstm-ctrl2 | qcscstm-ctrl2 | 5_1_grt | 0.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_sys_c-1090435 | kv3_sys_c | 3_3_place_gp | 0.4 | overflow best 0 last 0 rows 6 | PROGRESS: overflow reached 0 |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | 5_1_grt | 3.4 | repair_TNS best 0 last 0 rows 53 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-hd_lep0N-438492 | hd_lep0N | 4_2_tapbal_grt | 4.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 19.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 20.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-tt_ctlm-1856891 | tt_ctlm | tt_setup_repair | 0.8 | repair_TNS best 0 last 0 rows 165 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3138800 | col_h10_r2__t1 | pregrt_ff_hold | 3.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_2_tapbal_grt | 5.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 4_2_tapbal_grt | 4.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-native59-3503591 | native59 | tt_setup_repair | 4.0 | repair_TNS best 0 last 0 rows 367 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | pregrt_ff_hold | 4.4 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | 5_1_grt | 4.2 | repair_TNS best 0 last 0 rows 23 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 16.6 | drt_violations best 510 last 510 rows 15 | before-window best 225516, window best 510 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 16.6 | drt_violations best 1 last 1 rows 45 | before-window best 212885, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |

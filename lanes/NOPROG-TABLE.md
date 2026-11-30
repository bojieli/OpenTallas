# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 2, 'GRT-LABEL': 7, 'YOUNG': 175, 'NO-DATA': 27, 'KEEP': 11, 'PROGRESS': 20}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3307413 | slw_fe_v1 | tt_setup_repair | 3.5 | repair_Violations best 0 last 0 rows 16 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -525.62 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v4e-796724 | kv3_pv_v4e | tt_setup_repair | 3.6 | repair_TNS best 85902.6 last 85902.6 rows 231 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -752.94 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:79887 -> 10:67629 | GRT-LABEL: DESIGN-FAIL: overflow 67629 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:2046 -> 10:2216 | GRT-LABEL: DESIGN-FAIL: overflow 2216 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-3345299 | cbf_q11 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:7009 -> 10:3415 | GRT-LABEL: DESIGN-FAIL: overflow 3415 at round 10 > 1000 |  |
| epyc7 | otc-931501-22324 | 931501 | 5_1_grt | 0.0 | grt rounds 2 overflow 5:7009 -> 10:3415 | GRT-LABEL: DESIGN-FAIL: overflow 3415 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 6.0 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | 5_1_grt | 2.8 | grt rounds 2 overflow 5:1754 -> 10:1566 | GRT-LABEL: DESIGN-FAIL: overflow 1566 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-419849 | cbn_q01 | 5_1_grt | 3.9 | grt rounds 2 overflow 5:1500 -> 10:1325 | GRT-LABEL: DESIGN-FAIL: overflow 1325 at round 10 > 1000 |  |
| epyc10 | blkdrc-ctx-A | blkdrc-ctx-A | B.otrun | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-B | blkdrc-ctx-B | B.otrun | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-C | blkdrc-ctx-C | B.otrun | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | blkkvsr-pre-pv_chain-2819122 | blkkvsr-pre-pv_chain | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | blkkvsr-pre-pv_tree-2819111 | blkkvsr-pre-pv_tree | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | blkkvsr-v-1274215 | blkkvsr-v | 4_1_cts | 1.4 | repair_Violations best 5226 last 5239 rows 42 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | 3_3_place_gp | 0.8 | overflow best 0.5183 last 0.5183 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-glue-1265880 | glue | 5_1_grt | 4.3 | last meaningful line 0.0 h ago (1920/1923 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-2279324 | ot_s81sl_kv_leaf__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.3 | repair_TNS best 875640 last 875640 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1718031 | ot_s81sl_leaf__t52 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (2968/2968 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (4564/4564 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 4.4 | drt_violations best 21356 last 21356 rows 2 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 4.3 | drt_violations best 83237 last 83237 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 4.9 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | otc-4104425-1865 | 4104425 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | boring_haibt | boring_haibt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-2963461 | cbn_q00 | 2_1_floorplan | 0.1 | repair_Viol best 6261 last 6261 rows 259 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-glue-1730442 | glue | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-glue-1861055 | glue | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3812138 | hd_lep0N | 4_2_tapbal_grt | 2.9 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3016927 | kv3_pc_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-1668717 | serdes__t1 | 3_3_place_gp | 0.9 | overflow best 0.4524 last 0.4524 rows 75 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 1.1 | last meaningful line 0.3 h ago (18932/18932 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | postcts_gate_TT | 5.7 | last meaningful line 0.1 h ago (1849/1849 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | postcts_gate_TT | 5.7 | last meaningful line 0.0 h ago (1662/1662 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | postcts_gate_TT | 5.7 | last meaningful line 0.0 h ago (1854/1854 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_b_v1__pv0e7b1dcc-1828399 | sle_st_b_v1 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (1298/1921 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-3760394 | slice_station__t24 | 5_1_grt | 3.0 | last meaningful line 0.1 h ago (807/838 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t45-3771291 | slice_station__t45 | 5_1_grt | 2.9 | repair_TNS best 46889.6 last 46889.6 rows 8 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | pregrt_ff_hold | 4.1 | repair_TNS best 41587.3 last 41587.3 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | tt_setup_repair | 3.5 | repair_TNS best 44739.8 last 44739.8 rows 1922 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (13101/13101 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 2.3 | repair_TNS best 2.33226e+06 last 2.33226e+06 rows 79 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (1190/1190 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2395256 | slw_su_c | 3_3_place_gp | 0.5 | overflow best 0.3446 last 0.3446 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2570944 | slw_su_c | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2598064-18957 | 2598064 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2669449-19160 | 2669449 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2688659-28026 | 2688659 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2764334-26993 | 2764334 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2765968-32048 | 2765968 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2865493-13695 | 2865493 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2870485-9539 | 2870485 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2968728-8929 | 2968728 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | tooldef-abq-2730697 | tooldef-abq | 3_1_place_gp_skip_io | 0.2 | overflow best 0.2043 last 0.2043 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | blkdrc-pg-old | blkdrc-pg-old | old | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | defectrn-hc3pvfd | defectrn-hc3pvfd | - | 1.7 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-hd_host_e-1494633 | hd_host_e | 3_4_place_resized | 0.1 | repair_Remaining best 17241 last 17241 rows 53 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-kv3_io_cor_v1-1616834 | kv3_io_cor_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (5016/5016 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5743/5743 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (263/264 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-1097912 | slw_hc0 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | eco2-base-617974 | eco2-base | - | 0.8 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-ten-5f0a6e959a94 | lecr4-ten-5f0a6e959a94 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1-3730230 | eco_20261129_200512_2214452-i1 | 5_2_route | 1.6 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | qcscstm-adj0b | qcscstm-adj0b | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | qcscstm-cf0b | qcscstm-cf0b | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | qcscstm-ctrl2 | qcscstm-ctrl2 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_935122_ff_78790 | so_935122_ff_78790 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc2 | so_935122_tt_78790 | so_935122_tt_78790 | signoff | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | 5_1_grt | 2.4 | last meaningful line 0.0 h ago (2281/2285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3958912 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 0.6 | overflow best 0.324 last 0.324 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-913762 | ot_s81sl_leaf__t27 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 15.2 | last meaningful line 3.5 h ago (4/4 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 3.6 | last meaningful line 0.3 h ago (8693/8693 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 5_1_grt | 4.9 | last meaningful line 0.0 h ago (2030/2030 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | postcts_gate_FF | 5.7 | last meaningful line 0.1 h ago (374/374 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | postcts_gate_FF | 4.1 | last meaningful line -0.0 h ago (22711/22711 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | postcts_gate_FF | 4.1 | last meaningful line 0.1 h ago (1026/1026 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | postcts_gate_TT | 3.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | 5_2_route | 4.1 | drt_violations best 18564 last 18564 rows 2 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (250/251 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | 4_1_cts | 3.5 | last meaningful line 0.8 h ago (10181/10181 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (251/1257 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (5237/5237 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | tt_setup_repair | 3.6 | repair_TNS best 0.275 last 0.275 rows 339 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | pregrt_ff_hold | 3.1 | repair_TNS best 68879.1 last 68879.1 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (282/1022 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | eco2-base-3849312 | eco2-base | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-811932 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | lecr4-ten-c716aae84b6e | lecr4-ten-c716aae84b6e | - | 3.2 |  | NO-DATA: no log found |  |
| epyc7 | tooldef-abq-414488 | tooldef-abq | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tooldef-abq-621893 | tooldef-abq | 3_3_place_gp | 0.2 | overflow best 0.1911 last 0.1924 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-cbf_q00_s2-1495908 | cbf_q00_s2 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 47 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-717857 | cbn_q00 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | tt_setup_repair | 3.0 | repair_Viol best 1183 last 1183 rows 126 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-coll_core-1084016 | coll_core | 2_1_floorplan | 0.3 | repair_Viol best 1485 last 1485 rows 865 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | tt_setup_repair | 3.7 | repair_TNS best 103.912 last 103.912 rows 1419 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | tt_setup_repair | 4.0 | repair_Violations best 743 last 743 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl67389ecd-1211179 | sle_st_a_v1 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (59/59 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | postcts_gate_TT | 4.0 | last meaningful line 0.0 h ago (1030/1030 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | 5_2_route | 4.4 | drt_violations best 62826 last 62826 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | pregrt_ff_hold | 3.5 | repair_TNS best 155210 last 155210 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | 5_1_grt | 3.7 | last meaningful line 0.3 h ago (2028/2060 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (642/673 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t24__cleece78ec-3586552 | slice_station__t24 | 5_2_route | 2.8 | drt_violations best 7794 last 7794 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | 4_1_cts | 3.0 | last meaningful line 0.2 h ago (6756/6756 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 5_1_grt | 3.9 | last meaningful line 0.1 h ago (1043/1060 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (1313/2052 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1147229 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eco2-base-1298484 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-9ff25e313432 | lecr4-ten-9ff25e313432 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-1066970-4923 | 1066970 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 4.9 | repair_TNS best 58716.6 last 58716.6 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | so_1561544_ff_31948 | so_1561544_ff_31948 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | so_1561544_tt_31948 | so_1561544_tt_31948 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-cbf_q01_s2-2158810 | cbf_q01_s2 | 2_1_floorplan | 0.2 | repair_Viol best 6148 last 6148 rows 473 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-140812 | cbn_q11 | postcts_gate_FF | 4.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-cbx_q10__cl94a12200_h-1816518 | cbx_q10 | 3_3_place_gp | 0.4 | overflow best 0.5077 last 0.5077 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-438492 | hd_lep0N | 4_2_tapbal_grt | 3.9 | last meaningful line 0.1 h ago (336/336 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-207950 | kv3_hgi_v6 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1e-2271484 | kv3_pv_v1e | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1508538 | kv3_pv_v6ne | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1915268 | kv3_pv_v6ne | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7993 last 0.7993 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-593539 | ot_s81sl_leaf__t53 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (6537/6537 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-592125 | serdes__t12 | 3_3_place_gp | 0.9 | overflow best 0.2631 last 0.5074 rows 96 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_fe_v2-1889275 | sle_fe_v2 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl6740750e-930941 | sle_fw_v2 | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (346/346 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v2__cl69f5e854-1384185 | sle_fw_v2 | 3_3_place_gp | 0.5 | overflow best 0.2199 last 0.2199 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (1184/1238 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1396543 | slw_fe_v1 | 3_3_place_gp | 0.5 | overflow best 0.5627 last 0.5627 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 5_1_grt | 4.1 | repair_Remaining best 341681 last 341681 rows 140 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 4_1_cts | 2.4 | last meaningful line 0.1 h ago (8151/8151 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | postcts_gate_TT | 3.3 | last meaningful line 0.1 h ago (1022/1022 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | postcts_gate_TT | 3.3 | last meaningful line -0.0 h ago (4037/4037 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1615033 | slw_st_b_v1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | tt_setup_repair | 3.0 | repair_TNS best 832.353 last 832.353 rows 150 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-tt_ctlm-1856891 | tt_ctlm | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3776/3776 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | tooldef-abq-2003925 | tooldef-abq | 3_3_place_gp | 0.3 | overflow best 0.2105 last 0.2105 rows 36 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | blkkvsr-pre-pc_chain-1311057 | blkkvsr-pre-pc_chain | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | blkkvsr-pre-pc_tree-1310234 | blkkvsr-pre-pc_tree | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | 5_2_route | 5.7 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3138800 | col_h10_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 2119.49 last 2119.49 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | abstract_exact | 4.7 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | tt_setup_repair | 4.9 | repair_TNS best 5592.59 last 5592.59 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-3615811 | hd_lep0N | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8536/8536 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | postcts_gate_FF | 2.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v5-3966909 | kv3_hgi_v5 | 3_3_place_gp | 1.1 | overflow best 0.2322 last 0.2322 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_io_ft_v1-2921391 | kv3_io_ft_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (2232/2232 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3452239 | kv3_pc | 3_3_place_gp | 1.1 | overflow best 0.7655 last 0.7781 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2290594 | kv3_pc_v1 | 2_1_floorplan | 0.3 | repair_Viol best 8514 last 8514 rows 381 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3628458 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.6888 last 0.6888 rows 29 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2833595 | kv3_pc_v1 | 3_3_place_gp | 1.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-325307 | kv3_pv | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (6094/6094 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12e-4124656 | kv3_pv_v12e | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3-3934078 | kv3_pv_v3 | 3_3_place_gp | 1.1 | last meaningful line 0.1 h ago (471/471 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-2592668 | kv3_pve | 3_5_place_dp | 1.2 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | pregrt_ff_hold | 4.3 | repair_TNS best 12878.2 last 12878.2 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 5_1_grt | 4.7 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | pregrt_ff_hold | 3.9 | repair_TNS best 2435.99 last 2435.99 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | 5_1_grt | 3.7 | last meaningful line 0.5 h ago (1282/1888 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 5.7 | drt_violations best 1028 last 1028 rows 4 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | 4_1_cts | 1.2 | last meaningful line 0.2 h ago (6057/6057 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (1973/2029 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | postcts_gate_TT | 3.0 | last meaningful line 0.0 h ago (859/859 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__clcc9d0155-2307626 | slw_su_l1 | 3_3_place_gp | 0.3 | overflow best 0.644 last 0.644 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 3.1 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-gunit__t1-362668 | gunit__t1 | 3_5_place_dp | 0.8 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-1755944 | kv3_hgi | 3_3_place_gp | 0.5 | overflow best 0.6483 last 0.6483 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v2__cle0015330-1812648 | kv3_hgi_v2 | 3_3_place_gp | 0.5 | overflow best 0.4545 last 0.4545 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v4-3093176 | kv3_hgi_v4 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (415/415 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v7-2528081 | kv3_hgi_v7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (498/498 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v8-3417815 | kv3_hgi_v8 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-3646749 | kv3_hub_Eo | 3_3_place_gp | 1.1 | overflow best 0.2241 last 0.2241 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-3412683 | kv3_hub_Wi | 2_1_floorplan | 1.2 | last meaningful line 0.3 h ago (305/305 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3257418 | kv3_pc | 3_3_place_gp | 1.2 | overflow best 0.099 last 0.099 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-4078620 | kv3_pc | 3_3_place_gp | 1.0 | overflow best 0.7738 last 0.7759 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1579328 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3313838 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.7545 last 0.7545 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1274160 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3315225 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.7596 last 0.7596 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3085541 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.718 last 0.718 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2-3524974 | kv3_pv_v2 | 3_4_place_resized | 1.2 | last meaningful line 0.1 h ago (316/316 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2n-4032099 | kv3_pv_v2n | 3_3_place_gp | 1.0 | overflow best 0.2042 last 0.2042 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v4-2162932 | kv3_pv_v4 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1793 last 0.1793 rows 39 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v4ne-2818651 | kv3_pv_v4ne | 2_1_floorplan | 0.4 | last meaningful line 0.2 h ago (255/255 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v5e-617320 | kv3_pv_v5e | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-862466 | kv3_pv_v6e | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (332/332 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-3552059 | kv3_pv_v6n | 3_3_place_gp | 1.1 | overflow best 0.0943 last 0.0943 rows 39 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8-320356 | kv3_pv_v8 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-native59-2626237 | native59 | 2_1_floorplan | 0.4 | repair_Viol best 18443 last 18443 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t14-283256 | serdes__t14 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9382 last 0.9403 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-340081 | serdes__t15 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.998 last 0.998 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-882018 | sle_st_a_v1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv4242de79-2673239 | sle_st_a_v2 | 3_5_place_dp | 0.4 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5595/5595 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-112778 | slw_fw_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v3-2591076 | slw_fw_v3 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-845371 | slw_st_a_v1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 16.1 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | prd-eco_20261129_202441_1118725-i1-622065 | eco_20261129_202441_1118725-i1 | 5_1_grt | 0.7 | last meaningful line 0.1 h ago (292/411 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | pregrt_ff_hold | 3.0 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2672251 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3885708 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 1.1 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_2_route | 5.2 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | tt_setup_repair_grt | 4.5 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-1603573 | col_h9_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_2_route | 5.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1789872 | col_h9_r1__t1 | pregrt_ff_hold | 2.8 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1890157 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 16.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-cbf_q00__cl1b5a6458-2941058 | cbf_q00 | tt_setup_repair_grt | 2.4 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 16.9 | drt_violations best 3134 last 3134 rows 16 | before-window best 9874, window best 3134 | PROGRESS: drt_violations improved 68.3 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 16.8 | drt_violations best 2 last 2 rows 50 | before-window best 18, window best 2 | PROGRESS: drt_violations improved 88.9 % in window |  |
| epyc7 | dpkit-native59-3922586 | native59 | tt_setup_repair | 3.3 | repair_TNS best 0 last 0 rows 439 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | 5_1_grt | 2.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | 5_1_grt | 3.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | tt_setup_repair | 3.1 | repair_TNS best 0 last 0 rows 685 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | tt_setup_repair | 2.8 | repair_TNS best 0 last 0 rows 222 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | tt_setup_repair | 2.8 | repair_TNS best 0 last 0 rows 726 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 19.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 20.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 5_1_grt | 3.7 | repair_TNS best 0 last 0 rows 43 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | blkkvsr-a-1447555 | blkkvsr-a | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_2_tapbal_grt | 4.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 4_2_tapbal_grt | 3.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-kv3_sys_c-2459181 | kv3_sys_c | 3_3_place_gp | 1.3 | overflow best 0 last 0.0993 rows 45 | PROGRESS: overflow reached 0 |  |
| intel1 | dpkit-native59-3503591 | native59 | tt_setup_repair | 3.5 | repair_TNS best 0 last 0 rows 265 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | blkkvsr-c-2555702 | blkkvsr-c | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 16.1 | drt_violations best 510 last 510 rows 15 | before-window best 225516, window best 510 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 16.1 | drt_violations best 1 last 1 rows 45 | before-window best 212885, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |

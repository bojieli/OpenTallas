# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 23:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 2, 'GRT-LABEL': 6, 'YOUNG': 159, 'NO-DATA': 31, 'KEEP': 11, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-kv3_pv_v6ne-476362 | kv3_pv_v6ne | tt_setup_repair | 3.1 | repair_TNS best 186879 last 186879 rows 295 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -651.17 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v6ne-492635 | kv3_pv_v6ne | tt_setup_repair | 3.1 | repair_TNS best 233287 last 233287 rows 270 | UNSIGNABLE: tt_setup_repair.log latest setup WNS -754.00 ps (< -300, gate TT >= -42); job ag | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 5_1_grt | 3.1 | grt rounds 2 overflow 5:79887 -> 10:67629 | GRT-LABEL: DESIGN-FAIL: overflow 67629 at round 10 > 1000 |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:27981 -> 10:1267 | GRT-LABEL: DESIGN-FAIL: overflow 1267 at round 10 > 1000 |  |
| epyc7 | dpkit-cbf_q11-3345299 | cbf_q11 | 5_1_grt | 2.9 | grt rounds 2 overflow 5:7959 -> 10:3801 | GRT-LABEL: DESIGN-FAIL: overflow 3801 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 5.3 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:1754 -> 10:1566 | GRT-LABEL: DESIGN-FAIL: overflow 1566 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-140812 | cbn_q11 | 5_1_grt | 3.4 | grt rounds 2 overflow 5:2242 -> 10:1116 | GRT-LABEL: DESIGN-FAIL: overflow 1116 at round 10 > 1000 |  |
| epyc10 | blkdrc-ctx-A | blkdrc-ctx-A | B.otrun | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-B | blkdrc-ctx-B | B.otrun | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-C | blkdrc-ctx-C | B.otrun | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | blkkvsr-v-1274215 | blkkvsr-v | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | tt_setup_measure_grt | 3.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | port_bind | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-glue-1265880 | glue | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1122776 | hd_lep0N_w | postcts_gate_TT | 3.7 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-2279324 | ot_s81sl_kv_leaf__t1 | 2_1_floorplan | 0.2 | repair_Viol best 1872 last 1872 rows 27 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 0.5 | repair_TNS best 875640 last 875640 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1718031 | ot_s81sl_leaf__t52 | 3_3_place_gp | 0.4 | overflow best 0.3736 last 0.3736 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 3.6 | drt_violations best 83340 last 83340 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 3.6 | drt_violations best 83237 last 83237 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 4.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-2116133-20959 | 2116133 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 4.2 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-1818411 | col_h10_r2__t1 | 2_1_floorplan | 0.0 | repair_Viol best 2204 last 2204 rows 365 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-glue-1730442 | glue | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (402/402 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-glue-1861055 | glue | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (2012/2012 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3812138 | hd_lep0N | 4_2_tapbal_grt | 2.1 | last meaningful line 0.8 h ago (48/51 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-1461527 | kv3_io_cor | 3_3_place_gp | 0.3 | overflow best 0.4986 last 0.4986 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-serdes__t1__clfe1f0815-1668717 | serdes__t1 | 1_2_yosys | 0.2 | last meaningful line 0.1 h ago (315/315 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (77/77 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | tt_setup_repair_grt | 5.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (2935/2969 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (2872/2906 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_b_v1__pv0e7b1dcc-1828399 | sle_st_b_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (1434/1434 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | pregrt_ff_hold | 2.2 | repair_TNS best 602.975 last 602.975 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-3760394 | slice_station__t24 | 5_1_grt | 2.2 | repair_TNS best 178413 last 178413 rows 7 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t45-3771291 | slice_station__t45 | 5_1_grt | 2.2 | repair_TNS best 73526.8 last 73526.8 rows 2 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | tt_setup_repair | 3.3 | repair_Remaining best 178292 last 178292 rows 186 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3307413 | slw_fe_v1 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (8918/8918 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | tt_setup_repair | 2.7 | repair_TNS best 649852 last 649852 rows 47 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (12986/12986 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | 5_1_grt | 2.4 | last meaningful line -0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-879949 | slw_su_c | 3_3_place_gp | 0.7 | overflow best 0.0993 last 0.0993 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | otc-1950760-18881 | 1950760 | run | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1950839-30436 | 1950839 | run | 0.0 | last meaningful line 0.0 h ago (2098/2098 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_1700211_ff_9203 | so_1700211_ff_9203 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | so_1700211_tt_9203 | so_1700211_tt_9203 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | boring_buck | boring_buck | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | defectrn-hc3pvfd | defectrn-hc3pvfd | - | 0.9 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-cbf_q00__cl1b5a6458-2941058 | cbf_q00 | 5_1_grt | 1.7 | last meaningful line 0.2 h ago (281/1289 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-hd_st_str-2933272 | hd_st_str | 5_2_route | 1.7 | drt_violations best 1454 last 1454 rows 2 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | abstract_exact | 16.1 | last meaningful line 3.8 h ago (4/4 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (4852/4852 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5555/5555 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t21-2499986 | slice_station__t21 | abstract_exact | 2.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | eco2-base-617974 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | goofy_jones | goofy_jones | 3_3_place_gp | 0.1 | overflow best 0.7398 last 0.7398 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | lecr4-ten-5f0a6e959a94 | lecr4-ten-5f0a6e959a94 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1-3730230 | eco_20261129_200512_2214452-i1 | 5_1_grt | 0.9 | repair_TNS best 415.915 last 415.915 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc2 | vp_blkvo_cfg7gen_MY_514445 | vp_blkvo_cfg7gen_MY_514445 | run | 0.1 | last meaningful line 0.0 h ago (1662/1662 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | vp_blkvo_cfg7gen_R0_514445 | vp_blkvo_cfg7gen_R0_514445 | run | 0.1 | last meaningful line 0.0 h ago (1661/1661 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | abstract_exact | 4.2 | last meaningful line 1.2 h ago (4/4 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-814963 | kv3_sys_c | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (99/99 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3607122 | ot_s81sl_kv_leaf__t4 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (216/216 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-3628979 | ot_s81sl_leaf__t27 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (204/204 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 14.5 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 2.8 | last meaningful line 0.3 h ago (8634/8634 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | postcts_gate_TT | 4.9 | last meaningful line 0.1 h ago (781/781 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | 4_1_cts | 2.7 | last meaningful line 0.1 h ago (6880/6880 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | postcts_gate_TT | 3.4 | last meaningful line 0.1 h ago (1090/1090 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | postcts_gate_TT | 3.3 | last meaningful line 0.1 h ago (1025/1025 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (1942/1942 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l0__cl7a55c676-2534934 | sle_su_l0 | 5_2_route | 3.4 | drt_violations best 91680 last 91680 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | postcts_gate_FF | 2.2 | last meaningful line -0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (10180/10180 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | pregrt_ff_hold | 3.3 | repair_TNS best 33.44 last 33.44 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (5172/5172 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (5542/5542 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | tt_setup_measure | 2.3 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | pregrt_ff_hold | 2.3 | repair_TNS best 5145.05 last 5145.05 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | pregrt_ff_hold | 2.2 | repair_TNS best 18104.2 last 18104.2 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | laughing_wescoff | laughing_wescoff | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | lecr4-ten-c716aae84b6e | lecr4-ten-c716aae84b6e | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | musing_bouman | musing_bouman | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | sweet_solomon | sweet_solomon | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | xenodochial_hoover | xenodochial_hoover | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | tt_setup_repair | 2.3 | repair_TNS best 95427.7 last 95427.7 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | tt_setup_repair | 3.0 | repair_Remaining best 12302 last 12302 rows 362 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (5944/5944 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | 5_1_grt | 3.3 | last meaningful line 0.1 h ago (2141/2158 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | 5_2_route | 3.6 | last meaningful line 0.1 h ago (273/274 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | tt_setup_repair | 2.8 | repair_TNS best 16.302 last 16.302 rows 1130 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | 5_1_grt | 3.0 | last meaningful line 0.5 h ago (1324/1933 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (668/674 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t24__cleece78ec-3586552 | slice_station__t24 | 5_2_route | 2.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t7__cl945bc067-3572308 | slice_station__t7 | 5_2_route | 2.1 | drt_violations best 4615 last 4615 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (6700/6700 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | 5_1_grt | 3.2 | repair_Remaining best 206544 last 206544 rows 171 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | tt_setup_repair_grt | 2.5 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | 5_1_grt | 2.3 | last meaningful line 0.0 h ago (2157/2172 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (5425/5425 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (8367/8367 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6426/6426 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | lecr4-ten-9ff25e313432 | lecr4-ten-9ff25e313432 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 4.2 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | 5_1_grt | 2.9 | last meaningful line 0.3 h ago (2152/2184 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-419849 | cbn_q01 | hat_gate_before_FF | 3.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-438492 | hd_lep0N | 4_2_tapbal_grt | 3.1 | last meaningful line 2.0 h ago (58/62 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v6-207950 | kv3_hgi_v6 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-796724 | kv3_pv_v4e | tt_setup_repair | 2.9 | repair_TNS best 174418 last 174418 rows 97 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-2781880 | kv3_pv_v6ne | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8e-3916310 | kv3_pv_v8e | 3_3_place_gp | 0.5 | overflow best 0.2838 last 0.2838 rows 31 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-593539 | ot_s81sl_leaf__t53 | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-592125 | serdes__t12 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl38badc56-2981848 | sle_hc0 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 5_1_grt | 3.0 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | pregrt_ff_hold | 3.4 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 0.4 h < 2.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | 5_1_grt | 2.6 | last meaningful line 0.1 h ago (2160/2177 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (2132/2175 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (9569/9569 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 2.5 |  | NO-DATA: no log found |  |
| epyc9 | nearmiss-fin-594062 | nearmiss-fin | 5_3_fillcell | 0.1 | last meaningful line 0.1 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-380586-4429 | 380586 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-381796-24309 | 381796 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-770495-19793 | 770495 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-819832-28525 | 819832 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-820957-18795 | 820957 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_692542_ff_16657 | so_692542_ff_16657 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_692542_tt_16657 | so_692542_tt_16657 | signoff | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_867117_ff_83360 | so_867117_ff_83360 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | so_867117_tt_83360 | so_867117_tt_83360 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel1 | blkkvsr-a-1447555 | blkkvsr-a | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (175/175 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | blkkvsr-pre-pc_chain-1311057 | blkkvsr-pre-pc_chain | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | blkkvsr-pre-pc_stock-1308766 | blkkvsr-pre-pc_stock | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | blkkvsr-pre-pc_tree-1310234 | blkkvsr-pre-pc_tree | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | 5_2_route | 4.9 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3138800 | col_h10_r2__t1 | pregrt_ff_hold | 1.7 | repair_TNS best 2119.49 last 2119.49 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | 5_3_fillcell | 3.9 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_2_tapbal_grt | 4.1 | last meaningful line 2.3 h ago (48/53 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | 4_2_tapbal_grt | 2.8 | last meaningful line 1.0 h ago (48/53 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3615811 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.3 h ago (24/24 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v5-3966909 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3452239 | kv3_pc | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1351/1351 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3628458 | kv3_pc_v1 | 2_1_floorplan | 0.4 | repair_Viol best 8516 last 8516 rows 683 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2833595 | kv3_pc_v1 | 2_1_floorplan | 0.5 | last meaningful line 0.1 h ago (1342/1342 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv-325307 | kv3_pv | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12e-4124656 | kv3_pv_v12e | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3-3934078 | kv3_pv_v3 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v4n-203558 | kv3_pv_v4n | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-2592668 | kv3_pve | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-kv3_sys_c-2459181 | kv3_sys_c | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | tt_setup_repair | 3.6 | repair_TNS best 1013.92 last 1013.92 rows 86 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | tt_setup_measure | 3.9 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 5.0 | drt_violations best 20401 last 20401 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (5695/5695 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | 5_1_grt | 3.0 | last meaningful line 0.5 h ago (1304/1934 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (2164/2181 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 5_1_grt | 2.2 | last meaningful line 0.1 h ago (1780/1811 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | fable-lep0n-grtdump-1933007 | fable-lep0n-grtdump | 4_2_tapbal_grt | 0.6 | last meaningful line 0.5 h ago (48/53 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | fable-lep0n-grtdump-3148495 | fable-lep0n-grtdump | 4_2_tapbal_grt | 0.4 | last meaningful line 0.3 h ago (48/53 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 2.3 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | blkkvsr-c-2555702 | blkkvsr-c | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-gunit__t1-362668 | gunit__t1 | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v4-3093176 | kv3_hgi_v4 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.2481 last 0.2481 rows 36 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-3417815 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.707 last 0.707 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Eo-3646749 | kv3_hub_Eo | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-3412683 | kv3_hub_Wi | 2_1_floorplan | 0.4 | repair_Viol best 4926 last 4926 rows 71 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wo-3098376 | kv3_hub_Wo | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_io_cor_v1-3108747 | kv3_io_cor_v1 | 3_3_place_gp | 0.5 | overflow best 0.1966 last 0.1966 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-3257418 | kv3_pc | 3_1_place_gp_skip_io | 0.5 | overflow best 0.9157 last 0.9157 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-4078620 | kv3_pc | 2_1_floorplan | 0.2 | repair_Viol best 7554 last 7554 rows 497 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3313838 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3315225 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3085541 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v2-3524974 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.2906 last 0.2906 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2n-4032099 | kv3_pv_v2n | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6n-3552059 | kv3_pv_v6n | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8152 last 0.8155 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v8-320356 | kv3_pv_v8 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-serdes__t14-283256 | serdes__t14 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (184/184 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla3d02796-340081 | serdes__t15 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (5168/5168 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 15.4 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | pathcensus-dpl-kv3_pv_v12e_fix-3533050 | pathcensus-dpl-kv3_pv_v12e_fix | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-dpl-kv3_pv_v3_fix2-273476 | pathcensus-dpl-kv3_pv_v3_fix2 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | pathcensus-dpl-kv3_pv_v3n_fix2-274624 | pathcensus-dpl-kv3_pv_v3n_fix2 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-count-p1_tc-148428 | count-p1_tc | prd_count_p1_tc | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | tpb-try | tpb-try | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | pregrt_ff_hold | 2.2 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3885708 | col_h9_r1__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 0.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_2_route | 4.5 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 5_1_grt | 3.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_1_grt | 4.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1789872 | col_h9_r1__t1 | pregrt_ff_hold | 2.0 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-586954 | col_h9_r1__t1 | 2_2_floorplan_macro | 0.2 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 15.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-48394 | col_h9_r1__t1 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3954727 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 16.1 | drt_violations best 3134 last 3134 rows 16 | before-window best 49674, window best 3134 | PROGRESS: drt_violations improved 93.7 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 16.1 | drt_violations best 2 last 2 rows 50 | before-window best 97, window best 2 | PROGRESS: drt_violations improved 97.9 % in window |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | 5_1_grt | 1.7 | grt_overflow best 0 last 60 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-hd_st_n3_turn-829954 | hd_st_n3_turn | 5_2_route | 1.6 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| epyc7 | dpkit-native59-3922586 | native59 | tt_setup_repair | 2.5 | repair_TNS best 0 last 0 rows 251 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-hd_st_n3_transit-2118170 | hd_st_n3_transit | 5_2_route | 1.7 | drt_violations best 0 last 0 rows 5 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 18.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 19.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | 5_1_grt | 3.0 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_2_tapbal_grt | 4.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | 5_1_grt | 1.7 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-native59-3503591 | native59 | tt_setup_repair | 2.8 | repair_TNS best 0 last 0 rows 132 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | tt_setup_repair | 3.2 | repair_TNS best 0 last 0 rows 115 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | 5_1_grt | 3.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 15.4 | drt_violations best 632 last 632 rows 13 | before-window best 225516, window best 632 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 15.4 | drt_violations best 1 last 1 rows 42 | before-window best 212885, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |

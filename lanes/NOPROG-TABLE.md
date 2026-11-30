# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 01:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 5, 'YOUNG': 185, 'NO-DATA': 18, 'KEEP': 12, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-cbf_q00_s2-1802420 | cbf_q00_s2 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:79887 -> 10:67629 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbf_q01-1794569 | cbf_q01 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:2259 -> 10:1976 | GRT-LABEL: DESIGN-FAIL: overflow 1976 at round 10 > 1000 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t56-1726031 | ot_s81sl_leaf__t56 | 5_1_grt | 2.4 | grt rounds 2 overflow 5:37205 -> 10:24866 | GRT-LABEL: DESIGN-FAIL: overflow 24866 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | 5_1_grt | 7.3 | grt rounds 2 overflow 5:45910 -> 10:37986 | GRT-LABEL: DESIGN-FAIL: overflow 37986 at round 10 > 1000 |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-593539 | ot_s81sl_leaf__t53 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:18541 -> 10:3468 | GRT-LABEL: DESIGN-FAIL: overflow 3468 at round 10 > 1000 |  |
| epyc10 | blkdrc-ctx-A | blkdrc-ctx-A | B.otrun | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-B | blkdrc-ctx-B | B.otrun | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | blkdrc-ctx-C | blkdrc-ctx-C | B.otrun | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q11-1226582 | cbf_q11 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-2496078 | cbn_q11 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (4687/4687 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-glue-1265880 | glue | postcts_gate_TT | 5.6 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t52-1718031 | ot_s81sl_leaf__t52 | 5_1_grt | 2.4 | last meaningful line 0.7 h ago (198/206 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_sc_v1__cl7479a5ec-260689 | sle_sc_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-1162124 | sle_st_a_v2 | 5_2_route | 5.6 | drt_violations best 3627 last 3627 rows 7 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v2__pv4242de79-1269251 | sle_st_a_v2 | 5_2_route | 5.6 | drt_violations best 4277 last 4277 rows 6 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | otc-1777829-22753 | 1777829 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 6.2 | repair_TNS best 1.14175e+06 last 1.14175e+06 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-108526 | hd_lep0N_w | 3_3_place_gp | 0.3 | overflow best 0.1565 last 0.1565 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N_w-380951 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-464484 | hd_lep0N_w | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3016927 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.1159 last 0.1159 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-serdes__t1__clb45db5be-381764 | serdes__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1424893 | sle_ctl | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (19156/19156 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | postcts_gate_FF | 6.7 | last meaningful line 0.0 h ago (1840/1840 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | postcts_gate_FF | 6.7 | last meaningful line 0.0 h ago (1648/1648 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | postcts_gate_FF | 6.7 | last meaningful line 0.0 h ago (1841/1841 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v2__cl55be2264-3743105 | sle_stm_v2 | hat_gate_before_FF | 4.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t24__cl66b71008-3760394 | slice_station__t24 | 5_1_grt | 4.0 | grt_hold_TNS best 21334.5 last 21334.5 rows 3 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-slice_station__t26-180125 | slice_station__t26 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-181173 | slice_station__t26 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t26-242796 | slice_station__t26 | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2867022 | slw_fe_v1 | 5_1_grt | 5.1 | last meaningful line 0.5 h ago (304/1315 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-3379399 | slw_fw_v3 | 5_1_grt | 4.5 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-3307984 | slw_hc1 | 4_1_cts | 4.5 | last meaningful line 0.1 h ago (13396/13396 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-36886 | slw_hc1 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (11846/11846 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-3305779 | slw_hc3 | postcts_gate_TT | 4.5 | last meaningful line 0.0 h ago (505/505 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-3626361 | slw_st_b_v2 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (158/158 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2570944 | slw_su_c | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (10307/10307 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-3847975 | slw_su_c | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (9849/9849 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-107581-15457 | 107581 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-108263-8525 | 108263 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-108352-14926 | 108352 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-465612-13364 | 465612 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | tooldef-rel-525747-11714 | tooldef-rel-525747 | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | blkdrc-ctx-D | blkdrc-ctx-D | D.otrun | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-cbf_q00__cl1b5a6458-2941058 | cbf_q00 | hat_gate_after_TT | 3.7 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_host_e-2027005 | hd_host_e | postcts_gate_TT | 1.0 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_io_cor_v1-1616834 | kv3_io_cor_v1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v8e-1819322 | kv3_pv_v8e | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (8187/8187 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | dpkit-phy_serdes_b-3107458 | phy_serdes_b | pregrt_ff_hold | 0.2 | repair_Violations best 512624 last 512624 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-phy_serdes_b-3108395 | phy_serdes_b | 3_5_place_dp | 0.2 | repair_Violations best 2.72156e+06 last 2.72156e+06 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-serdes__t12-3001711 | serdes__t12 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-serdes__t16-3271561 | serdes__t16 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b-69223 | sle_hc2 | 5_1_grt | 2.4 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-sle_st_b_v1__pvc5a85fd4__pv7b7fafb4-13698 | sle_st_b_v1 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t42__cl4bd1432c-2513793 | slice_station__t42 | 5_2_route | 4.2 | drt_violations best 20202 last 20202 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-1097912 | slw_hc0 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (10427/10427 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | eco2-base-617974 | eco2-base | - | 2.0 |  | NO-DATA: no log found |  |
| epyc2 | kvst-cts-kv3_pv-3156561 | kvst-cts-kv3_pv | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v4e-2005753 | kvst-grtonly-kv3_pv_v4e | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (201/203 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-1841848 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 1.1 | last meaningful line 0.8 h ago (202/209 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc2 | kvst-grtonly-kv3_pv_v6ne-2896755 | kvst-grtonly-kv3_pv_v6ne | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (200/201 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | lecr4-ten-871b33821849 | lecr4-ten-871b33821849 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc2 | otc-3185754-29820 | 3185754 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3185755-22645 | 3185755 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3185756-15471 | 3185756 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3185766-31495 | 3185766 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-3287936-30957 | 3287936 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | otc-3299162-3745 | 3299162 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-3319565-21325 | 3319565 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | prd-eco_20261129_200512_2214452-i1-3730230 | eco_20261129_200512_2214452-i1 | 5_2_route | 2.9 | drt_violations best 14686 last 14686 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | qcscstm-adj0b | qcscstm-adj0b | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (2014/2020 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | qcscstm-cf0b | qcscstm-cf0b | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (846/860 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | qcscstm-ctrl2 | qcscstm-ctrl2 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (2013/2013 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_ctl-758732 | hd_ctl | 5_2_route | 3.7 | last meaningful line 0.1 h ago (267/268 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-native59-3922586 | native59 | 5_1_grt | 4.5 | last meaningful line 0.1 h ago (1280/1820 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | abstract_exact | 16.5 | last meaningful line 4.8 h ago (4/4 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3398883 | sle_hc0 | 4_1_cts | 4.8 | last meaningful line 0.3 h ago (8702/8702 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | postcts_gate_TT | 6.2 | last meaningful line 0.2 h ago (384/384 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 5_2_route | 6.9 | last meaningful line 0.0 h ago (263/264 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-3554673 | sle_hc2 | hat_gate_before_FF | 4.7 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-2524131 | sle_st_a_v1 | 5_2_route | 5.4 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-2620578 | sle_st_a_v1 | 5_2_route | 5.3 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-3464670 | sle_stm_v1 | postcts_gate_FF | 4.8 | last meaningful line 0.1 h ago (764/764 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t29__cl2e5c855a-201545 | slice_station__t29 | 5_2_route | 4.2 | drt_violations best 16790 last 16790 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-3588962 | slw_fe_v1 | 4_1_cts | 4.7 | last meaningful line 0.4 h ago (10188/10188 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-2651962 | slw_fe_v1 | 5_1_grt | 5.3 | last meaningful line 0.1 h ago (2480/2495 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3923110 | slw_hc2 | tt_setup_repair | 4.5 | repair_TNS best 1.99738e+06 last 1.99738e+06 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3403619 | slw_hc2 | pregrt_ff_hold | 4.8 | repair_Violations best 97025 last 97025 rows 25 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-4170046 | slw_st_b_v2 | postcts_gate_TT | 4.3 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-182863 | slw_st_b_v2 | postcts_gate_TT | 4.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | eco2-base-3849312 | eco2-base | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-811932 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2626014-28620 | 2626014 | signoff | 0.1 | last meaningful line 0.1 h ago (3/3 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-3173549 | cbn_q01 | pregrt_ff_hold | 4.3 | repair_TNS best 91.537 last 91.537 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-4049233 | kv3_pc_v1 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3044998 | kv3_pc_v1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-1545450 | sle_fw_v2 | 5_1_grt | 5.0 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-1082994 | sle_hc0 | 5_1_grt | 5.2 | last meaningful line 0.2 h ago (1280/1997 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-965697 | sle_st_a_v1 | postcts_gate_FF | 5.3 | last meaningful line 0.1 h ago (42413/42413 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-126719 | sle_st_a_v2 | generate_abstract | 5.6 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-2076998 | sle_st_b_v2 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1566059 | sle_stm_v1 | postcts_gate_TT | 5.0 | last meaningful line 0.0 h ago (89803/89803 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t22-3600073 | slice_station__t22 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-3140492 | slw_hc1 | 4_1_cts | 4.3 | last meaningful line 0.3 h ago (6791/6791 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-1199058 | slw_hc3 | postcts_gate_FF | 5.2 | last meaningful line -0.0 h ago (81743/81743 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2608317 | slw_st_a_v1 | postcts_gate_TT | 4.5 | last meaningful line 0.2 h ago (42152/42152 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-3125587 | slw_st_a_v2 | postcts_gate_TT | 4.3 | last meaningful line 0.2 h ago (38015/38015 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-3077564 | slw_st_b_v1 | 5_1_grt | 4.3 | last meaningful line 0.1 h ago (146/146 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-3556282 | slw_stm_v2 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-3547644 | slw_stm_v2 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (172/172 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1147229 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 1.5 | last meaningful line 0.8 h ago (45/45 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | eco2-base-1298484 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | kvhubwi_new | kvhubwi_new | rptsyn | 0.2 | last meaningful line 0.0 h ago (531/531 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | kvhubwi_orig | kvhubwi_orig | make | 0.2 | last meaningful line 0.0 h ago (814/814 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | lecr4-ten-bc0bf8d41139 | lecr4-ten-bc0bf8d41139 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 6.2 | repair_TNS best 849322 last 849322 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | crazy_dirac | crazy_dirac | gzt | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-704006 | cbn_q00 | hat_gate_after_FF | 4.9 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q01__cld9ff4c40-1791255 | cbn_q01 | 5_1_grt | 4.0 | last meaningful line 0.1 h ago (1915/1929 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-1519837 | kv3_hg | 2_1_floorplan | 0.1 | repair_Viol best 371 last 371 rows 301 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v6-546783 | kv3_hgi_v6 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.4059 last 0.4059 rows 31 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-115207 | kv3_pv_v4 | 3_3_place_gp | 0.6 | overflow best 0.5752 last 0.5752 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-146590 | kv3_pv_v4 | 3_3_place_gp | 0.6 | overflow best 0.5646 last 0.5646 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-176092 | kv3_pv_v4 | 3_3_place_gp | 0.6 | overflow best 0.572 last 0.572 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-333131 | kv3_pv_v4 | 3_3_place_gp | 0.5 | overflow best 0.6133 last 0.6133 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-3603990 | kv3_pv_v4 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-37016 | kv3_pv_v4 | 3_3_place_gp | 0.6 | overflow best 0.4689 last 0.4689 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-3895947 | kv3_pv_v4 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-738442 | kv3_pv_v4 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8759 last 0.8759 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-1508538 | kv3_pv_v6ne | 4_1_cts | 1.7 | last meaningful line 0.1 h ago (9816/9816 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v8-662719 | kv3_pv_v8 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7799 last 0.7799 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v8e-1520417 | kv3_pv_v8e | 2_1_floorplan | 0.1 | repair_Viol best 129 last 129 rows 49 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-115713 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.6 | overflow best 0.6014 last 0.6014 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1500955 | ot_s81sl_leaf__t12 | 2_1_floorplan | 0.1 | repair_Viol best 2898 last 2898 rows 329 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-166564 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.6 | overflow best 0.639 last 0.639 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-4043616 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.7 | overflow best 0.2498 last 0.2498 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-4069096 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.7 | overflow best 0.2498 last 0.2498 rows 40 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-4177312 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.7 | overflow best 0.3019 last 0.3019 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-61519 | ot_s81sl_leaf__t12 | 3_3_place_gp | 0.6 | overflow best 0.5664 last 0.569 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-784923 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8581 last 0.8661 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-650119 | sle_st_b_v1 | 5_1_grt | 5.0 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-659336 | sle_st_b_v2 | 5_1_grt | 5.0 | last meaningful line 0.2 h ago (309/1080 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__cl95cd1d0c-1337240 | slw_fe_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_fe_v1__cl95cd1d0c-222274 | slw_fe_v1 | 3_3_place_gp | 0.6 | overflow best 0.4007 last 0.4007 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slw_fw_v3-161255 | slw_fw_v3 | 5_1_grt | 5.4 | repair_TNS best 219068 last 219068 rows 4 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2205282 | slw_hc1 | 4_1_cts | 3.6 | last meaningful line 0.2 h ago (8357/8357 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clb036e152-1191442 | slw_st_a_v1 | postcts_gate_FF | 4.6 | last meaningful line 0.0 h ago (42699/42699 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-1200481 | slw_st_a_v1 | postcts_gate_FF | 4.5 | last meaningful line 0.3 h ago (42631/42631 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-slw_stm_v1__cle34a73c3-1585900 | slw_stm_v1 | 5_1_grt | 4.2 | repair_Remaining best 162047 last 162047 rows 279 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | lecr4-ten-963f0492a10e | lecr4-ten-963f0492a10e | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-1825929-16000 | 1825929 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1851796-15462 | 1851796 | run | 0.0 | last meaningful line -0.0 h ago (2238/2238 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1852569-27561 | 1852569 | run | 0.0 | last meaningful line 0.0 h ago (2670/2670 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1860882-6251 | 1860882 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | blk-s81grt-kvt3 | blk-s81grt-kvt3 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | blkkvsr-a-1447555 | blkkvsr-a | 4_1_cts | 2.6 | repair_Violations best 110 last 126 rows 70 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | 5_2_route | 6.9 | last meaningful line 0.3 h ago (280/281 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 5_1_grt | 6.1 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | tt_setup_repair | 6.1 | repair_TNS best 12132.7 last 12132.7 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-3525378 | hd_lep0N | pregrt_ff_hold | 4.8 | repair_TNS best 20322 last 20322 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-3615811 | hd_lep0N | 4_2_tapbal_grt | 2.4 | last meaningful line 0.3 h ago (48/49 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-3466781 | hd_spn_end | 5_2_route | 3.7 | last meaningful line 0.1 h ago (270/271 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc__cl254f2e73__r8b421e514-3452239 | kv3_pc | 3_5_place_dp | 2.4 | last meaningful line 0.5 h ago (43/43 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2290594 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.2183 last 0.2183 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3628458 | kv3_pc_v1 | 3_5_place_dp | 2.4 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-2833595 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v12e-4124656 | kv3_pv_v12e | 3_4_place_resized | 2.3 | last meaningful line 0.3 h ago (331/331 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-kv3_pve-3925634 | kv3_pve | 3_3_place_gp | 0.7 | overflow best 0.2026 last 0.2026 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 5_1_grt | 5.9 | last meaningful line 0.3 h ago (1289/1956 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-3276182 | sle_stm_v2 | tt_setup_repair_grt | 5.0 | repair_Remaining best 192055 last 192055 rows 242 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_2_route | 7.0 | drt_violations best 61 last 61 rows 7 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel1 | dpkit-slw_fw_v2__cl8537f156-3271849 | slw_fw_v2 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (6179/6179 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-3286149 | slw_sc_v1 | postcts_gate_TT | 5.0 | last meaningful line 0.1 h ago (23/23 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slw_st_a_v2__cl9f076a5c-3897756 | slw_st_a_v2 | postcts_gate_TT | 4.5 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-655971 | slw_su_l0 | 5_2_route | 4.2 | last meaningful line 0.1 h ago (255/256 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | kvctscrash-fullcts-586016 | kvctscrash-fullcts | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | kvctscrash-optout-769072 | kvctscrash-optout | x_optout | 0.2 | repair_Violations best 3182 last 3182 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | lecr4-ten-e161ac9cd3fa | lecr4-ten-e161ac9cd3fa | - | 4.3 |  | NO-DATA: no log found |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 4.3 |  | NO-DATA: no log found |  |
| intel2 | blkkvsr-c-2555702 | blkkvsr-c | 4_1_cts | 2.6 | repair_Violations best 101 last 138 rows 35 | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-gunit__t1-362668 | gunit__t1 | 3_5_place_dp | 2.0 | last meaningful line 1.3 h ago (49/49 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-368197 | kv3_hgi | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v1__cl141fc26e-317271 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi_v2__cle0015330-1907023 | kv3_hgi_v2 | 3_3_place_gp | 0.6 | overflow best 0.1732 last 0.1898 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v4-3649299 | kv3_hgi_v4 | 3_3_place_gp | 0.9 | overflow best 0.2037 last 0.2037 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hgi_v8-1270892 | kv3_hgi_v8 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.2386 last 0.2386 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_hub_C-1797969 | kv3_hub_C | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-3646749 | kv3_hub_Eo | 3_5_place_dp | 2.4 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-3412683 | kv3_hub_Wi | 3_3_place_gp | 2.4 | last meaningful line 0.1 h ago (529/529 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-4020708 | kv3_hub_Wo | 2_1_floorplan | 0.3 | last meaningful line 0.1 h ago (118/118 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-4078620 | kv3_pc | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc__cl5a95b461__r882954158-1758496 | kv3_pc | 3_3_place_gp | 1.2 | overflow best 0.2017 last 0.2017 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1579328 | kv3_pc_v1 | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3313838 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1274160 | kv3_pc_v1 | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-3315225 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3085541 | kv3_pc_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (42/42 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-285144 | kv3_pc_v1 | 2_1_floorplan | 0.2 | repair_Viol best 8517 last 8517 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2-2057288 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1599 last 0.1599 rows 42 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v2e-2116897 | kv3_pv_v2e | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (324/324 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v3e-2680496 | kv3_pv_v3e | 3_3_place_gp | 1.0 | overflow best 0.203 last 0.203 rows 37 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v4e-2310184 | kv3_pv_v4e | 3_3_place_gp | 1.1 | overflow best 0.0985 last 0.0985 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v4ne-2818651 | kv3_pv_v4ne | 3_4_place_resized | 1.6 | last meaningful line 0.2 h ago (333/333 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v6e-862466 | kv3_pv_v6e | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v1__pv0e7b1dcc-4031380 | sle_st_b_v1 | 4_1_cts | 2.2 | last meaningful line 0.2 h ago (5725/5725 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | abstract_exact | 17.4 | last meaningful line 3.0 h ago (4/4 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | prd-eco_20261129_202441_1118725-i1-622065 | eco_20261129_202441_1118725-i1 | 5_2_route | 2.0 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2996070 | col_h9_r1__t1 | pregrt_ff_hold | 4.2 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc13 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3885708 | col_h9_r1__t1 | pregrt_ff_hold | 3.8 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc2 | blk-s81grt-probe36 | blk-s81grt-probe36 | 5_1_grt | 2.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-2432268 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-1208861 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 5_2_route | 6.5 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 5_2_route | 5.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-1603573 | col_h9_r1__t1 | tt_setup_repair | 1.3 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 5_2_route | 6.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1789872 | col_h9_r1__t1 | 5_1_grt | 4.0 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-3258978 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h9_r1__t1__	BLK-S81-GRTOVF	bridge until rt/current has 27adc1f292 (FLOW-GRT- |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 17.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1558852 | ot_s81sl_leaf__t12 | 5_1_grt | 2.5 | grt_overflow best 0 last 564 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 18.1 | drt_violations best 2917 last 17746 rows 18 | before-window best 6744, window best 2917 | PROGRESS: drt_violations improved 56.7 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 18.1 | drt_violations best 2 last 2 rows 50 | before-window best 4, window best 2 | PROGRESS: drt_violations improved 50.0 % in window |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-4162372 | slw_st_b_v1 | 5_1_grt | 4.3 | repair_TNS best 0 last 0 rows 10 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 20.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 21.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-tt_ctlm-1856891 | tt_ctlm | pregrt_ff_hold | 1.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-3138800 | col_h10_r2__t1 | 5_1_grt | 3.7 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-native59-3503591 | native59 | tt_setup_repair | 4.8 | repair_Violations best 0 last 0 rows 6 | PROGRESS: repair_Violations reached 0 |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-2429616 | sle_hc0 | 5_1_grt | 5.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2994558 | sle_hc2 | 5_1_grt | 5.2 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-serdes__t15__cla3d02796-340081 | serdes__t15 | 3_5_place_dp | 2.1 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 17.4 | drt_violations best 501 last 501 rows 16 | before-window best 225516, window best 501 | PROGRESS: drt_violations improved 99.8 % in window |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 17.4 | drt_violations best 1 last 1 rows 45 | before-window best 48492, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |

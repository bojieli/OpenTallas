# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'NO-DATA': 3, 'YOUNG': 60, 'PROGRESS': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 9.9 | repair_TNS best 849322 last 849322 rows 1 | before-window best 849322, window best 849322 | NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc10 | toolab-hd_serdes-616373 | toolab-hd_serdes | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00_s2-2062089 | cbf_q00_s2 | 3_3_place_gp | 0.2 | overflow best 0.2135 last 0.2135 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-cbf_q01-1921901 | cbf_q01 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8656 last 0.8656 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-cbf_q01_s2-1976977 | cbf_q01_s2 | 3_3_place_gp | 0.3 | overflow best 0.5062 last 0.5062 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2020814 | cbn_q00 | 3_3_place_gp | 0.3 | overflow best 0.1898 last 0.1912 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-2030747 | cbn_q01 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl5cc92dfe-1912559 | cbn_q11 | 3_3_place_gp | 0.3 | overflow best 0.0987 last 0.0987 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1929654 | cbx_q10 | 3_3_place_gp | 0.3 | overflow best 0.3529 last 0.3538 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-1733410 | cbx_q10 | 3_3_place_gp | 0.4 | overflow best 0.1099 last 0.1099 rows 44 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-867712 | dsdv_slice_c1x_C__t5 | 1_2_yosys | 1.0 | last meaningful line 0.0 h ago (411/411 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-273274 | dsdv_slice_iq_C__t1 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (664/664 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-389133 | dsdv_slice_kv512_C__t1 | 3_4_place_resized | 1.3 | repair_Remaining best 284537 last 284537 rows 106 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-885775 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.5 h ago (135/135 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_C__t1-860321 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 1.0 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-306655 | kv3_pc_v1 | 3_5_place_dp | 1.4 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-native59-1451001 | native59 | 2_2_floorplan_macro | 0.5 | last meaningful line -0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1671312 | sle_ctl | 3_1_place_gp_skip_io | 0.4 | overflow best 0.831 last 0.831 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1703077 | sle_hc0 | 3_3_place_gp | 0.4 | overflow best 0.0989 last 0.0989 rows 50 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1756410 | sle_hc0 | 3_3_place_gp | 0.4 | overflow best 0.6636 last 0.6636 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1798464 | sle_hc2 | 3_3_place_gp | 0.4 | overflow best 0.882 last 0.882 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1436614 | sle_hc2 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1603419 | sle_st_b_v1 | 3_3_place_gp | 0.5 | overflow best 0.7259 last 0.7259 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1740089 | slw_fw_v1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.2774 last 0.2774 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1565089 | slw_hc2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1467794 | slw_st_b_v1 | 3_3_place_gp | 0.5 | overflow best 0.6153 last 0.6153 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (9937/9937 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-1156619-19089 | 1156619 | merged_2 | 0.6 | last meaningful line 0.0 h ago (176/176 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1157858-7255 | 1157858 | merged_2 | 0.6 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1185753-5712 | 1185753 | merged_3 | 0.6 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1299559-4493 | 1299559 | merged_3 | 0.6 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-188208 | hd_serdes | 3_3_place_gp | 0.6 | overflow best 0.1979 last 0.1979 rows 44 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | otc-317529-31544 | 317529 | deck_pin | 0.5 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | otc-385979-22652 | 385979 | shorts | 0.4 |  | NO-DATA: empty log |  |
| epyc2 | otc-385995-6186 | 385995 | merged_0 | 0.4 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-555302-4151 | 555302 | macros_only_0 | 0.2 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1528380 | cbf_q00 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl870de686-1408402 | cbf_q00 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6661 last 0.6661 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-1569051 | cbf_q11 | 3_3_place_gp | 0.3 | overflow best 0.4772 last 0.4913 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1561023 | cbn_q00 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8257 last 0.839 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q00__cldbcda913-1440931 | cbn_q00 | 3_3_place_gp | 0.3 | overflow best 0.4601 last 0.4626 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1521974 | cbn_q01 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9475 last 0.9475 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-1367425 | cbn_q01 | 3_4_place_resized | 0.3 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-1395282 | cbx_q10 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-967123 | coll_core | 3_3_place_gp | 0.5 | overflow best 0.2277 last 0.2573 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-873693 | sle_fw_v2 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1168873 | sle_hc0 | 3_3_place_gp | 0.4 | overflow best 0.4481 last 0.4481 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-807902 | sle_hc0 | 3_3_place_gp | 0.5 | overflow best 0.1956 last 0.1956 rows 46 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-1107076 | sle_stm_v1 | 3_3_place_gp | 0.4 | overflow best 0.5082 last 0.5082 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_su_c-946115 | sle_su_c | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-895840 | slw_fe_v1 | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-898652 | slw_fw_v3 | 3_3_place_gp | 0.5 | overflow best 0.0994 last 0.0994 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-1172370 | slw_hc2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1218664 | slw_hc3 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-2728466 | serdes__t15 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-4119572 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8468 last 0.8521 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-4159006 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8635 last 0.8852 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-4032437 | kv3_pc_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_mesh-1927986 | hd_mesh | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 8.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2686872 | kv3_pc_v1 | 3_3_place_gp | 1.2 | overflow best 0.1182 last 0.1182 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2332146 | kv3_pc_v1 | 3_4_place_resized | 1.3 | repair_Remaining best 131563 last 131563 rows 189 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-946324 | kv3_pc_v1 | 3_5_place_dp | 2.0 | last meaningful line 0.3 h ago (42/42 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2370025 | kv3_pc_v1 | 3_3_place_gp | 1.3 | overflow best 0.0992 last 0.0992 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | kv-est0104-candidate-1023569 | kv-est0104-candidate | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |

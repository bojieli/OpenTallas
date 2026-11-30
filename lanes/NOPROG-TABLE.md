# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-30 05:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 66, 'NO-DATA': 7, 'PROGRESS': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 9.7 | repair_TNS best 849322 last 849322 rows 1 | before-window best 849322, window best 849322 | NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (kv-hold-1129 decides; n |
| epyc13 | dpkit-cbf_q01-1921901 | cbf_q01 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 221 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-cbf_q01_s2-1976977 | cbf_q01_s2 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 61 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2020814 | cbn_q00 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q01__cld9ff4c40-2030747 | cbn_q01 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q11__cl5cc92dfe-1912559 | cbn_q11 | 3_1_place_gp_skip_io | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-cbx_q10__cl89936551_h-1929654 | cbx_q10 | 2_1_floorplan | 0.1 | repair_Viol best 4612 last 4612 rows 380 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-cbx_q10__cl94a12200_h-1733410 | cbx_q10 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-coll_ft__cla4a25d77-1613973 | coll_ft | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-867712 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_iq_C__t1-273274 | dsdv_slice_iq_C__t1 | 3_3_place_gp | 1.1 | overflow best 0.2 last 0.2543 rows 72 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-389133 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 1.1 | overflow best 0.6511 last 0.6511 rows 48 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-885775 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_C__t1-860321 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.3 h ago (147/147 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-306655 | kv3_pc_v1 | 3_5_place_dp | 1.1 | last meaningful line 0.1 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-native59-1451001 | native59 | 2_1_floorplan | 0.3 | repair_Viol best 18443 last 18443 rows 118 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1671312 | sle_ctl | 2_1_floorplan | 0.2 | repair_Viol best 2599 last 2599 rows 934 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-1703077 | sle_hc0 | 2_1_floorplan | 0.2 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-1756410 | sle_hc0 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-1798464 | sle_hc2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (420/420 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1436614 | sle_hc2 | 3_3_place_gp | 0.3 | overflow best 0.8488 last 0.8488 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-1603419 | sle_st_b_v1 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (3610/3610 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1740089 | slw_fw_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_hc2__cla3497502__cldc737267-1565089 | slw_hc2 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9984 last 0.9984 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-1467794 | slw_st_b_v1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-833891 | slw_su_c | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (9906/9906 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1509324 | slw_su_l1 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1156619-19089 | 1156619 | macros_only_2 | 0.4 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1157858-7255 | 1157858 | macros_only_3 | 0.4 | last meaningful line 0.0 h ago (161/161 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1185753-5712 | 1185753 | deck_pin | 0.4 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1299559-4493 | 1299559 | merged_1 | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | toolab-hd_lep0N_w-2028112 | toolab-hd_lep0N_w | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-hd_ctl-270946 | hd_ctl | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-hd_serdes-188208 | hd_serdes | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-317529-31544 | 317529 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | otc-385979-22652 | 385979 | macros_only.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | otc-385995-6186 | 385995 | merged.clip | 0.1 |  | NO-DATA: empty log |  |
| epyc2 | otc-452117-2646 | 452117 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1528380 | cbf_q00 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q00__cl870de686-1408402 | cbf_q00 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 289 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-1569051 | cbf_q11 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (279/279 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1561023 | cbn_q00 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cldbcda913-1440931 | cbn_q00 | 2_1_floorplan | 0.1 | repair_Viol best 6754 last 6754 rows 219 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-cbn_q01__clab6e67f2-1521974 | cbn_q01 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q01__cldd6ea846-1367425 | cbn_q01 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-1395282 | cbx_q10 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-967123 | coll_core | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (1412/1412 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-873693 | sle_fw_v2 | 3_3_place_gp | 0.2 | overflow best 0.4675 last 0.4711 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1168873 | sle_hc0 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-807902 | sle_hc0 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.1233 last 0.1233 rows 51 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1315232 | sle_st_a_v1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-1282511 | sle_st_a_v1 | 3_3_place_gp | 0.1 | overflow best 0.4886 last 0.4886 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-1250197 | sle_st_a_v2 | 3_3_place_gp | 0.1 | overflow best 0.5026 last 0.5026 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-1107076 | sle_stm_v1 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-946115 | sle_su_c | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8466 last 0.8466 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-895840 | slw_fe_v1 | 3_3_place_gp | 0.2 | overflow best 0.4556 last 0.4556 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v3-898652 | slw_fw_v3 | 3_3_place_gp | 0.2 | overflow best 0.5269 last 0.5269 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-1172370 | slw_hc2 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1218664 | slw_hc3 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-793281 | slw_hc3 | 3_3_place_gp | 0.3 | overflow best 0.1995 last 0.1995 rows 48 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v1__clb036e152-1364948 | slw_st_a_v1 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1276582 | slw_st_a_v1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-1059127 | slw_st_a_v2 | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-2728466 | serdes__t15 | 3_3_place_gp | 0.7 | overflow best 0.8341 last 0.8522 rows 45 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-4119572 | dsdv_slice_c3x_C__t1 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-4159006 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-4032437 | kv3_pc_v1 | 3_3_place_gp | 0.8 | overflow best 0.2053 last 0.2053 rows 40 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-hd_ctl_n-1940277 | hd_ctl_n | 3_4_place_resized | 0.2 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_mesh-1927986 | hd_mesh | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | lecr4-ten-eb835fea35cd | lecr4-ten-eb835fea35cd | - | 7.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-2686872 | kv3_pc_v1 | 3_3_place_gp | 0.9 | overflow best 0.7564 last 0.7564 rows 20 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2332146 | kv3_pc_v1 | 3_3_place_gp | 1.1 | overflow best 0.2733 last 0.2733 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-946324 | kv3_pc_v1 | 3_5_place_dp | 1.7 | last meaningful line 0.2 h ago (42/42 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2370025 | kv3_pc_v1 | 3_3_place_gp | 1.0 | overflow best 0.6586 last 0.6586 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | kv-est0104-3960382 | kv-est0104 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |

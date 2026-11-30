# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 77, 'NO-DATA': 13, 'KEEP': 3, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 11.1 | grt rounds 10 overflow 25:456 -> 30:154 -> 35:19 -> 40:11 -> 45:6 -> 50:6 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 10.9 | grt rounds 10 overflow 25:584 -> 30:198 -> 35:26 -> 40:8 -> 45:4 -> 50:1 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 10.9 | grt rounds 10 overflow 25:630 -> 30:160 -> 35:27 -> 40:14 -> 45:6 -> 50:8 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 10.9 | grt rounds 9 overflow 20:1710 -> 25:619 -> 30:244 -> 35:18 -> 40:9 -> 45:6 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-3953188 | cbf_q00_s2 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (1246/1246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3887192 | cbf_q01 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.9412 last 0.9412 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3986000 | cbn_q11 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-glue-4132569 | glue | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-2458385 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 0.9 | repair_TNS best 475733 last 475733 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352678 | ot_s81sl_leaf__t12 | tt_setup_repair | 1.0 | repair_TNS best 2723.35 last 2723.35 rows 582 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352806 | ot_s81sl_leaf__t12 | tt_setup_repair | 1.0 | repair_TNS best 55595.4 last 55595.4 rows 360 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2455554 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8447/8447 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2515226 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8421/8421 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-2352716 | ot_s81sl_leaf__t27 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (1756/1771 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-2756299 | ot_s81sl_leaf__t27 | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (1295/1683 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-2755777 | tt_ctlm | pregrt_ff_hold | 0.8 | repair_TNS best 23462.1 last 23462.1 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-6831a90e74_kw | lecr4-6831a90e74_kw | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-9a5e106dcf | lecr4-9a5e106dcf | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-114193-4502 | 114193 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | postcts_gate_TT | 0.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (4995/4995 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5250/5250 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (5092/5092 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_stm_v3-972047 | sle_stm_v3 | 3_3_place_gp | 0.8 | overflow best 0.0984 last 0.0984 rows 44 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1578163 | slw_fe_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kqc-qc_cland_w453_ew_b54cd_f25920_synth0-1642564 | qc_cland_w453_ew_b54cd_f25920_synth0 | 5_2_route | 0.1 | drt_violations best 2447 last 2447 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | generate_abstract | 11.9 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | abstract_exact | 11.9 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | abstract_exact | 11.9 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | lecr4-bf3db095ce | lecr4-bf3db095ce | - | 0.7 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-dbc087d84e | lecr4-dbc087d84e | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q11-156885 | cbf_q11 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.854 last 0.8579 rows 9 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-coll_ftn-299202 | coll_ftn | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1478/1483 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_wshim_rx-3706676 | hd_spn_wshim_rx | 5_2_route | 0.5 | last meaningful line 0.0 h ago (221/222 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_k5-2989078 | hd_st_k5 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (227/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_turn-2992639 | hd_st_turn | 5_2_route | 0.6 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-2287814 | ot_s81sl_leaf__t27 | tt_setup_repair_grt | 1.0 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 6_report | 10.2 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3261631 | sle_hc0 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (5653/5653 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-88358 | sle_st_a_v1 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-100999 | sle_st_a_v1 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-4082209 | sle_stm_v1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.5366 last 0.5366 rows 33 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-4072648 | slw_fe_v1 | 3_3_place_gp | 0.3 | overflow best 0.4165 last 0.4165 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cldb4efe33-3076217 | slw_fe_v1 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3877121 | slw_hc2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3474975 | slw_hc2 | 3_3_place_gp | 0.5 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-3964072 | slw_st_b_v1 | 3_3_place_gp | 0.4 | overflow best 0.7506 last 0.7506 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-3607761 | slw_st_b_v2 | 3_3_place_gp | 0.5 | overflow best 0.3191 last 0.3191 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | east6dpl-hd_lep0N_1129081628 | east6dpl-hd_lep0N_1129081628 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | fence-carve-N | fence-carve-N | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2085424 | cbn_q01 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | tt_setup_repair | 1.0 | repair_TNS best 49.293 last 49.293 rows 203 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-508093 | sle_fw_v2 | 3_3_place_gp | 0.6 | overflow best 0.0991 last 0.0991 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-619900 | sle_hc0 | 3_4_place_resized | 0.6 | repair_Remaining best 83273 last 83273 rows 294 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2033635 | sle_st_a_v1 | 2_1_floorplan | 0.1 | repair_Viol best 2328 last 2328 rows 1311 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-1025729 | sle_st_b_v2 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1061800 | sle_stm_v1 | 3_3_place_gp | 0.5 | overflow best 0.5026 last 0.5026 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-780334 | slw_hc1 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (335/335 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pvcca9ff41-415810 | slw_hc3 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2112330 | slw_st_a_v1 | 2_1_floorplan | 0.1 | repair_Viol best 2328 last 2328 rows 567 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-1707975 | slw_st_a_v2 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-1089277 | slw_st_b_v1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-1272573 | slw_stm_v2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-896034 | slw_stm_v2 | 3_3_place_gp | 0.5 | overflow best 0.2502 last 0.2502 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | lecr4-hc3_pvfd_main | lecr4-hc3_pvfd_main | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1829983-22687 | 1829983 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2353698-1713 | 2353698 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-2156382 | cbn_q01 | 3_3_place_gp | 0.3 | overflow best 0.23 last 0.23 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbn_q11__cl5cc92dfe-2146402 | cbn_q11 | 3_3_place_gp | 0.3 | overflow best 0.2457 last 0.2457 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbx_q10__cl89936551_h-2207878 | cbx_q10 | 3_3_place_gp | 0.3 | overflow best 0.3529 last 0.3538 rows 24 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-cbx_q10__cl94a12200_h-2064069 | cbx_q10 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-1898162 | slw_fw_v3 | 3_3_place_gp | 0.4 | overflow best 0.0999 last 0.0999 rows 41 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-slw_sc_v3-1912085 | slw_sc_v3 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (375/375 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_ctl_n-3227542 | hd_ctl_n | 5_2_route | 0.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-3214211 | hd_lep0N | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_st_str-2472700 | hd_st_str | 5_2_route | 1.1 | last meaningful line 0.1 h ago (229/230 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-native59-3802292 | native59 | 2_1_floorplan | 0.6 | last meaningful line 0.1 h ago (1360/1360 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-88090 | sle_hc2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8777 last 0.8777 rows 27 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-664690 | sle_stm_v2 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (182/182 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | hold_gate | 0.7 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-4136881 | slw_sc_v1 | 3_3_place_gp | 0.4 | overflow best 0.2171 last 0.2171 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-slw_su_l0__cl1a1c1f8f-364918 | slw_su_l0 | 3_3_place_gp | 0.3 | overflow best 0.2313 last 0.2313 rows 41 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | fence-carve-C | fence-carve-C | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 11.0 | drt_violations best 84207 last 84207 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | abstract_exact | 11.2 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 11.1 | drt_violations best 225516 last 225516 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_2_route | 11.1 | drt_violations best 19575 last 19575 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 11.1 | drt_violations best 212885 last 212885 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 11.1 | drt_violations best 81828 last 81828 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | prd-eco_20261129_171615_1858701-i1-59225 | eco_20261129_171615_1858701-i1 | 5_2_route | 2.0 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 3_5_place_dp | 0.2 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 3_3_place_gp | 0.2 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 11.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-tt_ctlm-769369 | tt_ctlm | tt_setup_repair | 1.0 | repair_TNS best 0 last 0 rows 171 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 848 last 901 rows 29 | before-window best 100318, window best 848 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 1254 last 1695 rows 18 | before-window best 113515, window best 1254 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 11.1 | drt_violations best 878 last 878 rows 21 | before-window best 109343, window best 878 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 11.9 | drt_violations best 8320 last 8320 rows 10 | before-window best 241760, window best 8320 | PROGRESS: drt_violations improved 96.6 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 11.8 | drt_violations best 4 last 4 rows 42 | before-window best 213952, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-hd_st_n4-3892301 | hd_st_n4 | 5_1_grt | 0.4 | repair_TNS best 0 last 0 rows 7 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 11.5 | drt_violations best 3113 last 3831 rows 23 | before-window best 7960, window best 3113 | PROGRESS: drt_violations improved 60.9 % in window |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 14.0 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 15.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

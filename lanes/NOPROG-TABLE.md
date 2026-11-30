# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 19:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 5, 'YOUNG': 97, 'NO-DATA': 15, 'KEEP': 4, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 11.6 | grt rounds 10 overflow 25:456 -> 30:154 -> 35:19 -> 40:11 -> 45:6 -> 50:6 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 11.4 | grt rounds 10 overflow 25:584 -> 30:198 -> 35:26 -> 40:8 -> 45:4 -> 50:1 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 11.4 | grt rounds 10 overflow 25:630 -> 30:160 -> 35:27 -> 40:14 -> 45:6 -> 50:8 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 11.4 | grt rounds 10 overflow 25:619 -> 30:244 -> 35:18 -> 40:9 -> 45:6 -> 50:5 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | 5_1_grt | 0.5 | grt rounds 1 overflow 5:10167 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-cbf_q00_s2-3953188 | cbf_q00_s2 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (330/330 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q01-3887192 | cbf_q01 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3986000 | cbn_q11 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbx_q10__cl89936551-845363 | cbx_q10 | 2_1_floorplan | 0.1 | repair_Viol best 4612 last 4612 rows 535 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-glue-4132569 | glue | 3_4_place_resized | 0.6 | last meaningful line 0.1 h ago (289/289 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_ctl-555071 | hd_ctl | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-782691 | kv3_hub_Wi | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-485446 | kv3_sys_c | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-480542 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352678 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.5 | repair_TNS best 842395 last 842395 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352806 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.5 | repair_TNS best 808336 last 808336 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-473422 | ot_s81sl_leaf__t12 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-476357 | ot_s81sl_leaf__t12 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-9a5e106dcf | lecr4-9a5e106dcf | - | 1.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 0.4 | repair_TNS best 439984 last 439984 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | postcts_gate_FF | 1.2 | last meaningful line 0.1 h ago (462/462 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-cbf_q00__cl870de686-2330748 | cbf_q00 | 2_1_floorplan | 0.1 | repair_Viol best 6148 last 6148 rows 282 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (5122/5122 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (5353/5353 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (5221/5221 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t12-2323890 | slice_station__t12 | 3_3_place_gp | 0.1 | overflow best 0.2234 last 0.2234 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slice_station__t38-2406384 | slice_station__t38 | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t43-2354075 | slice_station__t43 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t49-2332679 | slice_station__t49 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slice_station__t51-2383160 | slice_station__t51 | 2_2_floorplan_macro | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1578163 | slw_fe_v1 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1879487 | slw_fe_v1 | 3_3_place_gp | 0.4 | overflow best 0.5733 last 0.5733 rows 10 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_hc1__cl3449ea95-2190021 | slw_hc1 | 1_synth | 0.2 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-2039609 | slw_st_b_v2 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-769369 | tt_ctlm | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | abstract_exact | 12.4 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | abstract_exact | 12.4 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc2 | lecr4-bf3db095ce | lecr4-bf3db095ce | - | 1.2 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-dbc087d84e | lecr4-dbc087d84e | - | 1.2 |  | NO-DATA: no log found |  |
| epyc2 | so_520026_ff_37192 | so_520026_ff_37192 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc2 | so_520026_tt_37192 | so_520026_tt_37192 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_ft__cla4a25d77-1884969 | coll_ft | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_ftn-299202 | coll_ftn | 5_2_route | 0.7 | drt_violations best 5549 last 5549 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-hd_spn_wshim_rx-3706676 | hd_spn_wshim_rx | abstract_exact | 1.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_k5-2989078 | hd_st_k5 | 5_2_route | 1.1 | drt_violations best 10123 last 10123 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-hd_st_n4-3892301 | hd_st_n4 | postcts_gate_FF | 0.9 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_turn-2992639 | hd_st_turn | 5_2_route | 1.1 | drt_violations best 9144 last 9144 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-native59-935998 | native59 | 2_1_floorplan | 0.4 | repair_Viol best 18599 last 18599 rows 402 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | generate_abstract | 10.7 | last meaningful line 0.2 h ago (27/27 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3261631 | sle_hc0 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (434/434 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (7037/7037 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 4_1_cts | 1.2 | last meaningful line 0.2 h ago (5682/5682 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-1020751 | sle_hc2 | 2_3_floorplan_tapcell | 0.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-4082209 | sle_stm_v1 | 3_4_place_resized | 0.8 | repair_Remaining best 54942 last 54942 rows 261 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-slice_station__t27-1873381 | slice_station__t27 | 1_synth | 0.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-4072648 | slw_fe_v1 | 3_4_place_resized | 0.8 | last meaningful line 0.1 h ago (368/368 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cl6bcaba89-1182611 | slw_hc2 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3877121 | slw_hc2 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3474975 | slw_hc2 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-3964072 | slw_st_b_v1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | east6dpl-hd_lep0N_1129081628 | east6dpl-hd_lep0N_1129081628 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | fence-carve-N | fence-carve-N | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2085424 | cbn_q01 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.877 last 0.8821 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-hd_serdes-3491773 | hd_serdes | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-1025729 | sle_st_b_v2 | 3_3_place_gp | 1.0 | overflow best 0.2161 last 0.2161 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1061800 | sle_stm_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t50__cld84c9e24-3822850 | slice_station__t50 | 2_3_floorplan_tapcell | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slice_station__t8-3861350 | slice_station__t8 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2888579 | slw_fw_v1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc0__cl1bc59e1c-2802622 | slw_hc0 | 2_3_floorplan_tapcell | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-780334 | slw_hc1 | 3_3_place_gp | 1.1 | overflow best 0.2983 last 0.5996 rows 125 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-1089277 | slw_st_b_v1 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-1272573 | slw_stm_v2 | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (364/364 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | lecr4-hc3_pvfd_main | lecr4-hc3_pvfd_main | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 0.4 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | otc-3970594-7616 | 3970594 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3973564-28572 | 3973564 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbf_q01_s2-3646764 | cbf_q01_s2 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3323058 | col_h9_r1__t1 | 3_3_place_gp | 0.2 | overflow best 0.3098 last 0.3098 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-3717062 | hd_lep0N | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3690083 | hd_lep0N_w | 1_synth | 0.0 | last meaningful line -0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-3205824 | kv3_pv_v4e | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3226449 | kv3_pv_v6ne | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7371 last 0.7371 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v6ne-3235501 | kv3_pv_v6ne | 3_1_place_gp_skip_io | 0.2 | overflow best 0.704 last 0.7433 rows 10 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-2614252 | sle_st_b_v1 | 3_3_place_gp | 0.5 | overflow best 0.4814 last 0.4814 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-2604967 | sle_st_b_v2 | 3_3_place_gp | 0.5 | overflow best 0.6447 last 0.6447 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-slice_station__t26-3409424 | slice_station__t26 | 3_3_place_gp | 0.2 | overflow best 0.2253 last 0.2253 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slice_station__t37-3390029 | slice_station__t37 | 3_3_place_gp | 0.2 | overflow best 0.5024 last 0.5071 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slice_station__t40__clc8fb2c8c-3487742 | slice_station__t40 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.9968 last 0.9968 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slice_station__t6__cl0755c26e-3413212 | slice_station__t6 | 3_3_place_gp | 0.2 | overflow best 0.3433 last 0.3433 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2707565 | slw_hc1 | 3_3_place_gp | 0.4 | overflow best 0.325 last 0.325 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | tt_setup_repair | 1.2 | repair_TNS best 7045.99 last 7045.99 rows 327 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-coll_ftm-1780994 | coll_ftm | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2782/2782 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-hd_ctl_n-3227542 | hd_ctl_n | 5_2_route | 1.2 | drt_violations best 11876 last 11876 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1334610 | hd_lep0N | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-1287447 | hd_lep0N_w | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3209/3209 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-1624301 | hd_spn_end | 3_3_place_gp | 0.3 | overflow best 0.0989 last 0.0989 rows 48 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-hd_st_str-2472700 | hd_st_str | 5_2_route | 1.6 | drt_violations best 9026 last 9026 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-native59-3802292 | native59 | 3_3_place_gp | 1.1 | overflow best 0.0986 last 0.0986 rows 45 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-sle_hc1__cl22c1ff36__pve289215f-1792445 | sle_hc1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-664690 | sle_stm_v2 | 3_4_place_resized | 0.7 | repair_Remaining best 79806 last 79806 rows 211 | YOUNG: stage 0.0 h < 1 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t44-1968167 | slice_station__t44 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | otc-2122064-27300 | 2122064 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 11.5 | drt_violations best 84207 last 84207 rows 1 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 11.6 | drt_violations best 225516 last 225516 rows 1 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_2_route | 11.6 | drt_violations best 13260 last 13260 rows 3 | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 11.6 | drt_violations best 48492 last 48492 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 11.6 | drt_violations best 81828 last 81828 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | prd-eco_20261129_171615_1858701-i1-59225 | eco_20261129_171615_1858701-i1 | 5_2_route | 2.5 | drt_violations best 36839 last 36839 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | so_146411_ff_6433 | so_146411_ff_6433 | signoff | 0.4 |  | NO-DATA: empty log |  |
| intel2 | so_146411_tt_6433 | so_146411_tt_6433 | signoff | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-1832458 | col_h9_r2__t1 | 2_1_floorplan | 0.0 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 4_1_cts | 0.7 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 11.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-tt_ctlm-2755777 | tt_ctlm | 5_1_grt | 1.3 | repair_TNS best 0 last 0 rows 87 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 11.6 | drt_violations best 848 last 901 rows 31 | before-window best 100318, window best 848 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 11.6 | drt_violations best 901 last 901 rows 20 | before-window best 113515, window best 901 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 11.6 | drt_violations best 864 last 864 rows 23 | before-window best 109343, window best 864 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 12.4 | drt_violations best 6744 last 6744 rows 11 | before-window best 241760, window best 6744 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 12.3 | drt_violations best 2 last 2 rows 43 | before-window best 213952, window best 2 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 12.0 | drt_violations best 3113 last 3824 rows 24 | before-window best 4934, window best 3113 | PROGRESS: drt_violations improved 36.9 % in window |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | tt_setup_repair | 1.5 | repair_TNS best 0 last 0 rows 416 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 14.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 15.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

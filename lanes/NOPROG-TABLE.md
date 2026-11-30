# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 19:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 89, 'NO-DATA': 16, 'KEEP': 3, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 5_1_grt | 11.3 | grt rounds 10 overflow 25:456 -> 30:154 -> 35:19 -> 40:11 -> 45:6 -> 50:6 | GRT-LABEL: DESIGN-FAIL: overflow 4989 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 5_1_grt | 11.1 | grt rounds 10 overflow 25:584 -> 30:198 -> 35:26 -> 40:8 -> 45:4 -> 50:1 | GRT-LABEL: DESIGN-FAIL: overflow 5310 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 5_1_grt | 11.2 | grt rounds 10 overflow 25:630 -> 30:160 -> 35:27 -> 40:14 -> 45:6 -> 50:8 | GRT-LABEL: DESIGN-FAIL: overflow 5575 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 5_1_grt | 11.1 | grt rounds 10 overflow 25:619 -> 30:244 -> 35:18 -> 40:9 -> 45:6 -> 50:5 | GRT-LABEL: DESIGN-FAIL: overflow 5041 at round 10 > 1000 |  |
| epyc10 | dpkit-cbf_q00_s2-3953188 | cbf_q00_s2 | 3_3_place_gp | 0.5 | overflow best 0.1791 last 0.1791 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-cbf_q01-3887192 | cbf_q01 | 3_3_place_gp | 0.5 | overflow best 0.5211 last 0.5211 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-3986000 | cbn_q11 | 3_3_place_gp | 0.4 | overflow best 0.6068 last 0.6231 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-glue-4132569 | glue | 3_3_place_gp | 0.3 | overflow best 0.589 last 0.589 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_ctl-555071 | hd_ctl | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_st_n3_turn-583758 | hd_st_n3_turn | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_st_str-520357 | hd_st_str | 3_2_place_iop | 0.0 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-hd_turn_a-499393 | hd_turn_a | 3_4_place_resized | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-485446 | kv3_sys_c | lec | 0.1 | LEC last write 0.0 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-480542 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352678 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.3 | repair_TNS best 124901 last 124901 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2352806 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.3 | repair_TNS best 137984 last 137984 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-473422 | ot_s81sl_leaf__t12 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-476357 | ot_s81sl_leaf__t12 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-2352716 | ot_s81sl_leaf__t27 | postcts_gate_FF | 1.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-2756299 | ot_s81sl_leaf__t27 | tt_setup_repair_grt | 1.0 | last meaningful line 0.0 h ago (330/330 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-slice_station__t6__cl54a9ceeb-519192 | slice_station__t6 | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-2755777 | tt_ctlm | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | lecr4-0dc797b4d1_main | lecr4-0dc797b4d1_main | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-0dc797b4d1_rt | lecr4-0dc797b4d1_rt | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | lecr4-9a5e106dcf | lecr4-9a5e106dcf | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-276744-26329 | 276744 | pregrt_rows | 0.2 | repair_TNS best 439984 last 439984 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-1081715 | cbf_q00 | postcts_gate_TT | 0.9 | last meaningful line 0.0 h ago (1081/1081 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-1042226 | sle_fw_v1 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5093/5093 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-1040192 | sle_fw_v1 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (5323/5323 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-1045957 | sle_fw_v2 | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (5164/5164 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1578163 | slw_fe_v1 | 3_3_place_gp | 0.4 | overflow best 0.3651 last 0.3651 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1879487 | slw_fe_v1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_b_v2__pva66d0f22__pv3d7bec84-2039609 | slw_st_b_v2 | 1_1_yosys_canonicalize | 0.1 | last meaningful line -0.0 h ago (1563/1563 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-tt_ctlm-769369 | tt_ctlm | pregrt_ff_hold | 1.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | generate_abstract | 12.1 | last meaningful line 0.1 h ago (31/31 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | abstract_exact | 12.1 | last meaningful line 2.1 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | lecr4-bf3db095ce | lecr4-bf3db095ce | - | 0.9 |  | NO-DATA: no log found |  |
| epyc2 | lecr4-dbc087d84e | lecr4-dbc087d84e | - | 0.9 |  | NO-DATA: no log found |  |
| epyc2 | so_520026_ff_37192 | so_520026_ff_37192 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc2 | so_520026_tt_37192 | so_520026_tt_37192 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-bk_sel__t2-398927 | bk_sel__t2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3225 last 0.3225 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-cbf_q11-156885 | cbf_q11 | 3_3_place_gp | 0.5 | overflow best 0.2878 last 0.2878 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-coll_ftn-299202 | coll_ftn | 5_2_route | 0.4 | last meaningful line 0.0 h ago (230/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_serdes-645938 | hd_serdes | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_wshim_rx-3706676 | hd_spn_wshim_rx | 5_2_route | 0.7 | drt_violations best 5874 last 5874 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-hd_st_k5-2989078 | hd_st_k5 | 5_2_route | 0.9 | last meaningful line 0.1 h ago (237/238 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_n4-3892301 | hd_st_n4 | tt_setup_repair_grt | 0.6 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_turn-2992639 | hd_st_turn | 5_2_route | 0.9 | last meaningful line 0.1 h ago (232/233 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-native59-935998 | native59 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | generate_abstract | 10.5 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl38badc56-3261631 | sle_hc0 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (115/115 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-790034 | sle_hc0 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (6663/6663 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2975102 | sle_hc0 | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (5680/5680 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-sle_hc2__clcc5e3e61-1020751 | sle_hc2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__cl27746664-4082209 | sle_stm_v1 | 3_3_place_gp | 0.6 | overflow best 0.4816 last 0.4816 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_fe_v1__cl95cd1d0c-4072648 | slw_fe_v1 | 3_3_place_gp | 0.6 | overflow best 0.0993 last 0.0993 rows 42 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-slw_hc2__cl6bcaba89-1182611 | slw_hc2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cl16607c7a-3877121 | slw_hc2 | 3_3_place_gp | 0.7 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-slw_hc2__cla3497502__cldc737267-3474975 | slw_hc2 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-3964072 | slw_st_b_v1 | 3_3_place_gp | 0.6 | overflow best 0.2109 last 0.2109 rows 39 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v2__pvc2ec5bfb-3607761 | slw_st_b_v2 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | east6dpl-hd_lep0N_1129081628 | east6dpl-hd_lep0N_1129081628 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | fence-carve-N | fence-carve-N | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2085424 | cbn_q01 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1256/1256 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_host_n-3114253 | hd_host_n | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_spn_wshim_tx-3061317 | hd_spn_wshim_tx | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v2__cl69f5e854-508093 | sle_fw_v2 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-2033635 | sle_st_a_v1 | 3_4_place_resized | 0.4 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-1025729 | sle_st_b_v2 | 3_3_place_gp | 0.7 | overflow best 0.7496 last 0.7496 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-sle_stm_v1__clbe630b9c-1061800 | sle_stm_v1 | 3_3_place_gp | 0.7 | overflow best 0.0996 last 0.0996 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2888579 | slw_fw_v1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (445/445 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc0__cl1bc59e1c-2802622 | slw_hc0 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-780334 | slw_hc1 | 3_3_place_gp | 0.8 | overflow best 0.3148 last 0.522 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2112330 | slw_st_a_v1 | 3_3_place_gp | 0.3 | overflow best 0.1959 last 0.1959 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_st_b_v1__cle6023ec2-1089277 | slw_st_b_v1 | 3_3_place_gp | 0.7 | overflow best 0.3364 last 0.3364 rows 34 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-1272573 | slw_stm_v2 | 3_3_place_gp | 0.7 | overflow best 0.2146 last 0.2146 rows 30 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-896034 | slw_stm_v2 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | lecr4-hc3_pvfd_main | lecr4-hc3_pvfd_main | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-2564435-16717 | 2564435 | pregrt_rows | 0.2 | repair_TNS best 325336 last 325336 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | otc-3197377-12059 | 3197377 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3222908-8728 | 3222908 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-cbn_q01__cldd6ea846-2156382 | cbn_q01 | 3_4_place_resized | 0.5 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_st_n3_transit-3003841 | hd_st_n3_transit | 3_3_place_gp | 0.1 | overflow best 0.376 last 0.376 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-2614252 | sle_st_b_v1 | reg_fanout | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-2604967 | sle_st_b_v2 | port_bind | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-slw_fw_v3-1898162 | slw_fw_v3 | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-2707565 | slw_hc1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3394894 | col_h10_r2__t1 | tt_setup_repair | 0.9 | repair_TNS best 18011.3 last 18011.3 rows 123 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-hd_ctl_n-3227542 | hd_ctl_n | 5_2_route | 1.0 | last meaningful line 0.0 h ago (229/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1307690 | hd_lep0N | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1311521 | hd_lep0N | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-1334610 | hd_lep0N | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-1287447 | hd_lep0N_w | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (2722/2722 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_spn_end-1624301 | hd_spn_end | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_st_str-2472700 | hd_st_str | 5_2_route | 1.3 | drt_violations best 9026 last 9026 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-native59-3802292 | native59 | 3_3_place_gp | 0.8 | overflow best 0.4593 last 0.4593 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-88090 | sle_hc2 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v2__cl7b3062fa-664690 | sle_stm_v2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l0__cl086d85ba-3231948 | sle_su_l0 | pregrt_ff_hold | 1.0 | repair_Violations best 1205 last 1205 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-4136881 | slw_sc_v1 | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (374/374 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | fence-carve-C | fence-carve-C | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 5_2_route | 11.2 | drt_violations best 84207 last 84207 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 5_2_route | 11.4 | drt_violations best 225516 last 225516 rows 1 | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 5_2_route | 11.4 | drt_violations best 13260 last 13260 rows 3 | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 5_2_route | 11.4 | drt_violations best 48492 last 48492 rows 2 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 5_2_route | 11.4 | drt_violations best 81828 last 81828 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | prd-eco_20261129_171615_1858701-i1-59225 | eco_20261129_171615_1858701-i1 | 5_2_route | 2.2 | drt_violations best 36839 last 36839 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | so_146411_ff_6433 | so_146411_ff_6433 | signoff | 0.2 |  | NO-DATA: empty log |  |
| intel2 | so_146411_tt_6433 | so_146411_tt_6433 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-161580 | col_h9_r2__t1 | 4_1_cts | 0.5 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1950183 | col_h9_r2__t1 | 3_5_place_dp | 0.4 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 5_1_grt | 11.4 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 848 last 901 rows 30 | before-window best 100318, window best 848 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 983 last 983 rows 19 | before-window best 113515, window best 983 | PROGRESS: drt_violations improved 99.1 % in window |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 866 last 866 rows 22 | before-window best 109343, window best 866 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_2_route | 12.1 | drt_violations best 6744 last 6744 rows 11 | before-window best 241760, window best 6744 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_2_route | 12.1 | drt_violations best 4 last 4 rows 42 | before-window best 213952, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_2_route | 11.8 | drt_violations best 3113 last 3831 rows 23 | before-window best 6359, window best 3113 | PROGRESS: drt_violations improved 51.0 % in window |  |
| epyc8 | dpkit-kv3_pv-3753138 | kv3_pv | tt_setup_repair | 1.3 | repair_TNS best 0 last 0 rows 311 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | pregrt_ff_hold | 14.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | pregrt_ff_hold | 15.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

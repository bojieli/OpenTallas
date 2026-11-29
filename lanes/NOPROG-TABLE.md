# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 06:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 131, 'NO-DATA': 15, 'KEEP': 2, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-coll_core-2258303 | coll_core | 5_1_grt | 4.6 | grt rounds 2 overflow 5:19750 -> 10:3252 | GRT-LABEL: DESIGN-FAIL: overflow 3252 at round 10 > 1000 |  |
| epyc10 | dpkit-coll_core-2267669 | coll_core | 5_1_grt | 4.6 | grt rounds 2 overflow 5:19470 -> 10:3427 | GRT-LABEL: DESIGN-FAIL: overflow 3427 at round 10 > 1000 |  |
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | 5_1_grt | 3.6 | grt rounds 2 overflow 5:7561 -> 10:7077 | GRT-LABEL: DESIGN-FAIL: overflow 7077 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_lep0N_w-347889 | hd_lep0N_w | 3_3_place_gp | 0.1 | overflow best 0.6781 last 0.6836 rows 8 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 2.2 | last meaningful line 0.3 h ago (272/1276 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 5.8 | drt_violations best 181635 last 181635 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-1482114 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (266/1273 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-3659136 | ot_s81sl_kv_leaf__t3 | tt_setup_repair | 0.7 | repair_Violations best 1212 last 1212 rows 44 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-497633 | ot_s81sl_kv_leaf__t3 | 2_1_floorplan | 0.1 | repair_Viol best 1733 last 1733 rows 455 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-510180 | ot_s81sl_leaf__t27 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-bk_sel__t2-3736139 | bk_sel__t2 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | pregrt_ff_hold | 1.9 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | pregrt_ff_hold | 1.9 | repair_TNS best 106073 last 106073 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t3-908207 | svc_lo_dsdv_svc_rs__t3 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (703/703 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00__cl1b5a6458-1957602 | cbf_q00 | 3_1_place_gp_skip_io | 0.6 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbn_q00__cld7bf7197-1739822 | cbn_q00 | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.1 h ago (18/18 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-cbx_q10__cl89936551-1738361 | cbx_q10 | 3_3_place_gp | 0.7 | overflow best 0.4319 last 0.4431 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | pregrt_ff_hold | 1.4 | repair_TNS best 13869.2 last 13869.2 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-coll_core-1412038 | coll_core | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-2282109 | coll_core | 2_1_floorplan | 0.5 | repair_Viol best 1485 last 1485 rows 892 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-hd_lep0N_w-1561346 | hd_lep0N_w | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (253/1257 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_st_n4-3088060 | hd_st_n4 | 3_1_place_gp_skip_io | 0.2 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (2050/2097 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-1412295 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.997 last 0.997 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v6n-1260903 | kv3_pv_v6n | 3_1_place_gp_skip_io | 0.9 | overflow best 0.8132 last 0.8295 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3365033 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (2683/2683 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6278/6279 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (5037/5037 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-1784033 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.1994 last 0.1994 rows 38 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t12-901269 | ot_s81sl_leaf__t12 | 3_3_place_gp | 1.0 | overflow best 0.6404 last 0.6404 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-1524340 | ot_s81sl_leaf__t27 | 3_4_place_resized | 0.8 | last meaningful line 0.1 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t59-2958726 | ot_s81sl_leaf__t59 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1054/1054 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (16242/16242 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v1__clbe630b9c-1116928 | sle_stm_v1 | 3_3_place_gp | 1.0 | overflow best 0.0996 last 0.0996 rows 43 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3251593 | sle_su_l1 | 1_synth | 0.2 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3251998 | sle_su_l1 | 1_synth | 0.2 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3366874 | sle_su_l1 | 1_2_yosys | 0.1 | last meaningful line 0.1 h ago (322/322 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-3562470 | sle_su_l1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slice_station__t42__cl4bd1432c-3106887 | slice_station__t42 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (27/27 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-594597 | slw_fe_v1 | 3_3_place_gp | 1.1 | overflow best 0.4655 last 0.4655 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_fw_v3-3078533 | slw_fw_v3 | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-3087075 | slw_st_a_v2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3489433 | slw_st_b_v1 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (1515/1515 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3254724 | slw_su_l1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (1420/1420 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-2281061 | svc_lo_dsdv_svc_rs__t7 | 1_2_yosys | 2.1 | last meaningful line 1.3 h ago (700/700 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-3254234 | tt_ctlm | sdc_lint | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-428260 | tt_ctlm | 3_3_place_gp | 1.2 | overflow best 0.7944 last 0.7944 rows 22 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | klegacy-dsdv_svc_sx_hrow_c-2053974 | dsdv_svc_sx_hrow_c | postcts_gate_FF | 0.6 | last meaningful line -0.0 h ago (6731/6731 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | mvt-lep-slvt-3023637 | mvt-lep-slvt | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-3587701-2131 | 3587701 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otproto_3354345_1795954646 | otproto_3354345_1795954646 | steps | 1.7 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (8574/8574 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2043727 | hd_lep0N_w | 3_3_place_gp | 0.5 | overflow best 0.5365 last 0.5365 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-2217573 | hd_lep0N_w | 3_3_place_gp | 0.4 | overflow best 0.646 last 0.646 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-2702071 | hd_lep0N_w | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2718545 | hd_lep0N_w | 3_2_place_iop | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2976164 | hd_lep0N_w | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3056417 | hd_lep0N_w | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3425149 | hd_lep0N_w | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v3-251462 | kv3_pc_v3 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (10112/10112 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-3338382 | kv3_pv | rtl_lint | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 3.3 | grt_overflow best 42 last 42 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 3.2 | last meaningful line 0.7 h ago (269/1273 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t2-1432670 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_2_route | 3.4 | last meaningful line 0.1 h ago (266/267 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-3299163 | ot_s81sl_leaf__t43 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2187047 | ot_s81sl_leaf__t61 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (1065/1065 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t71-1593534 | ot_s81sl_leaf__t71 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-seqhost__t1-1173426 | seqhost__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8951 last 0.8951 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-sle_fe_v2-3331467 | sle_fe_v2 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v2__cl8f84514c-2206955 | slw_fw_v2 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-3000590 | slw_sc_v2 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-tt_ctlm-2387524 | tt_ctlm | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (185/185 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | eco2-base-591253 | eco2-base | - | 3.9 |  | NO-DATA: no log found |  |
| epyc8 | otproto_2266047_1795954406 | otproto_2266047_1795954406 | grt | 1.8 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otproto_2280321_1795954421 | otproto_2280321_1795954421 | ff | 1.8 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otproto_429793_1795957337 | otproto_429793_1795957337 | repair | 1.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otproto_660699_1795957586 | otproto_660699_1795957586 | grt | 0.9 | last meaningful line 0.3 h ago (45/54 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otproto_936622_1795957907 | otproto_936622_1795957907 | repair | 0.8 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-cbx_q10__cl89936551-2762712 | cbx_q10 | 3_3_place_gp | 0.3 | overflow best 0.4313 last 0.4682 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-2880697 | hd_lep0N_w | 3_3_place_gp | 0.2 | overflow best 0.4444 last 0.4444 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-2895775 | hd_lep0N_w | 3_3_place_gp | 0.2 | overflow best 0.4612 last 0.4612 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 0.8 | last meaningful line 0.3 h ago (10547/10547 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (11051/11051 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3187220 | kv3_pv_v5ne | rtl_lint | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3257278 | kv3_pv_v5ne | rtl_lint | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | 5_1_grt | 3.3 | repair_Remaining best 150291 last 150291 rows 174 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 5_1_grt | 3.3 | repair_Remaining best 155803 last 155803 rows 169 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | 5_1_grt | 3.6 | last meaningful line 0.4 h ago (278/1825 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 3.6 | last meaningful line 0.5 h ago (286/1295 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | eco2-base-1655824 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-3034592 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_A | lecguide-hdm_A | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_B | lecguide-hdm_B | - | 4.5 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 4.7 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 1.1 | last meaningful line 1.0 h ago (336/336 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 4.6 |  | NO-DATA: no log found |  |
| intel1 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-87511 | kv3_pc_v1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7312/7312 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-3429597 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8581 last 0.8741 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-3394334 | sle_hc0 | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-834414 | sle_sc_v1 | 3_3_place_gp | 0.7 | overflow best 0.329 last 0.329 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| intel1 | dpkit-sle_sc_v1__cl7479a5ec-4038393 | sle_sc_v1 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_stm_v1__cl27746664-872247 | sle_stm_v1 | 3_3_place_gp | 0.7 | overflow best 0.5089 last 0.5089 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-slice_station__t17-425169 | slice_station__t17 | 3_3_place_gp | 0.2 | overflow best 0.2776 last 0.2794 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-1515708 | slice_station__t24 | rtl_lint | 0.0 |  | NO-DATA: empty log |  |
| intel1 | dpkit-slice_station__t26-432634 | slice_station__t26 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t29__cl2e5c855a-416847 | slice_station__t29 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t30__clcedefe91-3622926 | slice_station__t30 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-759282 | slice_station__t31 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t41-3503975 | slice_station__t41 | 3_3_place_gp | 0.3 | overflow best 0.2493 last 0.2493 rows 9 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-slice_station__t50__cld84c9e24-3868730 | slice_station__t50 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t8-1417339 | slice_station__t8 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cl6bcaba89-510058 | slw_hc2 | 3_3_place_gp | 0.7 | last meaningful line 0.1 h ago (47/47 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_hc2__cla3497502__cl16607c7a-361873 | slw_hc2 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel1 | dpkit-slw_sc_v1__cl63e5a7a2-181032 | slw_sc_v1 | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (4467/4467 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 1.9 | last meaningful line 1.0 h ago (626/626 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | klegacy-dsfd_su_t_rxsb_c-266282 | dsfd_su_t_rxsb_c | postcts_gate_TT | 0.8 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | otc-4111630-22415 | 4111630 | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | so_3940974_ff_96394 | so_3940974_ff_96394 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| intel1 | so_3940974_tt_96394 | so_3940974_tt_96394 | merged_gds_drc | 0.3 |  | NO-DATA: empty log |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 2_1_floorplan | 0.5 | repair_Viol best 4941 last 4941 rows 204 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 2_1_floorplan | 0.9 | last meaningful line 0.3 h ago (340/340 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.8559 last 0.8577 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slice_station__t14-1853463 | slice_station__t14 | 3_3_place_gp | 0.2 | overflow best 0.4863 last 0.4863 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slice_station__t21-1487409 | slice_station__t21 | 3_4_place_resized | 0.2 | repair_Remaining best 9144 last 9144 rows 34 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slice_station__t22-2204722 | slice_station__t22 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t24__cleece78ec-2181474 | slice_station__t24 | 3_3_place_gp | 0.1 | overflow best 0.3532 last 0.3532 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slice_station__t25-1330811 | slice_station__t25 | 3_3_place_gp | 0.3 | overflow best 0.4574 last 0.4575 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-slice_station__t27-2248905 | slice_station__t27 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t29__clc7772371-2034133 | slice_station__t29 | 3_3_place_gp | 0.1 | overflow best 0.3278 last 0.3278 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slice_station__t36-1947276 | slice_station__t36 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t37-2152032 | slice_station__t37 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t38-1506152 | slice_station__t38 | 3_4_place_resized | 0.2 | repair_Remaining best 74280 last 74280 rows 88 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-slice_station__t40__clc8fb2c8c-1343929 | slice_station__t40 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t49-2284879 | slice_station__t49 | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t50__cl39451317-1195115 | slice_station__t50 | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t51-1229445 | slice_station__t51 | 3_3_place_gp | 0.3 | overflow best 0.2218 last 0.2307 rows 22 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-slice_station__t52-2327751 | slice_station__t52 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t6__cl0755c26e-1205943 | slice_station__t6 | 3_4_place_resized | 0.3 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_hc2__cla3497502__cldc737267-2501522 | slw_hc2 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 0.7 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 0.6 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | pregrt_ff_hold | 1.9 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | pregrt_ff_hold | 1.4 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | 5_1_grt | 6.5 | repair_TNS best 0 last 0 rows 3 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | 5_1_grt | 3.4 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

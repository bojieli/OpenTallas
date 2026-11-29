# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 07:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-LABEL': 1, 'YOUNG': 87, 'NO-DATA': 22, 'KEEP': 2, 'PROGRESS': 2}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-cbn_q00__cld7bf7197-965410 | cbn_q00 | tt_setup_repair_grt | 4.8 | last meaningful line 0.0 h ago (755/755 lines) | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -321.02 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 4.8 | grt rounds 2 overflow 5:44151 -> 10:32265 | GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-1562911 | glue | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-glue-2517826 | glue | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (5843/5843 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1101700 | hd_lep0N_w | 4_2_tapbal_grt | 1.0 | last meaningful line 0.5 h ago (57/80 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2251409 | hd_lep0N_w | 4_2_tapbal_grt | 0.5 | last meaningful line 0.1 h ago (46/53 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (15027/15027 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 3.5 | last meaningful line 1.5 h ago (272/1281 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3007383 | kv3_pv_v6ne | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6764/6764 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-108407 | kv3_sys_c | 5_2_route | 7.1 | drt_violations best 40175 last 40175 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | tt_setup_repair | 0.6 | repair_TNS best 1165.37 last 1165.37 rows 202 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | 4_1_cts | 0.1 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-3380973 | ot_s81sl_leaf__t12 | postcts_gate_FF | 7.8 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t27-1023569 | ot_s81sl_leaf__t27 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (1804/1804 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-2894371 | tt_ctlm | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3875/3876 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc10 | rccal_grt_place_3093252 | rccal_grt_place_3093252 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | qcr3lk-cbn-b-150-1642853 | qcr3lk-cbn-b-150 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | qcr3lk-cbnpre-b-150-1675334 | qcr3lk-cbnpre-b-150 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | qcr3lk-pile-b-150-1744075 | qcr3lk-pile-b-150 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | qcr3lk-pile-k-150-1744091 | qcr3lk-pile-k-150 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (265/266 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | pregrt_ff_hold | 3.1 | repair_TNS best 52.323 last 52.323 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t3-908207 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 1.4 | last meaningful line 0.5 h ago (620/620 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 5_1_grt | 2.6 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-2282109 | coll_core | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (380/380 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N_w-2012527 | hd_lep0N_w | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (119/119 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn-1824048 | hd_spn | 3_3_place_gp | 0.4 | overflow best 0.2518 last 0.2518 rows 2 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-hd_spn-2023917 | hd_spn | 3_2_place_iop | 0.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn_wshim_tx-2309648 | hd_spn_wshim_tx | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3284362 | hd_tile | postcts_gate_FF | 3.0 | last meaningful line 0.0 h ago (31065/31065 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-2308001 | kv3_pv_v2 | selrange | 0.3 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2497084 | kv3_pv_v6n | selrange | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-146711 | kv3_sys_c | 3_2_place_iop | 1.0 | last meaningful line 0.1 h ago (29/29 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1746345 | kv3_sys_c | 2_2_floorplan_macro | 0.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-native59-1676631 | native59 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (454/454 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-147280 | ot_s81sl_kv_leaf__t3 | tt_setup_repair | 1.0 | repair_Violations best 1212 last 1250 rows 78 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3365033 | ot_s81sl_kv_leaf__t3 | pregrt_ff_hold | 1.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 1.3 | repair_TNS best 448331 last 448331 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 1.3 | repair_TNS best 473816 last 473816 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2011975 | ot_s81sl_leaf__t17 | 2_2_floorplan_macro | 0.4 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8569/8569 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (8469/8469 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | pregrt_ff_hold | 4.3 | repair_TNS best 704388 last 704388 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-3605215 | sle_st_b_v1 | 2_2_floorplan_macro | 1.3 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2013460 | sle_su_l1 | 3_1_place_gp_skip_io | 0.4 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-3078533 | slw_fw_v3 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-2870244 | slw_st_a_v2 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (8268/8268 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3489433 | slw_st_b_v1 | 2_4_floorplan_pdn | 1.3 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2868848 | tt_ctlm | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-3016244 | tt_ctlm | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | eco2-fin-265822 | eco2-fin | 6_report | 0.9 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | rccal_cts_place_3013798 | rccal_cts_place_3013798 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | rccal_grt_stock_3011504 | rccal_grt_stock_3011504 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_2_tapbal_grt | 1.8 | last meaningful line 0.2 h ago (48/50 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1633004 | hd_lep0N_w | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1709817 | hd_lep0N_w | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-1770015 | hd_lep0N_w | 3_4_place_resized | 0.5 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_st_n3_transit-3058251 | hd_st_n3_transit | 2_4_floorplan_pdn | 0.0 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1116595 | kv3_pv | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-1548783 | kv3_pv | 3_1_place_gp_skip_io | 0.5 | overflow best 0.4437 last 0.4437 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 4.6 | last meaningful line 1.3 h ago (272/1279 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-1800193 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.1994 last 0.1994 rows 38 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 4.5 | last meaningful line 0.2 h ago (271/1275 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.6 | repair_TNS best 315720 last 315720 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t27-2016504 | ot_s81sl_leaf__t27 | 5_2_route | 4.6 | drt_violations best 5074 last 5074 rows 2 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-3331467 | sle_fe_v2 | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v1__clf58b4dfb-119759 | sle_fw_v1 | 3_3_place_gp | 1.0 | overflow best 0.1981 last 0.1981 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N_w-3711439 | hd_lep0N_w | 4_2_tapbal_grt | 1.0 | last meaningful line 0.5 h ago (46/77 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3714722 | hd_lep0N_w | 4_2_tapbal_grt | 1.0 | last meaningful line 0.5 h ago (57/72 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 2.0 | last meaningful line 0.1 h ago (11051/11051 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (11133/11133 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-3257278 | kv3_pv_v5ne | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3954/3955 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1290780 | ot_s81sl_leaf__t12 | postcts_gate_TT | 4.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1645963 | ot_s81sl_leaf__t12 | tt_setup_repair_grt | 4.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1647226 | ot_s81sl_leaf__t12 | 5_1_grt | 4.5 | last meaningful line 0.1 h ago (1999/2014 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | postcts_gate_TT | 4.9 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-357426 | tt_ctlm | tt_setup_repair | 0.5 | repair_TNS best 1255.96 last 1255.96 rows 39 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | eco2-base-1201973 | eco2-base | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | eco2-base-1655824 | eco2-base | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 6.0 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 2.4 | last meaningful line 2.3 h ago (336/336 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 5.9 |  | NO-DATA: no log found |  |
| epyc9 | rccal_grid1_1163765 | rccal_grid1_1163765 | - | 0.0 |  | NO-DATA: no log found |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (54/54 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t27-230054 | ot_s81sl_leaf__t27 | pregrt_ff_hold | 0.8 | repair_TNS best 260650 last 260650 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-2925570 | slice_station__t24 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2014/2014 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (2062/2062 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 1.2 | last meaningful line 0.2 h ago (447/447 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1837019 | svc_lo_dsdv_svc_rs_w__t1 | 1_2_yosys | 3.2 | last meaningful line 2.3 h ago (626/626 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 1.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1146600-19567 | 1146600 | - | 0.6 |  | NO-DATA: no log found |  |
| intel1 | otc-2532081-185 | 2532081 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | prd-eco-i1-3185640 | eco-i1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | pt-render-3149755 | pt-render | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | pt-render-3157668 | pt-render | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 0.8 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 0.8 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc3 | qchclec-syn_hc3 | - | 0.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-kv3_hub_Eo-3104794 | kv3_hub_Eo | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-3555813 | kv3_hub_Eo | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 3_3_place_gp | 1.8 | last meaningful line 0.2 h ago (466/466 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 3_3_place_gp | 2.2 | overflow best 0.6621 last 0.6621 rows 20 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | 3_5_place_dp | 1.8 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 1.9 | last meaningful line 0.5 h ago (669/669 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 1.8 | last meaningful line 0.5 h ago (615/615 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 1.3 | last meaningful line 0.2 h ago (650/650 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 1.6 | last meaningful line 0.3 h ago (624/624 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 3.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | pregrt_ff_hold | 2.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-3659136 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-kv3_sys_c-3604554 | kv3_sys_c | 3_3_place_gp | 1.3 | overflow best 0 last 0.0986 rows 61 | PROGRESS: overflow reached 0 |  |

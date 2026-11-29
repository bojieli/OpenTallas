# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-LABEL': 2, 'YOUNG': 178, 'NO-DATA': 13, 'KEEP': 3, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_2_tapbal_grt | 3.3 | repair_Violations best 0 last 0 rows 1 | UNSIGNABLE: 4_1_cts.json latest setup WNS -754.28 ps (< -300, gate TT >= -42); job age 3.3 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-kv3_pv_v6ne-1414565 | kv3_pv_v6ne | 5_1_grt | 5.0 | grt rounds 2 overflow 5:67358 -> 10:52942 | GRT-LABEL: DESIGN-FAIL: overflow 52942 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 6.3 | grt rounds 2 overflow 5:44151 -> 10:32265 | GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-ot-s81sl-leaf--t27-dump-1662755 | ot-s81sl-leaf--t27-dump | 3_5_place_dp | 0.0 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-glue-2517826 | glue | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1055814 | hd_lep0N_w | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2251409 | hd_lep0N_w | pregrt_ff_hold | 2.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-958305 | hd_lep0N_w | 4_2_tapbal_grt | 0.5 | last meaningful line 0.1 h ago (52/53 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 3.1 | last meaningful line 0.3 h ago (15301/15301 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3007383 | kv3_pv_v6ne | tt_setup_repair | 1.6 | repair_TNS best 847941 last 847941 rows 131 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-28865 | kv3_sys_c | tt_setup_repair | 0.9 | repair_TNS best 3460.41 last 3460.41 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-29345 | kv3_sys_c | tt_setup_repair | 0.9 | repair_TNS best 9486.51 last 9486.51 rows 21 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-3397400 | kv3_sys_c | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (1177/1177 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-952541 | kv3_sys_c | 4_1_cts | 0.5 | last meaningful line -0.0 h ago (5321/5321 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-3393563 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-947024 | ot_s81sl_kv_leaf__t4 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6550/6550 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-1229766 | ot_s81sl_leaf__t12 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.1994 last 0.1994 rows 38 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.6 | repair_TNS best 908614 last 908614 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-4165084 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8284/8284 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-42860 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8249/8249 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cldc737267-1478085 | slw_hc2 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-1425565 | tt_ctlm | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (3551/3551 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-4086249 | tt_ctlm | pregrt_ff_hold | 1.0 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc10 | dpkit-tt_ctlm-4162828 | tt_ctlm | pregrt_ff_hold | 0.9 | repair_TNS best 47132.8 last 47132.8 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 6.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-2065623 | cbf_q00 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2065634 | cbn_q00 | pregrt_ff_hold | 1.2 | repair_Violations best 58769 last 58815 rows 34 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc13 | dpkit-glue-2280295 | glue | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2864942 | hd_lep0N_w | 4_2_tapbal_grt | 0.2 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__cl9d029624-2778466 | sle_fw_v1 | 3_3_place_gp | 0.3 | overflow best 0.3971 last 0.3971 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-2845968 | sle_fw_v1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7323 last 0.7323 rows 28 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-2784361 | sle_fw_v2 | 3_3_place_gp | 0.3 | overflow best 0.0984 last 0.0984 rows 41 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2936730 | slw_fe_v1 | 3_3_place_gp | 0.1 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-slw_fw_v3-2782283 | slw_fw_v3 | 3_3_place_gp | 0.3 | overflow best 0.4799 last 0.4799 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v3-2837233 | slw_fw_v3 | 3_3_place_gp | 0.3 | overflow best 0.5028 last 0.5028 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-slw_fw_v3-2837691 | slw_fw_v3 | 3_3_place_gp | 0.3 | overflow best 0.5032 last 0.5032 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_2_route | 4.6 | drt_violations best 101705 last 101705 rows 1 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv8995e794-3243052 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3149/3149 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | 5_1_grt | 4.6 | last meaningful line 0.7 h ago (274/1294 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3170832 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (61/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.3 h ago (61/70 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.3 h ago (61/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (61/62 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (61/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | pregrt_ff_hold | 0.6 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | pregrt_ff_hold | 0.6 | repair_TNS best 81154.9 last 81154.9 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | pregrt_ff_hold | 0.6 | last meaningful line -0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | tt_setup_repair | 0.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 4_1_cts | 1.4 | last meaningful line 0.1 h ago (6013/6013 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3515887 | sle_hc0 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (394/394 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-3414667 | sle_stm_v1 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-sle_su_l0__cl086d85ba-2198122 | sle_su_l0 | postcts_gate_TT | 1.4 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t20-3041996 | slice_station__t20 | postcts_gate_FF | 0.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__clcedefe91-3186527 | slice_station__t30 | tt_setup_measure_grt | 0.4 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t7__cl362204c4-3423356 | slice_station__t7 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (8852/8852 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc1__cl3449ea95-2284613 | slw_hc1 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (7237/7237 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (4688/4688 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t3-908207 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 2.9 | last meaningful line 2.0 h ago (620/620 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | ap-ageom-kw-sle-st-b-v1--pvc5a85fd4--pv38472fb8-dump-4045273 | sle-st-b-v1--pvc5a85fd4--pv38472fb8-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | postcts_gate_TT | 4.1 | last meaningful line 0.0 h ago (545/545 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-1556364 | coll_core | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (11462/11462 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-410397 | coll_core | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (11433/11433 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-3091645 | kv3_pv | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-783387 | kv3_pv | 3_2_place_iop | 1.0 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-2308001 | kv3_pv_v2 | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2497084 | kv3_pv_v6n | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (5556/5556 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-2116109 | kv3_sys_c | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5487/5487 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-147280 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (266/268 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3365033 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.8 | last meaningful line 0.5 h ago (265/1275 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (1916/1931 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-3246859 | ot_s81sl_leaf__t27 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (1165/1165 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 5_1_grt | 2.5 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 5_1_grt | 2.3 | last meaningful line -0.0 h ago (13/13 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t7-430174 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.1 | last meaningful line 0.2 h ago (265/265 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 5_1_grt | 5.8 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v2__cl7b3062fa-2948781 | sle_stm_v2 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (622/622 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-1536630 | sle_su_l1 | pregrt_ff_hold | 0.8 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-373285 | sle_su_l1 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1406527 | slw_fw_v3 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4924/4924 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-slw_sc_v3-1859347 | slw_sc_v3 | 3_2_place_iop | 0.7 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-1346444 | slw_st_b_v1 | 1_2_yosys | 0.8 | last meaningful line 0.2 h ago (3595/3595 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-2884302 | slw_st_b_v1 | 1_2_yosys | 0.4 | last meaningful line -0.0 h ago (421/421 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3900330 | slw_st_b_v1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (20/20 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_stm_v1__cle34a73c3-683573 | slw_stm_v1 | 3_3_place_gp | 1.0 | overflow best 0.0994 last 0.0994 rows 44 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-tt_ctlm-2868848 | tt_ctlm | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-3016244 | tt_ctlm | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-362321 | tt_ctlm | 3_2_place_iop | 1.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4043870-28968 | 4043870 | gen_lint_check | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3174/3174 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_host_n-381741 | hd_host_n | 5_2_route | 1.1 | drt_violations best 3930 last 3930 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N-2873338 | hd_lep0N | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-2746355 | hd_lep0N_w | 4_2_tapbal_grt | 0.4 | last meaningful line 0.0 h ago (44/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3511752 | hd_lep0N_w | tt_setup_repair | 1.4 | repair_TNS best 15678.4 last 15678.4 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-3733554 | hd_lep0N_w | 4_2_tapbal_grt | 1.3 | last meaningful line 1.0 h ago (46/72 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3735163 | hd_lep0N_w | tt_setup_repair | 1.3 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-hd_st_n3_transit-138348 | hd_st_n3_transit | 5_2_route | 1.1 | last meaningful line 0.0 h ago (229/230 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_st_n3_turn-140180 | hd_st_n3_turn | 5_2_route | 1.1 | last meaningful line 0.0 h ago (235/236 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2526384 | kv3_pv | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7631 last 0.7954 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | tt_setup_repair | 1.0 | repair_TNS best 483.04 last 483.04 rows 158 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | tt_setup_repair | 0.9 | repair_TNS best 3181.21 last 3181.21 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 6.1 | last meaningful line 2.8 h ago (272/1282 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | 5_1_grt | 6.0 | last meaningful line 0.1 h ago (1567/1591 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | 5_1_grt | 3.1 | last meaningful line 0.2 h ago (271/1280 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-948162 | ot_s81sl_leaf__t12 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (8299/8299 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc1__cl22c1ff36__pve230954c-2903018 | sle_hc1 | synth_odb_v | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (5345/5345 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-3074500 | sle_st_b_v2 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-2207971 | slw_hc1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.1704 last 0.1704 rows 49 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6493/6493 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | 4_1_cts | 0.5 | last meaningful line 0.2 h ago (5065/5065 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-3098191 | slw_st_b_v2 | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v2__pvc2ec5bfb-2233045 | slw_st_b_v2 | 2_1_floorplan | 0.5 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-2836659 | slw_stm_v2 | 2_1_floorplan | 0.3 | repair_Viol best 467 last 467 rows 145 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-2300852 | slw_stm_v2 | 3_3_place_gp | 0.5 | overflow best 0.5065 last 0.5065 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_su_l0__cl1e5219ea-2125703 | slw_su_l0 | pregrt_ff_hold | 0.5 | repair_TNS best 40312.9 last 40312.9 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_su_l0__cl76fb247e-2116129 | slw_su_l0 | pregrt_ff_hold | 0.5 | repair_TNS best 35238.2 last 35238.2 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | so_3796780_ff_22975 | so_3796780_ff_22975 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_3796780_tt_22975 | so_3796780_tt_22975 | signoff | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-bk_sel__t2-3613803 | bk_sel__t2 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3711439 | hd_lep0N_w | 5_1_grt | 2.5 | last meaningful line 0.4 h ago (255/1265 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N_w-3714722 | hd_lep0N_w | 4_2_tapbal_grt | 2.5 | last meaningful line 2.0 h ago (57/119 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_tile-1998332 | hd_tile | 5_2_route | 1.0 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_tile-1999072 | hd_tile | 5_2_route | 1.0 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 3.5 | last meaningful line 0.4 h ago (11135/11135 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 4.8 | last meaningful line 0.1 h ago (11178/11178 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-1485157 | kv3_pv_v5ne | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8461/8461 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-1485493 | kv3_pv_v5ne | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (8381/8381 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | pregrt_ff_hold | 1.7 | repair_Violations best 5066 last 5069 rows 65 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 1.7 | repair_TNS best 928504 last 928504 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | postcts_gate_FF | 6.4 | last meaningful line -0.0 h ago (76951/76951 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-2768467 | sle_hc0 | 3_3_place_gp | 0.6 | overflow best 0.2106 last 0.2106 rows 45 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-sle_hc1__cl22c1ff36__pve289215f-3540125 | sle_hc1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (405/405 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_stm_v2__cl55be2264-3455139 | sle_stm_v2 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (616/616 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-3413353 | tt_ctlm | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3732/3732 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-357426 | tt_ctlm | postcts_gate_TT | 2.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 7.5 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 3.9 | last meaningful line 3.8 h ago (336/336 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 7.3 |  | NO-DATA: no log found |  |
| intel1 | dpkit-hd_lep0N-1518421 | hd_lep0N | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-153520 | hd_lep0N | 3_3_place_gp | 1.0 | overflow best 0.4915 last 0.4915 rows 23 | YOUNG: stage 0.7 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-311417 | hd_lep0N | 3_3_place_gp | 0.9 | overflow best 0.1593 last 0.5681 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| intel1 | dpkit-hd_lep0N_w-1331141 | hd_lep0N_w | 3_3_place_gp | 0.4 | overflow best 0.4941 last 0.4941 rows 26 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (8298/8298 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t27-230054 | ot_s81sl_leaf__t27 | tt_setup_repair_grt | 2.3 | repair_Viol best 65 last 65 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-320198 | sle_st_b_v1 | 3_3_place_gp | 0.9 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-2925570 | slice_station__t24 | postcts_gate_TT | 1.7 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 2.7 | last meaningful line 1.0 h ago (683/683 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (4203/4203 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-26848 | tt_ctlm | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (3870/3870 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 2.9 |  | NO-DATA: no log found |  |
| intel1 | otc-1328439-29948 | 1328439 | - | 0.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1770316-16852 | 1770316 | - | 0.2 |  | NO-DATA: no log found |  |
| intel1 | prd-eco-i1-3185640 | eco-i1 | 5_2_route | 1.6 | last meaningful line 0.1 h ago (251/252 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 2.3 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 2.3 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc3 | qchclec-syn_hc3 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (61/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-1746937 | col_h9_r0_p5__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (3340/3340 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1763591 | col_h9_r0_p5__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3303/3303 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3214/3214 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2877352 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (3130/3130 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvf71da13a-1774706 | col_h9_r0_p5__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (3336/3336 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-hd_mesh-1211567 | hd_mesh | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (6153/6153 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-3104794 | kv3_hub_Eo | 3_4_place_resized | 1.6 | last meaningful line 0.3 h ago (327/327 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Eo-3555813 | kv3_hub_Eo | 3_4_place_resized | 1.6 | last meaningful line 0.2 h ago (328/328 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 3_4_place_resized | 3.3 | last meaningful line 0.2 h ago (559/559 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 3_4_place_resized | 3.7 | last meaningful line 0.5 h ago (581/581 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-50333 | kv3_pc_v1 | 3_5_place_dp | 3.3 | last meaningful line 0.1 h ago (115/115 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-4146768 | sle_hc0 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-2181579 | sle_hc1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (396/396 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (4853/4853 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5803/5803 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-2481349 | sle_st_b_v2 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | pregrt_ff_hold | 0.6 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel2 | dpkit-slice_station__t23-1731730 | slice_station__t23 | tt_setup_repair_grt | 0.6 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t30__cl6a190133-2017914 | slice_station__t30 | tt_setup_repair_grt | 0.5 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5612/5613 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5464/5464 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (9375/9375 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 3.4 | last meaningful line 2.0 h ago (669/669 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 3.3 | last meaningful line 2.0 h ago (615/615 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 2.8 | last meaningful line 1.5 h ago (650/650 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 3.1 | last meaningful line 1.8 h ago (624/624 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 4.6 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | 5_1_grt | 4.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-glue-3417018 | glue | tt_setup_repair | 1.3 | repair_TNS best 0 last 0 rows 413 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-hd_lep0N_w-1101700 | hd_lep0N_w | 4_2_tapbal_grt | 2.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-hd_lep0N_w-166094 | hd_lep0N_w | 4_2_tapbal_grt | 0.8 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-hd_st_n4-858984 | hd_st_n4 | 5_1_grt | 0.5 | repair_TNS best 0 last 0 rows 18 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-hd_st_n4-904983 | hd_st_n4 | 5_1_grt | 0.5 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-tt_ctlm-2894371 | tt_ctlm | 5_1_grt | 1.7 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-tt_ctlm-4163873 | tt_ctlm | tt_setup_repair | 0.9 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | tt_setup_repair | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | 5_1_grt | 0.6 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-cbx_q10__cl89936551-257553 | cbx_q10 | 5_1_grt | 1.1 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 2.8 | grt_overflow best 0 last 2 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-2870244 | slw_st_a_v2 | 5_1_grt | 1.6 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3394602 | slw_su_l1 | 5_1_grt | 1.4 | grt_overflow best 0 last 223 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | 5_1_grt | 1.7 | repair_TNS best 0 last 0 rows 17 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

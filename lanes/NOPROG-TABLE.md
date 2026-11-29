# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-11-29 09:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'GRT-LABEL': 8, 'YOUNG': 162, 'NO-DATA': 10, 'KEEP': 3, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-hd_lep0N-1767731 | hd_lep0N | 4_2_tapbal_grt | 3.8 | repair_Violations best 0 last 0 rows 10 | UNSIGNABLE: 4_1_cts.json latest setup WNS -754.28 ps (< -300, gate TT >= -42); job age 3.8 h | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t3-2102683 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:7946 -> 10:5290 | GRT-LABEL: DESIGN-FAIL: overflow 5290 at round 10 > 1000 |  |
| epyc7 | dpkit-cbx_q10__cl89936551-257553 | cbx_q10 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:1659 -> 10:1506 | GRT-LABEL: DESIGN-FAIL: overflow 1506 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-147280 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 3.0 | grt rounds 2 overflow 5:10452 -> 10:5843 | GRT-LABEL: DESIGN-FAIL: overflow 5843 at round 10 > 1000 |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-3365033 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:9421 -> 10:5773 | GRT-LABEL: DESIGN-FAIL: overflow 5773 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-373285 | sle_su_l1 | 5_1_grt | 1.6 | grt rounds 2 overflow 5:27416 -> 10:4060 | GRT-LABEL: DESIGN-FAIL: overflow 4060 at round 10 > 1000 |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-629280 | sle_su_l1 | 5_1_grt | 1.5 | grt rounds 2 overflow 5:27416 -> 10:4060 | GRT-LABEL: DESIGN-FAIL: overflow 4060 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4e-2035196 | kv3_pv_v4e | 5_1_grt | 6.6 | grt rounds 2 overflow 5:119689 -> 10:96366 | GRT-LABEL: DESIGN-FAIL: overflow 96366 at round 10 > 1000 |  |
| epyc9 | dpkit-slw_su_c__cl19bb38ef-980616 | slw_su_c | 5_1_grt | 6.8 | grt rounds 2 overflow 5:44151 -> 10:32265 | GRT-LABEL: DESIGN-FAIL: overflow 32265 at round 10 > 1000 |  |
| epyc10 | dpkit-glue-3417018 | glue | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-1055814 | hd_lep0N_w | pregrt_ff_hold | 0.9 | repair_TNS best 19736 last 19736 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_w-1101700 | hd_lep0N_w | pregrt_ff_hold | 3.0 | repair_TNS best 16401 last 16401 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-hd_lep0N_w-166094 | hd_lep0N_w | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (256/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-2251409 | hd_lep0N_w | 5_1_grt | 2.5 | last meaningful line 0.3 h ago (256/1264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-958305 | hd_lep0N_w | hold_gate | 1.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-4079002 | kv3_pv_v1n | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (15380/15380 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3007383 | kv3_pv_v6ne | tt_setup_repair | 2.1 | repair_TNS best 703017 last 703017 rows 282 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-kv3_sys_c-28865 | kv3_sys_c | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (1177/1177 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-3397400 | kv3_sys_c | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (2299/2911 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-952541 | kv3_sys_c | tt_setup_repair | 1.0 | repair_Viol best 44 last 44 rows 9 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-3393563 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 1.8 | repair_Remaining best 280401 last 280401 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t4-947024 | ot_s81sl_kv_leaf__t4 | pregrt_ff_hold | 1.0 | repair_TNS best 475733 last 475733 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-2917282 | ot_s81sl_leaf__t12 | pregrt_ff_hold | 2.1 | repair_TNS best 908614 last 908614 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-4165084 | ot_s81sl_leaf__t12 | tt_setup_repair | 1.4 | repair_Viol best 269 last 269 rows 17 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t12-42860 | ot_s81sl_leaf__t12 | tt_setup_repair | 1.4 | repair_Viol best 507 last 507 rows 2 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cldc737267-1478085 | slw_hc2 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-tt_ctlm-1425565 | tt_ctlm | tt_setup_repair | 0.7 | repair_TNS best 112.723 last 112.723 rows 89 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-tt_ctlm-4162828 | tt_ctlm | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (2448/2462 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | lecguide-hdm_C2 | lecguide-hdm_C2 | - | 7.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q00__cld7bf7197-2065634 | cbn_q00 | pregrt_ff_hold | 1.7 | repair_Violations best 58598 last 58621 rows 121 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2864942 | hd_lep0N_w | 4_2_tapbal_grt | 0.7 | last meaningful line 0.1 h ago (76/77 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_fw_v1__clf58b4dfb-2845968 | sle_fw_v1 | 3_4_place_resized | 0.8 | last meaningful line 0.1 h ago (374/374 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-2936730 | slw_fe_v1 | 3_5_place_dp | 0.6 | last meaningful line 0.1 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3735146 | col_h10_r2__t1 | 5_2_route | 5.1 | drt_violations best 21496 last 21496 rows 2 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pv8995e794-3243052 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3736129 | col_h9_r0_p5__t1 | 5_1_grt | 5.1 | last meaningful line 1.2 h ago (274/1305 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3170832 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (61/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-2975701 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.5 h ago (61/83 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-2975665 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.8 h ago (61/80 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2978630 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.8 h ago (61/79 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3234175 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.5 h ago (61/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-3183234 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.5 h ago (61/76 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3247050 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.3 h ago (61/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-2997932 | col_h9_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 77174.7 last 77174.7 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-3015901 | col_h9_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 81154.9 last 81154.9 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3012383 | col_h9_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 98437.8 last 98437.8 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-3011776 | col_h9_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 96464.3 last 96464.3 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3014314 | col_h9_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 78690 last 78690 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-coll_ftc-2263125 | coll_ftc | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (1842/1895 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | dpkit-sle_fe_v1__cl1cbb7497-2226468 | sle_fe_v1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (6151/6151 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-3515887 | sle_hc0 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-sle_sc_v1__cl7479a5ec-2227792 | sle_sc_v1 | 5_1_grt | 1.9 | repair_Remaining best 300962 last 300962 rows 121 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-sle_stm_v1__cl27746664-3414667 | sle_stm_v1 | 3_3_place_gp | 0.7 | overflow best 0.209 last 0.209 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc2 | dpkit-sle_su_l0__cl086d85ba-2198122 | sle_su_l0 | 5_2_route | 1.9 | last meaningful line 0.0 h ago (130/130 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t20-3041996 | slice_station__t20 | 5_2_route | 1.1 | drt_violations best 3430 last 3430 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc2 | dpkit-slice_station__t29__clc7772371-3039739 | slice_station__t29 | postcts_gate_FF | 1.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | dpkit-slice_station__t30__clcedefe91-3186527 | slice_station__t30 | 5_2_route | 0.9 | drt_violations best 2609 last 2609 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc2 | dpkit-slice_station__t7__cl362204c4-3423356 | slice_station__t7 | 5_2_route | 0.7 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc0__cl1bc59e1c-2214825 | slw_hc0 | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (8906/8906 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc1__cl3449ea95-2284613 | slw_hc1 | 4_1_cts | 1.8 | last meaningful line 0.1 h ago (7277/7277 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc2 | dpkit-slw_hc2__cl6bcaba89-3328113 | slw_hc2 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (4919/4920 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-2308013 | slw_sc_v1 | 5_1_grt | 1.8 | repair_Remaining best 344629 last 344629 rows 83 | YOUNG: stage 0.7 h < 1 h |  |
| epyc2 | dpkit-svc_lo_dsdv_svc_rs__t3-908207 | svc_lo_dsdv_svc_rs__t3 | 1_2_yosys | 3.4 | last meaningful line 2.5 h ago (620/620 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-20434 | col_h9_r2__t1 | 5_2_route | 4.6 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-1556364 | coll_core | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (11591/11591 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-coll_core-410397 | coll_core | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (11765/11765 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-262229 | hd_lep0N | 1_2_yosys | 0.3 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-hd_lep0N-378706 | hd_lep0N | 1_2_yosys | 0.3 | last meaningful line 0.1 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-3091645 | kv3_pv | 3_1_place_gp_skip_io | 0.8 | overflow best 0.1096 last 0.1096 rows 42 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv-573942 | kv3_pv | selrange | 0.2 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-783387 | kv3_pv | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6n-2497084 | kv3_pv_v6n | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1931418 | kv3_sys_c | tt_setup_repair | 1.2 | repair_Violations best 75 last 75 rows 7 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-kv3_sys_c-2116109 | kv3_sys_c | tt_setup_repair | 1.1 | repair_Viol best 56 last 56 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3373163 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 3.3 | last meaningful line 0.5 h ago (1304/1808 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t4-3440560 | ot_s81sl_kv_leaf__t4 | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (1916/1947 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t27-3246859 | ot_s81sl_leaf__t27 | 3_5_place_dp | 0.8 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-143724 | ot_s81sl_leaf__t33 | 5_1_grt | 3.0 | last meaningful line 0.2 h ago (271/1279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t33-588104 | ot_s81sl_leaf__t33 | 5_1_grt | 2.8 | last meaningful line 0.2 h ago (271/1278 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t7-430174 | ot_s81sl_leaf__t7 | 3_4_place_resized | 1.6 | last meaningful line 0.1 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-441653 | sle_ctl | 5_1_grt | 6.3 | last meaningful line 0.5 h ago (295/1302 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fe_v1__cl8210183c-462898 | sle_fe_v1 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (7896/7896 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-484866 | sle_st_b_v1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (9219/9219 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_stm_v2__cl7b3062fa-2948781 | sle_stm_v2 | 3_3_place_gp | 0.9 | overflow best 0.4018 last 0.4018 rows 22 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-1536630 | sle_su_l1 | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (247/1252 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1406527 | slw_fw_v3 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (5000/5000 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-slw_sc_v3-1859347 | slw_sc_v3 | 3_3_place_gp | 1.2 | overflow best 0.0984 last 0.0984 rows 52 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-slw_st_a_v2__clf4365a62-2870244 | slw_st_a_v2 | tt_setup_repair_grt | 2.1 | last meaningful line 0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pvffd43fdc-1346444 | slw_st_b_v1 | 3_3_place_gp | 1.3 | overflow best 0.4723 last 0.4723 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-2884302 | slw_st_b_v1 | 3_3_place_gp | 0.9 | overflow best 0.6554 last 0.6554 rows 23 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-slw_st_b_v1__cle6023ec2-3900330 | slw_st_b_v1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5420/5420 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_l1__cla2a78701-3394602 | slw_su_l1 | 5_1_grt | 1.9 | last meaningful line 0.2 h ago (1669/1707 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-362321 | tt_ctlm | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2775012 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 0.8 | last meaningful line 0.3 h ago (62/71 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-hd_host_n-381741 | hd_host_n | abstract_exact | 1.6 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N-2873338 | hd_lep0N | 3_3_place_gp | 0.8 | overflow best 0.2331 last 0.2331 rows 39 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-hd_lep0N_w-2746355 | hd_lep0N_w | 4_2_tapbal_grt | 0.9 | last meaningful line 0.5 h ago (46/56 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3733554 | hd_lep0N_w | 4_2_tapbal_grt | 1.8 | last meaningful line 1.5 h ago (46/81 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-hd_lep0N_w-3735163 | hd_lep0N_w | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (183/183 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-hd_st_n3_transit-138348 | hd_st_n3_transit | 5_2_route | 1.6 | drt_violations best 9151 last 9151 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-hd_st_n3_turn-140180 | hd_st_n3_turn | 5_2_route | 1.6 | drt_violations best 9635 last 9635 rows 1 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-kv3_pv-2526384 | kv3_pv | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2375680 | ot_s81sl_leaf__t12 | postcts_gate_TT | 6.5 | last meaningful line 0.0 h ago (27/27 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-2391354 | ot_s81sl_leaf__t12 | 5_1_grt | 3.6 | repair_Remaining best 117803 last 117803 rows 207 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t12-948162 | ot_s81sl_leaf__t12 | tt_setup_repair | 1.4 | repair_TNS best 252.727 last 252.727 rows 664 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-sle_hc1__cl22c1ff36__pve230954c-2903018 | sle_hc1 | 3_3_place_gp | 0.8 | overflow best 0.3003 last 0.5939 rows 104 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-2228813 | sle_hc2 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5432/5432 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_b_v2__cl14c98df5__pv41c959f3-3074500 | sle_st_b_v2 | 3_3_place_gp | 0.8 | overflow best 0.6461 last 0.6461 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_hc1__cl68f9248e__cle683a076-2207971 | slw_hc1 | 3_3_place_gp | 1.0 | overflow best 0.2983 last 0.3615 rows 122 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pv6c2c33ed-2246319 | slw_hc3 | 4_1_cts | 1.0 | last meaningful line 0.2 h ago (6496/6496 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__cld86a7ad4__pvfd488b8f-2245993 | slw_hc3 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (5121/5121 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_st_b_v2__pva66d0f22__pvb80e2003-3098191 | slw_st_b_v2 | 3_3_place_gp | 0.8 | overflow best 0.6522 last 0.6522 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-slw_st_b_v2__pvc2ec5bfb-2233045 | slw_st_b_v2 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v2__cl1ca9c415-2836659 | slw_stm_v2 | 3_3_place_gp | 0.8 | overflow best 0.1321 last 0.1321 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-slw_stm_v2__cl9beb65e6-2300852 | slw_stm_v2 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l0__cl1e5219ea-2125703 | slw_su_l0 | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (184/196 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_l0__cl76fb247e-2116129 | slw_su_l0 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-3613803 | bk_sel__t2 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (6103/6103 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_tile-1998332 | hd_tile | 5_2_route | 1.5 | drt_violations best 1241 last 1241 rows 2 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-hd_tile-1999072 | hd_tile | 5_2_route | 1.5 | drt_violations best 1453 last 1453 rows 2 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4-1854320 | kv3_pv_v4 | 4_1_cts | 4.0 | last meaningful line 0.8 h ago (11136/11136 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4-3477702 | kv3_pv_v4 | 4_1_cts | 5.3 | last meaningful line 0.6 h ago (11178/11178 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-1485157 | kv3_pv_v5ne | tt_setup_repair | 1.8 | repair_TNS best 544398 last 544398 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-1485493 | kv3_pv_v5ne | tt_setup_repair | 1.8 | repair_TNS best 375725 last 375725 rows 33 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t3-932262 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 2.2 | last meaningful line 0.2 h ago (266/1271 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-946280 | ot_s81sl_leaf__t12 | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_fw_v1__clf58b4dfb-947139 | sle_fw_v1 | postcts_gate_FF | 6.9 | last meaningful line 0.3 h ago (111501/111501 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_hc1__cl22c1ff36__pve289215f-3540125 | sle_hc1 | 3_3_place_gp | 0.6 | overflow best 0.2993 last 0.5953 rows 175 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-sle_stm_v2__cl55be2264-3455139 | sle_stm_v2 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-tt_ctlm-3413353 | tt_ctlm | tt_setup_repair | 0.7 | repair_Viol best 747 last 747 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | lecguide-hdm_C | lecguide-hdm_C | - | 8.0 |  | NO-DATA: no log found |  |
| epyc9 | lecguide-hds_N | lecguide-hds_N | 1_2_yosys | 4.4 | last meaningful line 4.3 h ago (336/336 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | lecguide-hds_S | lecguide-hds_S | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | pt-f2-planned-3281879 | pt-f2-planned | - | 7.9 |  | NO-DATA: no log found |  |
| intel1 | dpkit-hd_lep0N-1518421 | hd_lep0N | 3_3_place_gp | 0.8 | overflow best 0.5459 last 0.5459 rows 17 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-hd_lep0N-153520 | hd_lep0N | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N-311417 | hd_lep0N | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2321754 | hd_lep0N_w | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (3180/3180 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-hd_lep0N_w-2494287 | hd_lep0N_w | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (3067/3068 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel1 | dpkit-ot_s81sl_leaf__t12-1928725 | ot_s81sl_leaf__t12 | 4_1_cts | 2.5 | last meaningful line 0.1 h ago (8540/8540 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel1 | dpkit-sle_st_b_v1__pvc5a85fd4__pv38472fb8-320198 | sle_st_b_v1 | 3_3_place_gp | 1.4 | overflow best 0.2399 last 0.2399 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| intel1 | dpkit-slice_station__t24__cl64811a5d-2925570 | slice_station__t24 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-slice_station__t31-2926790 | slice_station__t31 | postcts_gate_TT | 2.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-svc_lo_dsdv_svc_rs__t6-1875660 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 3.2 | last meaningful line 1.5 h ago (683/683 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-22861 | tt_ctlm | pregrt_ff_hold | 1.6 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| intel1 | dpkit-tt_ctlm-2572690 | tt_ctlm | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | dpkit-tt_ctlm-26848 | tt_ctlm | tt_setup_repair | 1.5 | repair_TNS best 211.67 last 211.67 rows 62 | YOUNG: stage 0.2 h < 1 h |  |
| intel1 | eco2-base-441477 | eco2-base | - | 3.4 |  | NO-DATA: no log found |  |
| intel1 | otc-1328439-29948 | 1328439 | - | 0.9 |  | NO-DATA: no log found |  |
| intel1 | otc-1770316-16852 | 1770316 | - | 0.7 |  | NO-DATA: no log found |  |
| intel1 | prd-eco-i1-3185640 | eco-i1 | 5_2_route | 2.1 | drt_violations best 20569 last 20569 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel1 | qchclec-hc0-05696 | qchclec-hc0 | - | 2.8 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc0 | qchclec-syn_hc0 | - | 2.8 |  | NO-DATA: no log found |  |
| intel1 | qchclec-syn_hc3 | qchclec-syn_hc3 | - | 2.8 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1271419 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.3 h ago (60/72 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-1279291 | col_h10_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 57363.5 last 57363.5 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1869858 | col_h10_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 24378.3 last 24378.3 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-1746937 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-1763591 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-2192912 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.3 h ago (62/68 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2877352 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 0.9 | last meaningful line 0.1 h ago (62/65 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvf71da13a-1774706 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 1.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1766228 | col_h9_r2__t1 | pregrt_ff_hold | 1.1 | repair_TNS best 93124.2 last 93124.2 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-hd_mesh-1211567 | hd_mesh | pregrt_ff_hold | 1.1 | repair_TNS best 588899 last 588899 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-kv3_hub_Eo-3555813 | kv3_hub_Eo | 3_5_place_dp | 2.1 | last meaningful line 0.2 h ago (121/121 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-139545 | kv3_hub_Wi | 3_5_place_dp | 3.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2738002 | kv3_hub_Wi | 3_5_place_dp | 4.2 | last meaningful line 0.1 h ago (130/130 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-3018790 | kv3_pc_v1 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-sle_hc1__cl7d360508__pv77c16c8a-2181579 | sle_hc1 | 3_3_place_gp | 1.0 | overflow best 0.2984 last 0.3145 rows 145 | YOUNG: stage 0.6 h < 1 h |  |
| intel2 | dpkit-sle_hc2__clcc5e3e61-1124250 | sle_hc2 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (4903/4903 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_sc_v1__cl115da35f-1181028 | sle_sc_v1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5883/5883 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-sle_st_b_v2__cl14c98df5__pvcd986c42-2481349 | sle_st_b_v2 | 3_3_place_gp | 1.0 | overflow best 0.1238 last 0.1238 rows 43 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-slice_station__t23-1731730 | slice_station__t23 | 5_2_route | 1.1 | last meaningful line 0.0 h ago (221/222 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-slice_station__t30__cl6a190133-2017914 | slice_station__t30 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (222/223 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_hc1__cl68f9248e__cl144ee7b3-1173855 | slw_hc1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (5717/5717 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-1202538 | slw_sc_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (5544/5544 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-slw_stm_v3-1232052 | slw_stm_v3 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (9452/9452 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t1-3846809 | svc_lo_dsdv_svc_rs__t1 | 1_2_yosys | 3.9 | last meaningful line 2.5 h ago (669/669 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t2-4191799 | svc_lo_dsdv_svc_rs__t2 | 1_2_yosys | 3.8 | last meaningful line 2.5 h ago (615/615 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t4-2269158 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 3.3 | last meaningful line 2.0 h ago (650/650 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-svc_lo_dsdv_svc_rs__t5-1093439 | svc_lo_dsdv_svc_rs__t5 | 1_2_yosys | 3.6 | last meaningful line 2.3 h ago (624/624 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-3739071 | col_h9_r2__t1 | 5_2_route | 5.1 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-4169340 | col_h9_r2__t1 | tt_setup_repair_grt | 4.6 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1246850 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-glue-2517826 | glue | 5_1_grt | 2.3 | repair_TNS best 0 last 0 rows 124 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-kv3_sys_c-29345 | kv3_sys_c | 5_1_grt | 1.4 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-tt_ctlm-2894371 | tt_ctlm | tt_setup_repair_grt | 2.2 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-tt_ctlm-4086249 | tt_ctlm | 5_1_grt | 1.5 | repair_TNS best 0 last 0 rows 12 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-tt_ctlm-4163873 | tt_ctlm | 5_1_grt | 1.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-cbf_q00__cl1b5a6458-2065623 | cbf_q00 | 5_1_grt | 1.7 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-slice_station__t36-2222448 | slice_station__t36 | 5_1_grt | 1.9 | repair_TNS best 0 last 0 rows 14 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-slice_station__t41-2227140 | slice_station__t41 | 5_1_grt | 1.9 | repair_TNS best 0 last 0 rows 2 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-hd_lep0N_w-3511752 | hd_lep0N_w | 5_1_grt | 1.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-kv3_pv-506239 | kv3_pv | tt_setup_repair | 1.5 | repair_TNS best 0 last 0 rows 397 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-kv3_pv-905159 | kv3_pv | tt_setup_repair | 1.4 | repair_TNS best 0 last 0 rows 260 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-hd_lep0N_w-3714722 | hd_lep0N_w | 4_2_tapbal_grt | 3.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-slice_station__t14-1827605 | slice_station__t14 | 5_1_grt | 1.1 | repair_TNS best 0 last 0 rows 5 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |

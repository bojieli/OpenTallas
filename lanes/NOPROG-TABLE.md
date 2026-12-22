# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 00:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'YOUNG': 24, 'NO-DATA': 17, 'KEEP': 16, 'PROGRESS': 19}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 40.3 | drt_violations best 1270 last 5078 rows 39 | before-window best 1270, window best 5078 | NO-PROGRESS: drt_violations best 5078 vs 1270 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-267-1220 decides; |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 67.1 | last meaningful line 30.0 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 30.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3788632 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.5 | overflow best 0.8552 last 0.8735 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 53.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 2.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v7-682008 | kv3_hgi_v7 | 5_2_route | 2.4 | drt_violations best 130266 last 130266 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v1n-3372119 | kv3_pv_v1n | 2_1_floorplan | 0.5 | last meaningful line 0.2 h ago (401/401 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3653608 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_1_floorplan | 0.3 | repair_Viol best 4029 last 4029 rows 646 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 6.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 43.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3966456-27900 | 3966456 | landing | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1242312 | s2eco-dp_ot_s81sl_leaf__t8 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 6.3 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | 5_2_route | 0.8 | last meaningful line 0.1 h ago (424/424 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2050281 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.5 | overflow best 0.3028 last 0.5866 rows 61 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_4_place_resized | 0.9 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 0.8 | overflow best 0.8777 last 0.8794 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 0.8 | overflow best 0.6364 last 0.6364 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 67.3 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 5.5 | last meaningful line 5.3 h ago (5/5 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 5.5 |  | NO-DATA: no log found |  |
| epyc14 | priceless_archimedes | priceless_archimedes | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 4.0 | last meaningful line 4.0 h ago (6/6 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | s81columns1221_p6B_eco | s81columns1221_p6B_eco | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3770383 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (2509/3518 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | s81columns1221_p6A_eco | s81columns1221_p6A_eco | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 6.3 | last meaningful line 0.8 h ago (13/13 lines) | YOUNG: evidence 6.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3380568 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.2 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3229190 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 1.3 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 4.0 | overflow best 0.3056 last 0.6106 rows 149 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-2622163 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 4.1 | overflow best 0.2972 last 0.5869 rows 156 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-2662561 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 4.1 | overflow best 0.3026 last 0.4467 rows 163 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 4.1 | overflow best 0.2978 last 0.4017 rows 169 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_C__t1-1349087 | s2eco-dp_dsdv_slice_lepe_nh_mus_C__t1 | - | 4.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-3015642 | s2eco-dp_ot_s81sl_leaf__t61 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3944361-16884 | 3944361 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3953136-18884 | 3953136 | landing | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3152960-21595 | 3152960 | shorts | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-3196724 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2585606 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2975243 | s2eco-dp_col_h9_r2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408-ins | s2eco-dp_col_h10_r0_p1__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-3448807-ins | s2eco-dp_col_h9_r0_p3__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv63f488e9-3910870 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3596051-2340 | 3596051 | merged_37 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 38.9 | last meaningful line 24.2 h ago (361/1382 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 40.2 | last meaningful line 19.2 h ago (1513/2534 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | otc-3637790-13888 | 3637790 | run | 26.0 | last meaningful line 8.5 h ago (2/2 lines) | PROGRESS: computing (1 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 10.5 | last meaningful line 10.3 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 10.33 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 10.5 | last meaningful line 10.3 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 10.33 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 11.4 | last meaningful line 11.3 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 11.28 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 21.8 | last meaningful line 3.0 h ago (16025/16025 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 7.1 | drt_violations best 226404 last 226404 rows 1 | before-window best 226404, window best 226404 | PROGRESS: drt_violations: active iteration at 77391 < best completed total 226404 (in-iter |  |
| epyc9 | s81columns1221_armB11_drt | s81columns1221_armB11_drt | otrun | 6.2 | last meaningful line 6.0 h ago (6/6 lines) | PROGRESS: computing (31.62 cores), quiet 6.03 h < 12 h: silence is not a stall while the C |  |
| epyc9 | s81columns1221_armP11_drt | s81columns1221_armP11_drt | otrun | 6.1 | last meaningful line 6.0 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

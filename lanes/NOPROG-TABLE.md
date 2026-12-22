# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 00:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 2, 'NO-DATA': 18, 'YOUNG': 26, 'KEEP': 17, 'PROGRESS': 15}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 39.6 | drt_violations best 1270 last 6250 rows 38 | before-window best 1270, window best 6250 | R5 iteration 35 report: 7380 of | DRT-BOX-STALL: iteration 35 report: 7380 of 7380 markers inside one 100 um box at x2300 y350 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 66.3 | last meaningful line 64.5 h ago (3606/3606 lines) | NO-PROGRESS: no new non-iteration log line for 64.5 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 52.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-3637790-13888 | 3637790 | merged_0 | 25.3 | last meaningful line 0.1 h ago (280/280 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kv3_hgi_v7-682008 | kv3_hgi_v7 | 5_2_route | 1.7 | drt_violations best 130266 last 130266 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 5.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2950151-17801 | 2950151 | gen_lint_yosys | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 43.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1242312 | s2eco-dp_ot_s81sl_leaf__t8 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 5.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t7-1641412 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-1851872 | dsdv_slice_iq_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1748515 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 2_1_floorplan | 0.1 | repair_Viol best 9633 last 9633 rows 512 | YOUNG: stage 0.0 h < 1 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1794191 | svc_hi_dsdv_svc_rs__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6-1794351 | svc_hi_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (398/398 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 66.6 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 4.8 | last meaningful line 4.5 h ago (5/5 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 4.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1838580-14716 | 1838580 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 3.3 | last meaningful line 3.3 h ago (6/6 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | s81columns1221_p6B_eco | s81columns1221_p6B_eco | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-3770383 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (2373/2373 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-canary-194697 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | s81columns1221_armV11_drt | s81columns1221_armV11_drt | otrun | 5.4 | last meaningful line 5.3 h ago (6/6 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | s81columns1221_p6A_eco | s81columns1221_p6A_eco | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 5.5 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 5.6 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3380568 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 6.4 | drt_violations best 226404 last 226404 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-3229190 | dsdv_slice_c1x_C__t9 | sdc_lint | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.3 | overflow best 0.3064 last 0.337 rows 104 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-2622163 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 3.3 | overflow best 0.2972 last 0.2972 rows 113 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-2662561 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 3.3 | overflow best 0.3026 last 0.5029 rows 119 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 3.3 | overflow best 0.2978 last 0.668 rows 116 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | ot-canary-3795027 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_C__t1-1349087 | s2eco-dp_dsdv_slice_lepe_nh_mus_C__t1 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | s81columns1221_armB11_drt | s81columns1221_armB11_drt | otrun | 5.4 | last meaningful line 5.3 h ago (6/6 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | s81columns1221_armP11_drt | s81columns1221_armP11_drt | otrun | 5.3 | last meaningful line 5.3 h ago (6/6 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-3015642 | s2eco-dp_ot_s81sl_leaf__t61 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-701089-28383 | 701089 | parent_only_47 | 1.6 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | otc-3152960-21595 | 3152960 | macros_only_26 | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-3196724-ins | s2eco-dp_col_h9_r0_p5__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-2585606-ins | s2eco-dp_col_h9_r1__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2975243 | s2eco-dp_col_h9_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-iter1-2620550 | s2eco-drt1231-iter1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-pa-2620526 | s2eco-drt1231-pa | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-3608408-ins | s2eco-dp_col_h10_r0_p1__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-3448807-ins | s2eco-dp_col_h9_r0_p3__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r1__t1__clf32cde8d__pv63f488e9-1452233 | s2eco-dp_col_h9_r1__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3596051-2340 | 3596051 | landing | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 38.2 | last meaningful line 23.4 h ago (361/1382 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 39.5 | last meaningful line 18.5 h ago (1513/2534 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 9.7 | last meaningful line 9.6 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 9.58 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 9.7 | last meaningful line 9.6 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 9.58 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 10.7 | last meaningful line 10.5 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 10.53 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 21.0 | last meaningful line 2.3 h ago (16025/16025 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

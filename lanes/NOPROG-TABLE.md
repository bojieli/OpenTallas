# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'NO-DATA': 22, 'YOUNG': 20, 'KEEP': 16, 'PROGRESS': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 36.3 | drt_violations best 1270 last 7380 rows 36 | before-window best 1270, window best 7380 | R5 iteration 35 report: 7380 of | DRT-BOX-STALL: iteration 35 report: 7380 of 7380 markers inside one 100 um box at x2300 y350 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 49.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2601494-18136 | 2601494 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3217341-10078 | 3217341 | route | 1.8 | last meaningful line 0.1 h ago (556/556 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 19.5 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2104650-9732 | 2104650 | macros_only.clip | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 39.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1566715 | s2eco-dp_ot_s81sl_leaf__t8 | - | 7.0 |  | NO-DATA: no log found |  |
| epyc13 | so_2232919_ff_95764 | so_2232919_ff_95764 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2232919_tt_95764 | so_2232919_tt_95764 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M11-RSW | closure-svc-lo-m11-M11-RSW | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 63.3 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 1.5 | last meaningful line 1.3 h ago (5/5 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-3635881-4137 | 3635881 | m20_0 | 0.3 | last meaningful line 0.2 h ago (3929/3929 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | s81columns1221_armP9_drt | s81columns1221_armP9_drt | otrun | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | - | 63.1 |  | NO-DATA: no log found |  |
| epyc7 | s81columns1221_armV11_drt | s81columns1221_armV11_drt | otrun | 2.2 | last meaningful line 2.0 h ago (6/6 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | so_2129739_ff_97852 | so_2129739_ff_97852 | sta | 0.4 | last meaningful line -0.0 h ago (11656/11656 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2129739_tt_97852 | so_2129739_tt_97852 | sta | 0.4 | last meaningful line 0.1 h ago (1759/1759 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 2.3 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 3.1 | last meaningful line 0.3 h ago (400/401 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1709900 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.0 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-2675522 | svc_lo_dsdv_svc_rs__t1 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (670/670 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-2716910 | svc_lo_dsdv_svc_rs__t2 | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (575/575 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t4-2622163 | svc_lo_dsdv_svc_rs__t4 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-2662561 | svc_lo_dsdv_svc_rs__t5 | 1_1_yosys_canonicalize | 0.1 | last meaningful line 0.0 h ago (716/716 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-2626502 | svc_lo_dsdv_svc_rs__t6 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2379243-9895 | 2379243 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_nh_mus_C__t1-1349087 | s2eco-dp_dsdv_slice_lepe_nh_mus_C__t1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | s81columns1221_armB11_drt | s81columns1221_armB11_drt | otrun | 2.2 | last meaningful line 2.0 h ago (6/6 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | s81columns1221_armP11_drt | s81columns1221_armP11_drt | otrun | 2.1 | last meaningful line 2.0 h ago (6/6 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 10.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t61-1405572 | s2eco-dp_ot_s81sl_leaf__t61 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2094876-20651 | 2094876 | macros_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2098631-12498 | 2098631 | macros_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2128341-19893 | 2128341 | macros_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3402998-10857 | 3402998 | run | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3937562-20859 | 3937562 | shorts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3453484-ins | s2eco-dp_col_h9_r1__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-w0_control-4043258 | s2eco-drt1231-w0_control | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-w2_donttouch-4043258 | s2eco-drt1231-w2_donttouch | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-w3_freeze-4043258 | s2eco-drt1231-w3_freeze | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2267612-31123 | 2267612 | run | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 34.9 | last meaningful line 20.2 h ago (361/1382 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 36.2 | last meaningful line 15.2 h ago (1513/2534 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | otc-3637790-13888 | 3637790 | macros_only_1 | 22.0 | last meaningful line 2.3 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 6.5 | last meaningful line 6.3 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 6.33 h < 12 h: silence is not a stall while the CPU w |  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 6.5 | last meaningful line 6.3 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 6.33 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 7.4 | last meaningful line 7.3 h ago (6/6 lines) | PROGRESS: computing (2 cores), quiet 7.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 17.8 | last meaningful line 0.1 h ago (962/962 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

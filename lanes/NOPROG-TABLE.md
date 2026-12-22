# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-21 19:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'NO-DATA': 16, 'YOUNG': 21, 'KEEP': 16, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3637790-13888 | 3637790 | run | 20.8 | last meaningful line 20.8 h ago (1/1 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (SIGN-QC-HEAD-R2 decides |
| epyc13 | dpkit-bk_sel__t2-3654734 | bk_sel__t2 | 5_2_route | 35.1 | drt_violations best 1270 last 7380 rows 36 | before-window best 1270, window best 3828 | NO-PROGRESS: drt_violations best 3828 vs 1270 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-267-1220 decides; |
| epyc7 | kvhubc-hold-pt-trees | kvhubc-hold-pt-trees | bind | 61.8 | last meaningful line 29.3 h ago (8595/8595 lines) | NO-PROGRESS: no new non-iteration log line for 29.3 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 48.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-3217341-10078 | 3217341 | route | 0.6 | last meaningful line 0.1 h ago (483/483 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_3574064_ff_85642 | so_3574064_ff_85642 | s2close.queue | 5.2 | last meaningful line 5.1 h ago (3/3 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | so_3574064_tt_85642 | so_3574064_tt_85642 | s2close.queue | 5.2 | last meaningful line 5.1 h ago (3/3 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | kvpvr-hold-v3reband-copy | kvpvr-hold-v3reband-copy | - | 18.2 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1028013-24706 | 1028013 | - | 20.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3551943-22081 | 3551943 | deck_pin | 1.2 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | otc-3565612-31359 | 3565612 | merged_4 | 1.2 | last meaningful line 0.0 h ago (524/524 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3816838-25403 | 3816838 | - | 38.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hgi_v7-1756849 | s2eco-dp_kv3_hgi_v7 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t8-1566715 | s2eco-dp_ot_s81sl_leaf__t8 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M11-RSW | closure-svc-lo-m11-M11-RSW | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | closure-svc-lo-m11-M9-RSW | closure-svc-lo-m11-M9-RSW | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | kvhubc-hold-hubc-routed | kvhubc-hold-hubc-routed | - | 62.1 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-plan | kvpvr-v3a3-hold-plan | v3a3_s2_resolve | 0.3 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | s81columns1221_armP9_grt | s81columns1221_armP9_grt | otrun | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | s81columns1221_armV_drt | s81columns1221_armV_drt | otrun | 6.2 | last meaningful line 6.0 h ago (6/6 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc7 | ot-rb-2567770-2-check_digest | ot-rb-2567770-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | s81columns1221_armV11_drt | s81columns1221_armV11_drt | otrun | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | closure-svc-lo-m11-M11-T3 | closure-svc-lo-m11-M11-T3 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-probe-H | closure-svc-lo-probe-H | check_H | 1.1 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-4022931 | dsdv_slice_c1x_C__t6 | 5_2_route | 1.9 | last meaningful line 0.2 h ago (392/393 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-1349272-19450 | 1349272 | stage1_r1221pg | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1376860-222 | 1376860 | stage1_r1221pg | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-839054-3951 | 839054 | gen_lint_yosys | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | s81columns1221_armB11_drt | s81columns1221_armB11_drt | otrun | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | s81columns1221_armP11_drt | s81columns1221_armP11_drt | otrun | 0.8 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-1405914-14845 | 1405914 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (74/74 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_hd_lep0N-1124655 | s2eco-dp_hd_lep0N | - | 9.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-876904-11632 | 876904 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3515824-9744 | 3515824 | merged_35 | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 139.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-299611-6683 | 299611 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3937562-20859 | 3937562 | parent_only.clip | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191-3453484-ins | s2eco-dp_col_h9_r1__t1 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-w0_control-4043258 | s2eco-drt1231-w0_control | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-w2_donttouch-4043258 | s2eco-drt1231-w2_donttouch | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-drt1231-w3_freeze-4043258 | s2eco-drt1231-w3_freeze | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1184549-8420 | 1184549 | run | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | codex-svchi-dpl1 | codex-svchi-dpl1 | 5_1_grt | 33.7 | last meaningful line 18.9 h ago (361/1382 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc10 | codex-svchi-dpl5 | codex-svchi-dpl5 | 5_1_grt | 35.0 | last meaningful line 14.0 h ago (1513/2534 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc7 | codex-svclo-row3zz | codex-svclo-row3zz | 4_1_cts | 16.5 | last meaningful line 0.0 h ago (923/923 lines) | PROGRESS: log still growing |  |
| epyc7 | s81columns1221_armW_drt | s81columns1221_armW_drt | otrun | 6.3 | last meaningful line 6.3 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | codex-svclo-t6-m9 | codex-svclo-t6-m9 | grt | 34.6 | last meaningful line 6.7 h ago (56/57 lines) | PROGRESS: computing (1 cores), quiet 6.75 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 42, 'NO-DATA': 12, 'KEEP': 9, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 24.9 | last meaningful line 21.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 22.6 | last meaningful line 20.1 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 24.8 | last meaningful line 21.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 30.0 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 119.4 | last meaningful line 21.5 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3645677 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 0.7 | grt rounds 2 overflow 5:55659 -> 10:48401 | GRT-LABEL: DESIGN-FAIL: overflow 48401 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2973081 | dsdv_slice_c1x_C__t5 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-3455049 | kv3_hub_Wo | 5_2_route | 5.1 | drt_violations best 9701 last 9701 rows 3 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-940212 | kv3_pv_v2ne | 3_3_place_gp | 3.8 | overflow best 0.1959 last 0.2402 rows 875 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2482261 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 5.9 | last meaningful line 0.8 h ago (1288/2297 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.5 | overflow best 0.217 last 0.434 rows 726 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 5.6 | overflow best 0.2268 last 0.5159 rows 486 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-3927201 | dsdv_slice_c1x_C__t7 | 5_1_grt | 5.4 | last meaningful line 1.0 h ago (386/1393 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t28-101348 | ot_s81sl_leaf__t28 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t39-4133449 | ot_s81sl_leaf__t39 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t45-4132266 | ot_s81sl_leaf__t45 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t3-2955229 | reseat1_rs__t3 | 5_1_grt | 6.6 | last meaningful line 4.0 h ago (1485/2494 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t6-3641223 | reseat1_rs__t6 | 5_1_grt | 5.7 | last meaningful line 2.8 h ago (1514/2522 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-4041139 | sle_ctl | 5_2_route | 5.3 | drt_violations best 1954 last 1954 rows 11 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3140912 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 6.4 | last meaningful line 2.3 h ago (297/1310 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3409758 | dsdv_slice_c1x_C__t10 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (6714/6714 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | modest_hermann | modest_hermann | stats_before | 5.3 | last meaningful line 5.3 h ago (5/5 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 4.9 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v1__cl63e5a7a2_holdeco1214-927771 | s2eco-slw_sc_v1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | so_1405262_short_5899e4b4a6 | so_1405262_short_5899e4b4a6 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 4_1_cts | 5.8 | last meaningful line 0.3 h ago (153/153 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2886626 | dsdv_slice_c1x_C__t8 | 4_1_cts | 4.5 | last meaningful line 0.0 h ago (7082/7082 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3826364 | dsdv_slice_kv512_C__t1 | 4_1_cts | 5.7 | last meaningful line 1.0 h ago (5988/5988 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2785595 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 6.4 | last meaningful line 2.5 h ago (1289/2306 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.6 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 5.7 | last meaningful line 5.5 h ago (5/5 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-3820687 | s2eco-dp_kv3_pc | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-2710344 | s2eco-dp_kv3_pv_v8e | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | so_3776694_ff_90603 | so_3776694_ff_90603 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | so_3776694_tt_90603 | so_3776694_tt_90603 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 24.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v5e-4060043 | kv3_pv_v5e | 5_2_route | 5.2 | drt_violations best 106002 last 106002 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-4056980 | kv3_pv_v6ne | 5_2_route | 5.2 | drt_violations best 109823 last 109823 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | ot-rb-814120-0-digest | ot-rb-814120-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-815611-0-digest | ot-rb-815611-0-digest | s2close.queue | 0.4 | last meaningful line 0.2 h ago (537/537 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1876146-12191 | 1876146 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (49/49 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-438840-18843 | 438840 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2685041 | s2eco-dp_kv3_pv_v4 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | so_1936744_ff_88558 | so_1936744_ff_88558 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (537/537 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_1936744_tt_88558 | so_1936744_tt_88558 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (537/537 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-3530623-1-seed.drc | ot-rb-3530623-1-seed.drc | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-3532552-15811 | 3532552 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_3362194_pg_57693 | so_3362194_pg_57693 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_3924573_ff_72782 | so_3924573_ff_72782 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (843/843 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3924573_tt_72782 | so_3924573_tt_72782 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (843/843 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-1884093 | dsdv_slice_c1x_C__t1 | 4_1_cts | 5.7 | last meaningful line 1.5 h ago (6828/6828 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2678893 | ot_s81sl_leaf__t75 | abstract_exact | 5.1 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2633665 | serdes__t3 | 5_1_grt | 5.1 | last meaningful line 4.7 h ago (327/1374 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | so_2160464_pg_34403 | so_2160464_pg_34403 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2230406-28435 | 2230406 | parent_only.clip | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-442663-28192 | 442663 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__clb8d86cd5__pv982ec12c-1312438 | s2eco-col_h9_r2__t1 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 51.4 | grt_hold_TNS best 205181 last 205181 rows 92 | before-window best 278231, window best 205181 | PROGRESS: grt_hold_TNS improved 26.3 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 48.9 | grt_hold_TNS best 447332 last 447332 rows 65 | before-window best 521436, window best 447332 | PROGRESS: grt_hold_TNS improved 14.2 % in window |  |
| epyc8 | otc-2816907-26805 | 2816907 | s2close.queue | 6.3 | last meaningful line 6.3 h ago (64/64 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-2257183-6002 | 2257183 | s2close.queue | 8.4 | last meaningful line 8.3 h ago (29/29 lines) | PROGRESS: computing (1 cores), quiet 8.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

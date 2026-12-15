# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 23:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 37, 'NO-DATA': 19, 'KEEP': 9, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 24.4 | last meaningful line 20.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 22.1 | last meaningful line 20.1 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 24.3 | last meaningful line 20.9 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 29.5 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 118.9 | last meaningful line 21.5 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-3927201 | dsdv_slice_c1x_C__t7 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:65354 -> 10:60546 | GRT-LABEL: DESIGN-FAIL: overflow 60546 at round 10 > 1000 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3645677 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:55659 -> 10:48401 | GRT-LABEL: DESIGN-FAIL: overflow 48401 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-4065256 | dsdv_slice_c1x_C__t9 | 5_1_grt | 4.7 | grt rounds 2 overflow 5:54379 -> 10:13462 | GRT-LABEL: DESIGN-FAIL: overflow 13462 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2973081 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.0 | last meaningful line 3.0 h ago (50/50 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-3455049 | kv3_hub_Wo | 5_2_route | 4.6 | drt_violations best 93500 last 93500 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-940212 | kv3_pv_v2ne | 3_3_place_gp | 3.3 | overflow best 0.2053 last 0.3431 rows 754 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2845372 | kv3_pv_v4n | 5_1_grt | 1.8 | last meaningful line 1.3 h ago (275/1285 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2482261 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 5.4 | last meaningful line 0.3 h ago (1288/1292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.0 | overflow best 0.217 last 0.4063 rows 632 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 5.1 | overflow best 0.2969 last 0.5132 rows 423 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t3-2955229 | reseat1_rs__t3 | 5_1_grt | 6.1 | last meaningful line 3.5 h ago (1485/2494 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t6-3641223 | reseat1_rs__t6 | 5_1_grt | 5.2 | last meaningful line 2.3 h ago (1514/2522 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-4041139 | sle_ctl | 5_2_route | 4.8 | drt_violations best 2954 last 2954 rows 9 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3140912 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 5.9 | last meaningful line 1.8 h ago (297/1308 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-3790683-23509 | 3790683 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3409758 | dsdv_slice_c1x_C__t10 | 4_1_cts | 3.9 | last meaningful line 0.0 h ago (6514/6514 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | modest_hermann | modest_hermann | stats_before | 4.8 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 4.4 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v1__cl63e5a7a2_holdeco1214-927771 | s2eco-slw_sc_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-slw_sc_v3_holdeco1214-749879 | s2eco-slw_sc_v3_holdeco1214 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 4_1_cts | 5.3 | last meaningful line 0.3 h ago (151/151 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2886626 | dsdv_slice_c1x_C__t8 | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3826364 | dsdv_slice_kv512_C__t1 | 4_1_cts | 5.2 | last meaningful line 0.5 h ago (5988/5988 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2785595 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 5.9 | last meaningful line 2.0 h ago (1289/2304 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-199692 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 5.0 | last meaningful line 4.0 h ago (1451/2461 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.1 | last meaningful line 0.5 h ago (126/126 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 5.2 | last meaningful line 5.0 h ago (5/5 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-3820687 | s2eco-dp_kv3_pc | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-2710344 | s2eco-dp_kv3_pv_v8e | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_3776694_ff_90603 | so_3776694_ff_90603 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3776694_tt_90603 | so_3776694_tt_90603 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 24.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v5e-4060043 | kv3_pv_v5e | 5_2_route | 4.7 | drt_violations best 106002 last 106002 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-4056980 | kv3_pv_v6ne | 5_2_route | 4.7 | drt_violations best 109823 last 109823 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | ot-rb-526435-0-digest | ot-rb-526435-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-2816907-26805 | 2816907 | s2close.queue | 5.8 | last meaningful line 5.8 h ago (64/64 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | otc-438840-18843 | 438840 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2685041 | s2eco-dp_kv3_pv_v4 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_51323_short_ef3f40f804 | so_51323_short_ef3f40f804 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_814120_ff_10785 | so_814120_ff_10785 | signoff_s2_20261215_063938 | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | so_814120_tt_10785 | so_814120_tt_10785 | signoff_s2_20261215_063938 | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | so_815611_ff_23075 | so_815611_ff_23075 | signoff_s2_20261215_063941 | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | so_815611_tt_23075 | so_815611_tt_23075 | signoff_s2_20261215_063941 | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | ot-rb-2436974-0-digest | ot-rb-2436974-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_3157407_ff_89346 | so_3157407_ff_89346 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (594/594 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3157407_tt_89346 | so_3157407_tt_89346 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (594/594 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3157528_ff_19401 | so_3157528_ff_19401 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (810/810 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3157528_tt_19401 | so_3157528_tt_19401 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (810/810 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3362194_ff_57693 | so_3362194_ff_57693 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3362194_tt_57693 | so_3362194_tt_57693 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-1884093 | dsdv_slice_c1x_C__t1 | 4_1_cts | 5.2 | last meaningful line 1.0 h ago (6828/6828 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2678893 | ot_s81sl_leaf__t75 | 6_report | 4.6 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2633665 | serdes__t3 | 5_1_grt | 4.6 | last meaningful line 4.2 h ago (327/1370 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 1.1 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1995815-28284 | 1995815 | witness | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-1839988-31363 | 1839988 | shorts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__clb8d86cd5__pv982ec12c-1312438 | s2eco-col_h9_r2__t1 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 50.9 | grt_hold_TNS best 210161 last 210161 rows 92 | before-window best 288488, window best 210161 | PROGRESS: grt_hold_TNS improved 27.2 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 48.4 | grt_hold_TNS best 451757 last 451757 rows 64 | before-window best 521436, window best 451757 | PROGRESS: grt_hold_TNS improved 13.4 % in window |  |
| epyc9 | otc-2257183-6002 | 2257183 | s2close.queue | 7.9 | last meaningful line 7.8 h ago (29/29 lines) | PROGRESS: computing (1 cores), quiet 7.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

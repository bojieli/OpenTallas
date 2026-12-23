# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-22 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 71, 'NO-DATA': 34, 'KEEP': 7, 'PROGRESS': 4}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc9 | dpkit-phy_bridge__8_12-1536906 | phy_bridge__8_12 | 5_2_route | 13.0 | drt_violations best 1771 last 1771 rows 22 | before-window best 1879, window best 1771 | R5 iteration 20 report: 1855 of | DRT-BOX-STALL: iteration 20 report: 1855 of 1855 markers inside one 100 um box at x2300 y150 (> | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | kvhubc-hold-hubc-pt-i3 | kvhubc-hold-hubc-pt-i3 | bind | 88.4 | last meaningful line 13.0 h ago (3565/3565 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h (cpu idle: hung) | REPORT-ONLY: lane-own kit (KV-HUBC decides; never  |
| epyc13 | dpkit-kv3_pv_v1n-558318 | kv3_pv_v1n | 5_1_grt | 16.9 | grt rounds 15 overflow 9:13208 -> 10:11109 -> 11:10413 -> 12:9761 -> 13:9369 -> 14:8995 | GRT-LABEL: DESIGN-FAIL: overflow 11109 at round 10 > 1000 |  |
| epyc10 | angry_robinson | angry_robinson | short | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-2779743 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-1688020 | ot_s81sl_leaf__t57 | 4_1_cts | 1.3 | last meaningful line 0.0 h ago (5873/5873 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | kvhubc-hold-e10 | kvhubc-hold-e10 | - | 76.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-1583566-2-check_digest | ot-rb-1583566-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-43344-0-check | ot-rb-43344-0-check | check | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-143428-6541 | 143428 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-199429-8256 | 199429 | regrid2 | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-200367-28770 | 200367 | base.drc | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-229920-11572 | 229920 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3297894-12763 | 3297894 | route | 0.7 | last meaningful line 0.0 h ago (422/422 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3331226-6938 | 3331226 | route | 0.6 | last meaningful line 0.0 h ago (407/407 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-4099207-27453 | 4099207 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-4118314-32418 | 4118314 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | otc-96251-14198 | 96251 | base.drc | 0.1 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_hgi_v8-664309 | s2eco-dp_kv3_hgi_v8 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_hub_C-304332 | s2eco-dp_kv3_hub_C | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v4n-582141 | s2eco-dp_kv3_pv_v4n | - | 25.4 |  | NO-DATA: no log found |  |
| epyc10 | seamrev_07b43164cf | seamrev_07b43164cf | check | 0.3 | last meaningful line 0.3 h ago (93/93 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | seamrev_35482d0e2e | seamrev_35482d0e2e | regrid2 | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | seamrev_6550294fbe | seamrev_6550294fbe | regrid2 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | seamrev_8441bd073c | seamrev_8441bd073c | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 29.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1763689-0-check | ot-rb-1763689-0-check | check | 0.8 | last meaningful line 0.1 h ago (217030/217030 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2739921-10927 | 2739921 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_iq_C__t1-2266704 | dsdv_slice_iq_C__t1 | generate_abstract | 13.5 | last meaningful line 0.1 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kit-3638469 | kit | 3_1_place_gp_skip_io | 0.3 | overflow best 0.5869 last 0.5869 rows 30 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 28.5 |  | NO-DATA: no log found |  |
| epyc14 | m11hi-nr34-grtw-pvso_t2_rs | m11hi-nr34-grtw-pvso_t2_rs | 5_1_grt | 1.0 | last meaningful line 0.5 h ago (1507/1511 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | ot-rb-3019447-0-check | ot-rb-3019447-0-check | check | 1.1 | last meaningful line 0.1 h ago (21217/21217 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | ot-rb-3709080-0-check | ot-rb-3709080-0-check | check | 0.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1968506-29923 | 1968506 | stage1 | 2.9 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-3248421-24527 | 3248421 | route | 0.8 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | seamrev_62c3c86603 | seamrev_62c3c86603 | regrid2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | seamrev_6e23ede3ce | seamrev_6e23ede3ce | regrid2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3778658_ff_924 | so_3778658_ff_924 | sta | 0.1 | last meaningful line 0.0 h ago (658/658 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3778658_tt_924 | so_3778658_tt_924 | sta | 0.1 | last meaningful line 0.0 h ago (1223/1223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | adoring_bartik | adoring_bartik | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | closure-svc-lo-qgrt-Q-M-T2b-35 | closure-svc-lo-qgrt-Q-M-T2b | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_Eo-4044434 | kv3_hub_Eo | 3_3_place_gp | 0.8 | overflow best 0.5507 last 0.6851 rows 48 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_hub_Wo-360009 | kv3_hub_Wo | 5_2_route | 5.6 | drt_violations best 104493 last 104493 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_io_ft-1617656 | kv3_io_ft | 6_report | 1.9 | last meaningful line -0.0 h ago (25/25 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1254199 | kv3_sys_c | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2501161 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 6.7 | last meaningful line 4.7 h ago (1512/2519 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | kwide_rc_ft | kwide_rc_ft | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1909573-11639 | 1909573 | run | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3688125-15456 | 3688125 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3711406-5671 | 3711406 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3801432-32383 | 3801432 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-3804616-3067 | 3804616 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | otc-3812292-26939 | 3812292 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_io_ft_v1-1909113-ins | s2eco-dp_kv3_io_ft_v1-1909113-ins | s2close.queue | 0.0 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | s81columns1221_p6C_eco | s81columns1221_p6C_eco | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | seamrev_055948b7f7 | seamrev_055948b7f7 | regrid2 | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | seamrev_95dc220a62 | seamrev_95dc220a62 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | seamrev_e5d9ced394 | seamrev_e5d9ced394 | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | seamrev_fae5796e3b | seamrev_fae5796e3b | check | 0.4 | last meaningful line 0.3 h ago (118/118 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_1812327_short_b2a569ff51 | so_1812327_short_b2a569ff51 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | focused_bhabha | focused_bhabha | - | 14.0 |  | NO-DATA: no log found |  |
| epyc9 | closure-svc-lo-qgrt-Q-M-T3-35 | closure-svc-lo-qgrt-Q-M-T3 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-2870471 | dsdv_slice_c1x_C__t6 | abstract_exact | 15.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1236543 | hd_lep0N | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-1560072 | ot_s81sl_leaf__t3 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-1862193 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.9 | overflow best 0.6503 last 0.6503 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-893757 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6422 last 0.6422 rows 34 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3-893200 | svc_hi_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.6091 last 0.6091 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2409501 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.6 | overflow best 0.5936 last 0.5936 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-893845 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.2 | overflow best 0.6343 last 0.6343 rows 32 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | exciting_goodall | exciting_goodall | netinfo | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | m11hi-nr34-grtw-pvso_t1 | m11hi-nr34-grtw-pvso_t1 | otrun_grtw | 1.0 | last meaningful line 0.3 h ago (1681/1681 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | ot-rb-2422140-0-check | ot-rb-2422140-0-check | check | 0.6 | last meaningful line 0.1 h ago (3390/3390 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | ot-rb-867629-0-check | ot-rb-867629-0-check | check | 1.2 | last meaningful line 0.2 h ago (21201/21201 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | ot-rb-874989-2-check_digest | ot-rb-874989-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1074777-8038 | 1074777 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075417-7558 | 1075417 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1075742-12421 | 1075742 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079540-30099 | 1079540 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1079821-15876 | 1079821 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1555562-16227 | 1555562 | route | 1.0 | last meaningful line 0.0 h ago (663/663 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1922060-21625 | 1922060 | abstract_exact | 0.8 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2392797-20132 | 2392797 | base.drc | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-2471584-19218 | 2471584 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-2628359-20163 | 2628359 | route | 0.5 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2710696-24347 | 2710696 | route | 0.4 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2996804-12894 | 2996804 | route | 0.3 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3309445-25844 | 3309445 | base.drc | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-942654-5161 | 942654 | route | 1.2 | last meaningful line 0.1 h ago (406/406 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | seamrev_339b02dcf8 | seamrev_339b02dcf8 | check | 1.0 | last meaningful line 1.0 h ago (128/128 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | seamrev_612ece0b55 | seamrev_612ece0b55 | regrid2 | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | seamrev_900ce5b488 | seamrev_900ce5b488 | regrid2 | 0.4 | last meaningful line 0.4 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | seamrev_ad7aa97e63 | seamrev_ad7aa97e63 | regrid2 | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_2315901_pg_15727 | so_2315901_pg_15727 | abstract_exact | 0.3 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | closure-svc-lo-qgrt-Q-M-T5-35 | closure-svc-lo-qgrt-Q-M-T5 | - | 0.9 |  | NO-DATA: no log found |  |
| intel3 | dpkit-dsdv_slice_lepw_mu_C__t1-1853356 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 10.8 | last meaningful line 1.5 h ago (366/1387 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | kqc-f5-2919553 | f5 | 3_3_place_gp | 0.0 | overflow best 0.669 last 0.669 rows 29 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | kqc-f5-2919553-lec | f5 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| intel3 | kqc-r5-2919442 | r5 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 29.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1444250-4657 | 1444250 | - | 1.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1471391-29994 | 1471391 | - | 1.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1484720-29594 | 1484720 | - | 1.2 |  | NO-DATA: no log found |  |
| intel3 | otc-2610159-24950 | 2610159 | route | 0.3 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-2653635-32120 | 2653635 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| intel3 | otc-2952814-19939 | 2952814 | base.drc | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2952931-26591 | 2952931 | base.drc | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1711683-6338 | 1711683 | macros_only_32 | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1715897-31095 | 1715897 | macros_only_38 | 0.8 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | trace_ff_pva2370bfdbulk | trace_ff_pva2370bfdbulk | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | trace_ff_pvc93af856bulk | trace_ff_pvc93af856bulk | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-p4pass2 | s2eco-p4pass2 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_2751433_ff_79218 | so_2751433_ff_79218 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | so_2751433_tt_79218 | so_2751433_tt_79218 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-ot_s81sl_kv_leaf__t2-3043490 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 22.4 | last meaningful line 1.3 h ago (1407/1407 lines) | PROGRESS: log still growing |  |
| epyc7 | m11hi-nr34-grt-rs_t6 | m11hi-nr34-grt-rs_t6 | otrun_grt | 11.1 | repair_Violations best 0 last 0 rows 4 | before-window best 0, window best - | PROGRESS: no new repair_Violations row, but other log lines are new |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3733248 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 9.5 | last meaningful line 6.8 h ago (87/87 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | prd-s2eco-dp_kv3_pv_v3ne-2877878 | s2eco-dp_kv3_pv_v3ne | s2close.queue | 38.3 | last meaningful line 5.5 h ago (20/20 lines) | PROGRESS: log still growing |  |

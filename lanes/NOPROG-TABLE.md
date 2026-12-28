# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 21:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 140, 'NO-DATA': 26, 'KEEP': 5, 'PROGRESS': 6}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 19.6 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | NO-PROGRESS: drt_violations best 2047 vs 750 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-B decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 39.4 | last meaningful line 22.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 25.1 | drt_violations best 989 last 3958 rows 18 | before-window best 1042, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 17.7 | drt_violations best 4147 last 4147 rows 13 | before-window best 5191, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 1.5 | last meaningful line 0.3 h ago (141/141 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 2.9 | last meaningful line 0.3 h ago (145/145 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 3.4 | last meaningful line 0.3 h ago (460/461 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_3_place_gp | 1.5 | overflow best 0.6332 last 0.6332 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | tt_setup_repair_grt | 2.7 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (527/528 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | net_load | 3.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-kvdie-strip-v4ne | ot-kvdie-strip-v4ne | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (432/432 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-262466-9678 | 262466 | short | 0.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 0.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 3.6 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-387111-21957 | 387111 | c1 | 0.2 | last meaningful line 0.2 h ago (147/147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | short | 0.5 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-516562-25754 | 516562 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc13 | acl-934937 | acl | s2close.queue | 1.8 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (2077/2077 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (1579/1579 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 146.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-3334367-0-check | ot-rb-3334367-0-check | check | 0.0 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-3344064-0-check | ot-rb-3344064-0-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 1.4 | last meaningful line 0.1 h ago (295/295 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 1.3 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 1.3 | last meaningful line 0.2 h ago (670/670 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 1.3 | last meaningful line 0.1 h ago (670/670 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 1.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 0.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 3.6 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 0.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2937935-30525 | 2937935 | short | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 0.3 | last meaningful line 0.1 h ago (193/193 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 3.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | otc-3251536-14437 | 3251536 | eco | 0.1 | last meaningful line 0.0 h ago (339/339 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3304477-11045 | 3304477 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3343558-16896 | 3343558 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc13 | rdkvleaf-eval-base-3098345 | rdkvleaf-eval-base | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | rdkvleaf-eval-strip-3098345 | rdkvleaf-eval-strip | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.2 | last meaningful line 0.2 h ago (121/121 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2350024 | svc_hi_dsdv_svc_pvso_entry__t1 | port_bind | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-2166073 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7695 last 0.7695 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | kqc-l6_t2-1231709-lec | l6_t2 | lec | 1.1 | LEC last write 0.0 h ago | YOUNG: evidence 1.1 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 146.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1572210-17093 | 1572210 | short | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1640386-27196 | 1640386 | deck | 0.7 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-2005994-10550 | 2005994 | deck | 0.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 4.0 | last meaningful line 0.3 h ago (670/670 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | otc-2218712-31388 | 2218712 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2299871-21797 | 2299871 | deck | 0.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2318890-28598 | 2318890 | rr | 0.1 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2322345-19063 | 2322345 | rr | 0.1 | last meaningful line 0.0 h ago (371/371 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2324605-8755 | 2324605 | deck | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 3.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 3.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 3.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 3.1 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 2.5 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-907828-18143 | 907828 | deck | 1.3 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 3.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.8 | overflow best 0.6564 last 0.6564 rows 10 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | ot-rb-2714390-0-check | ot-rb-2714390-0-check | check | 0.3 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | ot-rb-2897426-0-check | ot-rb-2897426-0-check | check | 0.1 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-2906119-0-check | ot-rb-2906119-0-check | check | 0.1 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3039112-0-check | ot-rb-3039112-0-check | check | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3090290-0-check | ot-rb-3090290-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 3.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 3.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 0.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2516224-17383 | 2516224 | short | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2646756-17662 | 2646756 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2756860-19419 | 2756860 | deck | 0.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2773043-8400 | 2773043 | tiles | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2785694-3644 | 2785694 | deck | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2821293-12799 | 2821293 | deck | 0.2 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2830821-12621 | 2830821 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2893414-17038 | 2893414 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 2.7 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 2.7 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-2985162-2585 | 2985162 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3011311-12129 | 3011311 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3011712-6906 | 3011712 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3073239-3256 | 3073239 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3073519-12585 | 3073519 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3115738-7676 | 3115738 | rr | 0.0 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 2.2 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | so.run | 3.7 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3050275_short_3c1202c8b6 | so_3050275_short_3c1202c8b6 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 2.5 | last meaningful line 0.8 h ago (5935/5935 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 2.5 | last meaningful line 0.5 h ago (6010/6010 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 2.4 | last meaningful line 0.5 h ago (6103/6103 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 2.4 | last meaningful line 0.5 h ago (6160/6160 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3584306 | dsdv_slice_lepe_mu_C__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 3.5 | last meaningful line 0.3 h ago (187/187 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.6 | overflow best 0.1748 last 0.1748 rows 37 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.6145 last 0.6145 rows 24 | YOUNG: stage 1.0 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | net_load | 0.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-3338762-1-check_digest | ot-rb-3338762-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3373866-0-check | ot-rb-3373866-0-check | check | 0.2 | last meaningful line 0.0 h ago (226/226 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | chk | 1.7 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 3.7 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 3.6 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | short | 1.6 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | short | 1.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 1.2 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-2704938-10609 | 2704938 | short | 0.7 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2869896-16125 | 2869896 | m1v1_01 | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-2960958-5303 | 2960958 | deck | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3313097-11981 | 3313097 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3352714-5603 | 3352714 | dk | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3383517-4295 | 3383517 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3402498-24716 | 3402498 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3467428-5142 | 3467428 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3529923-1935 | 3529923 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-3545712-7678 | 3545712 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3561586-10441 | 3561586 | obs | 0.1 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3573216-1459 | 3573216 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3596861-30846 | 3596861 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3604036-5214 | 3604036 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3604751-10266 | 3604751 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3605703-3460 | 3605703 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3623434-12776 | 3623434 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3627242-18835 | 3627242 | plan2 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3641543-17993 | 3641543 | core | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 3.9 | last meaningful line 3.8 h ago (2/2 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 3.9 | last meaningful line 3.8 h ago (2/2 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_1_grt | 2.9 | last meaningful line 0.2 h ago (1440/2077 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 2.4 | last meaningful line 0.5 h ago (1143/1143 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 48.8 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 16.3 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 3.9 | last meaningful line 0.1 h ago (59/59 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | ot-rb-4057509-0-check | ot-rb-4057509-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3709821-2146 | 3709821 | deck | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 4.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 5.4 | drt_violations best 252235 last 252235 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| intel2 | ot-rb-2603597-2-check_digest | ot-rb-2603597-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2634616-2-check_digest | ot-rb-2634616-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-122517-4372 | 122517 | wdef | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 1.5 | last meaningful line 0.2 h ago (2728/2728 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 1.3 | last meaningful line 0.1 h ago (3182/3182 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | so_415536_ff_29785 | so_415536_ff_29785 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_415536_tt_29785 | so_415536_tt_29785 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_417554_ff_972 | so_417554_ff_972 | sta | 0.1 | last meaningful line 0.0 h ago (568/568 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_417554_tt_972 | so_417554_tt_972 | sta | 0.1 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 3.7 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (2165/2165 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (2210/2210 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 1.0 | last meaningful line 0.1 h ago (1459/1459 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6279 last 0.6279 rows 15 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 3.6 | last meaningful line 0.2 h ago (254/254 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | kqc-l0_t2-319035 | l0_t2 | 5_2_route | 0.4 | drt_violations best 41594 last 41594 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 146.9 |  | NO-DATA: no log found |  |
| intel3 | otc-122001-30364 | 122001 | short | 0.6 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 3.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 3.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 1.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 0.4 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3913212-20858 | 3913212 | m1v1 | 1.1 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-396820-28605 | 396820 | deck | 0.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ppr-dpkit-svc_lo_dsdv_svc_rs__t5-3836009-556594 | ppr-dpkit-svc_lo_dsdv_svc_rs__t5-3836009 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (1547/1547 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-fit0 | s81col-c3-pv81a5dbf4-2939605-fit0 | core0 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvfb42a1ad-2921871 | s2eco-dp_col_h9_r2__t1 | route | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 17.5 | drt_violations best 471 last 1100 rows 28 | before-window best 916, window best 471 | PROGRESS: drt_violations improved 48.6 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 25.8 | last meaningful line 6.0 h ago (58026/58026 lines) | PROGRESS: computing (2.61 cores), quiet 6.01 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 15.7 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 22.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 14.3 | last meaningful line 7.8 h ago (66695/66695 lines) | PROGRESS: computing (2.3 cores), quiet 7.76 h < 12 h: silence is not a stall while the CPU |  |

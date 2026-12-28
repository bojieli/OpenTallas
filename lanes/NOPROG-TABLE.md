# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 08:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 117, 'NO-DATA': 28, 'KEEP': 3, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 50.7 | last meaningful line 24.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 28.9 | drt_violations best 3912 last 13238 rows 18 | before-window best 4030, window best 3912 | R5 iteration 15 report: 2460 o | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | hat_gate_before_FF | 4.4 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | otc-217909-14979 | 217909 | short | 0.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2757661-31070 | 2757661 | short | 1.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-3700691-21784 | 3700691 | short | 1.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-469417-10899 | 469417 | short | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 8.0 | drt_violations best 367709 last 367709 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 4.9 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1469932 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1830034 | svc_lo_dsdv_svc_rs__t3 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 158.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1652368-7076 | 1652368 | short | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2012356-7078 | 2012356 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2034320-14950 | 2034320 | rr.otrun | 0.0 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3902741-281 | 3902741 | short | 1.9 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-588186-11870 | 588186 | short | 1.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-993030-32463 | 993030 | short | 0.8 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 9.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1p3__r81da466fe-3717234 | kv3_hg_v1p3__r81da466fe | 2_1_floorplan | 0.0 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p5-3508372 | kv3_hg_v1p5 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p6-3701656 | kv3_hg_v1p6 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_5_place_dp | 4.5 | last meaningful line 0.1 h ago (83/83 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2637217 | kv3_pv_v1n | 4_1_cts | 1.1 | last meaningful line 0.3 h ago (26190/26190 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 157.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3483703-1-check | ot-rb-3483703-1-check | check | 0.1 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2087372-8447 | 2087372 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-2252422-31872 | 2252422 | short | 1.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3158213-21418 | 3158213 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3541257-9517 | 3541257 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3601096-8822 | 3601096 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3629202-25604 | 3629202 | short | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-3694071-15849 | 3694071 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3720831-23472 | 3720831 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3725976-709 | 3725976 | short | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-3728138-30899 | 3728138 | gds | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3742643-11081 | 3742643 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3770239-25041 | 3770239 | short | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-3773523-18302 | 3773523 | short | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-3774557-7969 | 3774557 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 3.9 | last meaningful line 1.3 h ago (75/75 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-2619934 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 1.1 | last meaningful line 0.3 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2857651 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-2676397 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 1.1 | last meaningful line 0.3 h ago (89/89 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-3312868 | dsdv_slice_lepw_mu_C__t1 | 1_synth | 0.7 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2943762 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (66/66 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-257211-1-check_digest | ot-rb-257211-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1339337-7866 | 1339337 | short | 1.9 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-171226-3758 | 171226 | w | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-213972-23512 | 213972 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-217086-8185 | 217086 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2414670-7755 | 2414670 | short | 1.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 3.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-288407-8655 | 288407 | w | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-29332-3683 | 29332 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 3.5 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-313274-14572 | 313274 | deck | 0.1 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-368941-30122 | 368941 | w | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3728565-32657 | 3728565 | short | 0.5 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3865354-7938 | 3865354 | deck | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-399666-20943 | 399666 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-400821-23435 | 400821 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4125718-19032 | 4125718 | deck | 0.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-449690-5147 | 449690 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-466120-9239 | 466120 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-477768-2617 | 477768 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-478695-14876 | 478695 | run | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-7660-18705 | 7660 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_ff_33267 | so_1698232_ff_33267 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | so_1698232_tt_33267 | so_1698232_tt_33267 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_hg_v1__r889141819-3290240 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (557/557 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949482 | kv3_pv_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (18213/18214 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949989 | kv3_pv_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (18316/18317 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 9.2 | last meaningful line 0.1 h ago (2296/2302 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 9.2 | last meaningful line 0.0 h ago (2279/2279 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2660076 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 0.9 | last meaningful line 0.2 h ago (44398/44398 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2664714 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (43521/43521 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 5.9 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.1 | last meaningful line 0.3 h ago (3482/3482 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | ot-rb-3023253-0-check | ot-rb-3023253-0-check | check | 0.6 | last meaningful line 0.2 h ago (324/324 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-3596796-0-check | ot-rb-3596796-0-check | check | 0.2 | last meaningful line 0.0 h ago (11290/11290 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1561370-20664 | 1561370 | dk | 1.9 |  | NO-DATA: empty log |  |
| epyc8 | otc-1657483-28756 | 1657483 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc8 | otc-2578587-20164 | 2578587 | deck | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2743809-12990 | 2743809 | gds | 0.9 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3363509-24899 | 3363509 | flat | 0.4 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3568976-11355 | 3568976 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3659376-13451 | 3659376 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3759599-4278 | 3759599 | core | 0.0 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3766600-15501 | 3766600 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-1092676 | dsdv_slice_c1x_C__t8 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (286/286 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg-2334224 | kv3_hg | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-2225698 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-269514 | kv3_pv_v1n | 5_1_grt | 2.1 | last meaningful line 0.7 h ago (578/1589 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 13.7 | drt_violations best 358461 last 358461 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.9 | overflow best 0.1945 last 0.1974 rows 2599 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 1.1 | last meaningful line 0.1 h ago (1779/1779 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 60.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1312509-18064 | 1312509 | deck | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1523647-16149 | 1523647 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1569198-25269 | 1569198 | obs | 0.8 | last meaningful line 0.1 h ago (274/274 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-1711335-712 | 1711335 | lec | 0.7 | LEC last write 0.7 h ago | YOUNG: evidence 0.7 h < 6 h |  |
| epyc9 | otc-1915075-20478 | 1915075 | deck | 0.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2107628-2983 | 2107628 | obs | 0.3 | last meaningful line 0.0 h ago (262/262 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2307515-5993 | 2307515 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2308392-25349 | 2308392 | short | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2372829-23914 | 2372829 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-306389-25081 | 306389 | deck | 2.1 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-793501-4226 | 793501 | deck | 1.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | so_1854861_ff_77176 | so_1854861_ff_77176 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | so_2395558_short_bf6f9d0eff | so_2395558_short_bf6f9d0eff | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | abstract_exact_cuts | 16.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | stage1 | 26.9 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-3298716-24514 | 3298716 | beol_in | 0.7 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3355447-8253 | 3355447 | chk_in | 0.6 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3617215-16368 | 3617215 | dk | 0.5 |  | NO-DATA: empty log |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 0.5 | last meaningful line 0.2 h ago (358/358 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-3617217-712 | 3617217 | dk | 0.5 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 0.5 |  | NO-DATA: empty log |  |
| intel2 | otc-4112271-21651 | 4112271 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_4052398_short_231b8d7460 | so_4052398_short_231b8d7460 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-4019526 | dsdv_slice_c1x_C__t5 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_lepe_mu_C__t1-4168625 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-gunit__t1-4153149 | gunit__t1 | 3_3_place_gp | 0.1 | overflow best 0.2349 last 0.3089 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| intel3 | dpkit-kv3_hg_v1__r88f4bfb40-3972149 | kv3_hg_v1__r88f4bfb40 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1__r8dffc461a-3964356 | kv3_hg_v1__r8dffc461a | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p4-3988330 | kv3_hg_v1p4 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | tt_setup_repair | 4.4 | last meaningful line 0.1 h ago (71/71 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_1_grt | 4.6 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-3449288 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.6 | repair_Viol best 6893 last 6893 rows 964 | YOUNG: stage 0.5 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 1.1 | last meaningful line 0.8 h ago (103/103 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 5.6 | last meaningful line 0.0 h ago (52049/52049 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 158.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3787573-0-check | ot-rb-3787573-0-check | check | 0.4 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | ot-rb-4017908-0-check | ot-rb-4017908-0-check | check | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1773810-15109 | 1773810 | short | 2.5 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | short_new | 2.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-2680942-21739 | 2680942 | short | 1.4 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3489384-14522 | 3489384 | short | 0.6 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 3.9 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 3.7 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 3.5 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 2.9 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | s81col-c3-pvf1445dce-1857725-1 | s81col-c3-pvf1445dce-1857725 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv110cabb8-3985002-scan0 | s81col-c3-pv110cabb8-3985002-scan0 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-5 | s81col-c3-pv8995e794-1885270 | route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | abstract_exact | 14.6 | last meaningful line 0.2 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 7.7 | last meaningful line 3.0 h ago (13/13 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 9.1 | drt_violations best 738 last 765 rows 19 | before-window best 185159, window best 738 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 9.6 | last meaningful line 9.5 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 9.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 6.6 | last meaningful line 1.5 h ago (1739/1740 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 11.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 7.8 | drt_violations best 13479 last 13479 rows 1 | before-window best 13479, window best 13479 | PROGRESS: drt_violations: active iteration at 3728 < best completed total 13479 (in-iterat |  |

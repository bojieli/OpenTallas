# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 06:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 102, 'NO-DATA': 17, 'KEEP': 2, 'PROGRESS': 5}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 6.4 | drt_violations best 953 last 953 rows 14 | R5 iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y | DRT-BOX-STALL: iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | otc-235702-17672 | 235702 | drc | 47.9 | last meaningful line 24.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 26.2 | drt_violations best 3990 last 3990 rows 16 | before-window best 4107, window best 3990 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.7 | grt rounds 11 overflow 5:7397 -> 6:6664 -> 7:5807 -> 8:7742 -> 9:6484 -> 10:6062 | GRT-LABEL: DESIGN-FAIL: overflow 6062 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 6_report | 11.9 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-1297424 | svc_lo_dsdv_svc_rs__t1 | floorplan_repair_skipped | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-1210282-0-check | ot-rb-1210282-0-check | check | 0.2 | last meaningful line 0.0 h ago (194426/194426 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-1468399-0-check | ot-rb-1468399-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1027645-23729 | 1027645 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-1369435-16427 | 1369435 | plant | 2.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-1408460-454 | 1408460 | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 4.9 | last meaningful line 1.8 h ago (23/23 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-1766156-17812 | 1766156 | plant | 1.9 |  | NO-DATA: empty log |  |
| epyc10 | otc-183265-5893 | 183265 | plant | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | otc-319290-21135 | 319290 | plant | 2.8 |  | NO-DATA: empty log |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 5.3 | last meaningful line 0.3 h ago (492/493 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 2.2 | last meaningful line 0.1 h ago (2786/2786 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 155.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 1.0 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | short | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2899662-23744 | 2899662 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 1.8 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | otc-9304-10855 | 9304 | short | 2.4 | last meaningful line 0.2 h ago (40/40 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 6.7 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 1.7 | overflow best 0.3096 last 0.3206 rows 67 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_4_place_resized | 4.3 | last meaningful line 0.3 h ago (820/820 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 3.8 | last meaningful line 0.7 h ago (1733/1734 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 154.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-807075-0-check | ot-rb-807075-0-check | check | 0.1 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2479187-1716 | 2479187 | run | 1.7 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | run | 1.5 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-3042079-13310 | 3042079 | deck | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-3601682-3764 | 3601682 | tiled | 0.9 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3717705-29646 | 3717705 | tiled | 0.8 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-445200-24999 | 445200 | deck | 0.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-615782-12012 | 615782 | deep | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-655212-4620 | 655212 | tiled | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | run | 2.4 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-915710-28411 | 915710 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-919740-458 | 919740 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-921169-1768 | 921169 | ant | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-926927-13366 | 926927 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-927083-4997 | 927083 | ant | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 2.2 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 1.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 2.7 | last meaningful line 0.5 h ago (61779/61779 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | ot-rb-3176912-1-check | ot-rb-3176912-1-check | check | 0.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3196324-1-check | ot-rb-3196324-1-check | check | 0.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3853480-0-check | ot-rb-3853480-0-check | check | 0.2 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-4025623-0-check | ot-rb-4025623-0-check | check | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-4046444-0-check | ot-rb-4046444-0-check | check | 0.1 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-4103786-0-check | ot-rb-4103786-0-check | check | 0.1 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-4189359-0-check | ot-rb-4189359-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1492652-31489 | 1492652 | deck | 1.4 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2017571-29705 | 2017571 | short_new | 1.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2099625-21292 | 2099625 | short_new | 1.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 0.8 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 0.8 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2930970-10225 | 2930970 | deck | 0.7 | last meaningful line 0.0 h ago (23/23 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 0.7 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 0.7 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3936599-3924 | 3936599 | deck | 0.2 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3980227-20936 | 3980227 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3986895-5419 | 3986895 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | short | 2.5 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-4067055-11653 | 4067055 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-4137270-23139 | 4137270 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-427046-28944 | 427046 | short | 2.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | deck_pin | 1.7 | last meaningful line 1.7 h ago (1/1 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | so_3589277_ff_40829 | so_3589277_ff_40829 | sta | 0.4 | last meaningful line 0.0 h ago (56317/56317 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_3589277_tt_40829 | so_3589277_tt_40829 | sta | 0.4 | last meaningful line 0.0 h ago (56405/56405 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-144013 | kv3_pv_v1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.6112 last 0.6112 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 5_1_grt | 6.4 | last meaningful line 0.0 h ago (2433/2439 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 6.4 | last meaningful line 0.2 h ago (401/1422 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 6.4 | last meaningful line 0.1 h ago (2172/2172 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.8 | last meaningful line 0.0 h ago (1443/1443 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.1 | overflow best 0.5622 last 0.5622 rows 16 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.3 | last meaningful line 0.3 h ago (54456/54456 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-0-check | ot-rb-1941800-0-check | check | 1.1 | last meaningful line 0.2 h ago (330/330 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | ot-rb-3902870-0-check | ot-rb-3902870-0-check | check | 0.6 | last meaningful line 0.1 h ago (11307/11307 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 1.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-2017937-27365 | 2017937 | dk | 1.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-212113-30321 | 212113 | beol_in | 0.1 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-257755-5508 | 257755 | beol_new | 0.1 | last meaningful line 0.0 h ago (584/584 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-285998-16908 | 285998 | chk_plant | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-319884-6351 | 319884 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-3657906-2913 | 3657906 | short_in | 0.6 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3765748-11931 | 3765748 | short | 2.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | otc-422557-5932 | 422557 | short | 2.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-450588-3186 | 450588 | obs | 2.1 | last meaningful line 0.1 h ago (418/418 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-82381-32017 | 82381 | obs | 0.3 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 1.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.5 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1848396 | kv3_pv_v1n | 4_1_cts | 0.9 | last meaningful line 0.1 h ago (26322/26322 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | abstract_exact_cuts | 11.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 10.9 | last meaningful line 0.3 h ago (416/417 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 5.1 | last meaningful line 0.8 h ago (423/424 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-3690641 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7907 last 0.7907 rows 8 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 57.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3809209-0-check | ot-rb-3809209-0-check | check | 0.1 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-3840421-0-check | ot-rb-3840421-0-check | check | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1064088-25978 | 1064088 | deck | 1.4 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-1326552-11892 | 1326552 | chk_plant | 1.3 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2378925-399 | 2378925 | lec | 0.8 | LEC last write 0.8 h ago | YOUNG: evidence 0.8 h < 6 h |  |
| epyc9 | otc-2851914-30096 | 2851914 | deck | 2.6 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-2890783-16015 | 2890783 | deck | 2.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-3771680-10960 | 3771680 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3804910-32548 | 3804910 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-571188-20876 | 571188 | deck | 1.8 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-831567-1901 | 831567 | deck | 1.6 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 6_report | 13.9 | last meaningful line 0.2 h ago (159/159 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 6_report | 24.2 | last meaningful line 0.0 h ago (168/168 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 1.9 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_1_cts | 1.7 | repair_Viol best 129 last 129 rows 147 | YOUNG: stage 0.4 h < 1 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 155.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 3.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 1.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 0.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 0.7 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-857786-18531 | 857786 | short | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | s81col-c3-pvf1445dce-1620887-1 | s81col-c3-pvf1445dce-1620887 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 4_1_cts | 1.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 9.9 | last meaningful line 7.8 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 7.75 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 6.9 | last meaningful line 6.8 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 6.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 9.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_1_cts | 1.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |

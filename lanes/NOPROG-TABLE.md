# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 05:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 111, 'NO-DATA': 17, 'KEEP': 3, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 6.1 | drt_violations best 953 last 953 rows 14 | R5 iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y | DRT-BOX-STALL: iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | otc-235702-17672 | 235702 | drc | 47.7 | last meaningful line 24.0 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 24.0 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 25.9 | drt_violations best 3990 last 3990 rows 16 | before-window best 4107, window best 3990 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 8.1 | grt rounds 11 overflow 5:6702 -> 6:5513 -> 7:4311 -> 8:5964 -> 9:4406 -> 10:3729 | GRT-LABEL: DESIGN-FAIL: overflow 3729 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 6_report | 11.6 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | ot-rb-1084917-0-check | ot-rb-1084917-0-check | check | 0.1 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1026013-5111 | 1026013 | deck | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1027645-23729 | 1027645 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-1057583-4997 | 1057583 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1369435-16427 | 1369435 | short | 1.8 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 4.7 | last meaningful line 1.5 h ago (23/23 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-1766156-17812 | 1766156 | short | 1.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-2726519-10206 | 2726519 | deck | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-319290-21135 | 319290 | short | 2.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 5.0 | last meaningful line 0.2 h ago (490/491 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 1.9 | last meaningful line 0.1 h ago (2782/2782 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 155.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | plant | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-2583635-24817 | 2583635 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2621817-11951 | 2621817 | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-808693-19536 | 808693 | plant | 1.5 |  | NO-DATA: empty log |  |
| epyc13 | otc-9304-10855 | 9304 | plant | 2.2 |  | NO-DATA: empty log |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 1.5 | overflow best 0.3096 last 0.3096 rows 31 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_4_place_resized | 4.0 | last meaningful line 0.0 h ago (820/820 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 3.6 | last meaningful line 1.2 h ago (1731/1732 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 154.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2276463-2-check_digest | ot-rb-2276463-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-100928-1963 | 100928 | deck | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2479187-1716 | 2479187 | short | 1.4 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 1.2 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-3042079-13310 | 3042079 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-3601682-3764 | 3601682 | ins_040b_2 | 0.6 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3717705-29646 | 3717705 | tiled | 0.6 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-433684-29426 | 433684 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-445200-24999 | 445200 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-508419-2367 | 508419 | short | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-52310-24985 | 52310 | tiled | 0.4 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-615430-27965 | 615430 | deep | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-615782-12012 | 615782 | deep | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-616109-119 | 616109 | deep | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-617714-19089 | 617714 | deep | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-649988-17099 | 649988 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-655212-4620 | 655212 | deep | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 5.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | short | 2.2 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | short | 1.8 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 1.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 0.9 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-3720603-3466045 | ap-render-dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 2.5 | last meaningful line 0.3 h ago (61779/61779 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | ot-rb-3059716-0-check | ot-rb-3059716-0-check | check | 0.4 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-3176912-0-check | ot-rb-3176912-0-check | check | 0.4 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-3196324-0-check | ot-rb-3196324-0-check | check | 0.4 | last meaningful line 0.1 h ago (115/115 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ot-rb-3728017-0-check | ot-rb-3728017-0-check | check | 0.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3742164-0-check | ot-rb-3742164-0-check | check | 0.1 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1492652-31489 | 1492652 | deck | 1.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-1897573-11191 | 1897573 | short_in | 0.9 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2017571-29705 | 2017571 | beol_new | 0.9 | last meaningful line -0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2099625-21292 | 2099625 | chk_new | 0.8 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2593544-17811 | 2593544 | short_new | 0.6 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2621647-31759 | 2621647 | short_in | 0.6 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2637682-30854 | 2637682 | obs | 0.6 | last meaningful line 0.0 h ago (1380/1380 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2659451-4328 | 2659451 | deck | 0.6 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 0.6 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2791416-13121 | 2791416 | deck | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 0.5 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2930970-10225 | 2930970 | deck | 0.5 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 0.5 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 0.5 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3148318-4633 | 3148318 | asbuilt.yosys | 0.4 | last meaningful line 0.0 h ago (229397/229397 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-3512760-17076 | 3512760 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3542892-26954 | 3542892 | deck | 0.2 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3762411-27434 | 3762411 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3765644-8275 | 3765644 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3792077-15697 | 3792077 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | short | 2.3 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-427046-28944 | 427046 | short | 1.9 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | deck_pin | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | ppr-dpkit-svc_lo_dsdv_svc_rs__t2-3720603-3493943 | ppr-dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2074122_short_f92deb259d | so_2074122_short_f92deb259d | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | so_3589277_ff_40829 | so_3589277_ff_40829 | sta | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3589277_tt_40829 | so_3589277_tt_40829 | sta | 0.1 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | pregrt_ff_hold | 6.2 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 2.5 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 5_1_grt | 6.2 | grt_hold_TNS best 419.191 last 419.191 rows 4 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 5_1_grt | 6.2 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 6.2 | repair_Remaining best 420393 last 420393 rows 20 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.6 | last meaningful line 0.0 h ago (354/354 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.9 | overflow best 0.5741 last 0.5769 rows 7 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (54456/54456 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-0-check | ot-rb-1941800-0-check | check | 0.9 | last meaningful line 0.1 h ago (328/328 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | ot-rb-3902870-0-check | ot-rb-3902870-0-check | check | 0.3 | last meaningful line 0.1 h ago (11299/11299 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 1.0 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2017937-27365 | 2017937 | dk | 0.9 |  | NO-DATA: empty log |  |
| epyc8 | otc-319884-6351 | 319884 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3276624-13710 | 3276624 | chk_in | 0.5 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3657906-2913 | 3657906 | short_in | 0.4 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3765748-11931 | 3765748 | short | 2.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-4124079-25257 | 4124079 | route | 0.2 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-422557-5932 | 422557 | short | 1.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-450588-3186 | 450588 | obs | 1.8 | last meaningful line 0.1 h ago (414/414 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | otc-82381-32017 | 82381 | obs | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 1.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.4667 last 0.4667 rows 36 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1848396 | kv3_pv_v1n | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (26245/26245 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | kit_views | 11.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 10.7 | last meaningful line 0.2 h ago (414/415 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 4.8 | last meaningful line 0.5 h ago (423/424 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1254233 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.2 h ago (315/315 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 57.0 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3554071-1-check_digest | ot-rb-3554071-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-3598103-0-check | ot-rb-3598103-0-check | check | 0.0 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1064088-25978 | 1064088 | deck | 1.2 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-1326552-11892 | 1326552 | chk_in | 1.0 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2378925-399 | 2378925 | lec | 0.5 | LEC last write 0.5 h ago | YOUNG: evidence 0.5 h < 6 h |  |
| epyc9 | otc-2851914-30096 | 2851914 | deck | 2.3 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-2890783-16015 | 2890783 | deck | 2.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-3537795-26804 | 3537795 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-571188-20876 | 571188 | deck | 1.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-831567-1901 | 831567 | deck | 1.3 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 6_report | 13.6 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 6_report | 23.9 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 1.7 | last meaningful line 0.1 h ago (348/348 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 155.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 3.1 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 0.9 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 0.7 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 0.5 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | short | 4.1 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc14 | s81col-c3-pv110cabb8-3006012-1 | s81col-c3-pv110cabb8-3006012 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81col-c3-pvf1445dce-1620887-1 | s81col-c3-pvf1445dce-1620887 | route | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 9.6 | last meaningful line 7.5 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 7.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 6.6 | last meaningful line 6.5 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.5 | last meaningful line 2.0 h ago (1596/2615 lines) | PROGRESS: log still growing |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 8.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-kv3_hub_Eo-2373479 | kv3_hub_Eo | 5_1_grt | 2.1 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_1_cts | 1.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 30.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

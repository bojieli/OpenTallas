# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 22:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 136, 'NO-DATA': 16, 'KEEP': 6, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 40.4 | last meaningful line 22.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 26.1 | drt_violations best 989 last 3958 rows 18 | before-window best 1020, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 18.7 | drt_violations best 4107 last 4107 rows 14 | before-window best 4706, window best 4107 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 2.5 | overflow best 0.8649 last 0.8649 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.9 | overflow best 0.1919 last 0.5756 rows 494 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 4.4 | last meaningful line 0.3 h ago (466/467 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_5_place_dp | 2.5 | last meaningful line 0.1 h ago (165/165 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (402/1419 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 2.8 | last meaningful line 0.5 h ago (531/532 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 0.9 | last meaningful line 0.0 h ago (1341/1341 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | ot-kvdie-ctl-control | ot-kvdie-ctl-control | 3_3_place_gp | 0.4 | overflow best 0.4293 last 0.4293 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | ot-kvdie-ctl-strip | ot-kvdie-ctl-strip | 3_3_place_gp | 0.4 | overflow best 0.4408 last 0.4408 rows 17 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-1309650-13097 | 1309650 | run | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-1325437-2905 | 1325437 | deck | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1915753-26176 | 1915753 | plan3 | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-262466-9678 | 262466 | short | 1.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-342860-23674 | 342860 | short | 1.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 4.6 | last meaningful line 2.3 h ago (37/37 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-4176203-2437 | 4176203 | short | 1.5 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 2.8 | last meaningful line 2.8 h ago (4/4 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 2.3 | last meaningful line 0.8 h ago (1606/1606 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 147.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-403076-0-check | ot-rb-403076-0-check | check | 0.1 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-473427-1-check_digest | ot-rb-473427-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-478835-0-check | ot-rb-478835-0-check | check | 0.0 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-478837-0-check | ot-rb-478837-0-check | check | 0.0 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-479154-0-check | ot-rb-479154-0-check | check | 0.0 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-495545-0-check | ot-rb-495545-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 2.4 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 2.3 | last meaningful line 0.0 h ago (1846/1846 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 2.3 | last meaningful line 0.0 h ago (697/697 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 2.3 | last meaningful line 0.1 h ago (697/697 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 2.0 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 1.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 4.6 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-2709284-1024 | 2709284 | short | 1.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2937935-30525 | 2937935 | short | 1.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-2943839-27596 | 2943839 | deck | 1.3 | last meaningful line 0.0 h ago (334/334 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 4.3 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-412618-5958 | 412618 | deck | 0.1 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-422567-8749 | 422567 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-66530-5019 | 66530 | proof | 0.3 | last meaningful line 0.0 h ago (543/543 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc13 | so_272750_tt_88060 | so_272750_tt_88060 | sta | 0.0 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3406941 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2350024 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 147.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3286062-1-check_digest | ot-rb-3286062-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-3400305-0-check | ot-rb-3400305-0-check | check | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-3488038-0-check | ot-rb-3488038-0-check | check | 0.0 | last meaningful line 0.0 h ago (193/193 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 5.0 | last meaningful line 1.3 h ago (670/670 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 4.6 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 4.6 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 4.6 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc14 | otc-3180315-13793 | 3180315 | short | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3180336-17254 | 3180336 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3321153-3350 | 3321153 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3398766-13985 | 3398766 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3403823-1703 | 3403823 | short | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3427007-29224 | 3427007 | short | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3472943-8575 | 3472943 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3482596-14360 | 3482596 | gds | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 3.5 | last meaningful line 0.8 h ago (16/16 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 4.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-2978481 | dsdv_slice_c1x_C__t10 | 5_1_grt | 1.1 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 4.8 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-151671-0-check | ot-rb-151671-0-check | check | 0.2 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-396558-0-check | ot-rb-396558-0-check | check | 0.1 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-436446-0-check | ot-rb-436446-0-check | check | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-450446-0-check | ot-rb-450446-0-check | check | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-469177-0-check | ot-rb-469177-0-check | check | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 4.6 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 4.6 | last meaningful line 1.3 h ago (37/37 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-140277-26993 | 140277 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-227523-29950 | 227523 | tiles2 | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2354237-29387 | 2354237 | short | 1.5 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-2516224-17383 | 2516224 | short | 1.4 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-2859156-8699 | 2859156 | short | 1.2 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-293433-781 | 293433 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-343562-1618 | 343562 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-359872-6617 | 359872 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-360042-25014 | 360042 | deck | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-363725-10185 | 363725 | plan4 | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 3.2 | last meaningful line 0.3 h ago (22/22 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | otc-389162-18860 | 389162 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3994451-10051 | 3994451 | deck | 0.5 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-4036434-3125 | 4036434 | deck | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-4107962-5361 | 4107962 | short | 0.4 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-9432-23737 | 9432 | deck | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | receipt | 4.7 |  | NO-DATA: empty log |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 3.5 | last meaningful line 0.1 h ago (111163/111163 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 3.4 | last meaningful line 0.5 h ago (6112/6112 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 3.4 | last meaningful line 0.5 h ago (6169/6169 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 4.5 | overflow best 0.1918 last 0.2522 rows 188 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_4_place_resized | 4.6 | repair_Remaining best 1.13821e+06 last 1.13821e+06 rows 682 | YOUNG: stage 0.7 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 3.8 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (1442/1442 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | ot-rb-511043-2-check_gaps | ot-rb-511043-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-579900-0-check | ot-rb-579900-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-588638-0-check | ot-rb-588638-0-check | check | 0.1 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-606637-0-check | ot-rb-606637-0-check | check | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-622646-0-check | ot-rb-622646-0-check | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-639771-0-check | ot-rb-639771-0-check | check | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 2.7 | last meaningful line 0.1 h ago (440/440 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 4.7 | last meaningful line 1.1 h ago (37/37 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 4.6 | last meaningful line 1.1 h ago (37/37 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | run | 2.4 | last meaningful line 0.4 h ago (16/16 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 2.2 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2960958-5303 | 2960958 | deck | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-3313097-11981 | 3313097 | deck | 1.2 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-3383517-4295 | 3383517 | run | 1.2 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-3402498-24716 | 3402498 | deck | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | otc-346447-4358 | 346447 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3523175-5051 | 3523175 | run | 1.1 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-379262-943 | 379262 | deck | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-4158005-158 | 4158005 | dk | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-550606-4919 | 550606 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-635151-15062 | 635151 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-641021-24070 | 641021 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 4.9 | last meaningful line 4.8 h ago (2/2 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 4.9 | last meaningful line 4.8 h ago (2/2 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 0.5 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | hat_gate_before_TT | 3.9 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 3.4 | last meaningful line 0.2 h ago (2214/2214 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 49.8 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 17.3 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 4.9 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | ot-rb-180110-0-check | ot-rb-180110-0-check | check | 0.7 | last meaningful line 0.1 h ago (9164/9164 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-846908-31298 | 846908 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-858240-4575 | 858240 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 6.8 |  | NO-DATA: no log found |  |
| intel2 | ot-rb-1965183-0-check | ot-rb-1965183-0-check | check | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-1965622-0-check | ot-rb-1965622-0-check | check | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | ot-rb-2092445-0-check | ot-rb-2092445-0-check | check | 0.0 | last meaningful line 0.0 h ago (88837/88837 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-2091644-27238 | 2091644 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_1169062_ff_96513 | so_1169062_ff_96513 | sta | 0.6 | last meaningful line 0.2 h ago (488/488 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_1169062_tt_96513 | so_1169062_tt_96513 | sta | 0.6 | last meaningful line 0.1 h ago (488/488 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_2176310_ff_2864 | so_2176310_ff_2864 | sta | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2176310_tt_2864 | so_2176310_tt_2864 | sta | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 2.3 | last meaningful line 0.0 h ago (135457/135457 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1180377 | dsdv_slice_c1x_C__t5 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 3.8 | last meaningful line 0.1 h ago (2255/2261 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | tt_setup_repair_grt | 3.7 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 2.0 | last meaningful line 1.0 h ago (1460/1461 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 1.7 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 4.6 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 147.9 |  | NO-DATA: no log found |  |
| intel3 | otc-1108399-1218 | 1108399 | short | 0.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1697871-30235 | 1697871 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 4.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 2.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-341861-21055 | 341861 | short | 1.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-861986-2313 | 861986 | short | 0.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-458464-2842 | 458464 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | s81col-c3-pv81a5dbf4-2939605-1 | s81col-c3-pv81a5dbf4-2939605 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81col-c3-pvfb42a1ad-2912504-1 | s81col-c3-pvfb42a1ad-2912504 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-scan4 | s81col-c3-pv0713a75a-1029543-scan4 | scan | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-2 | s81col-c3-pv8995e794-1885270 | route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 20.6 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | PROGRESS: drt_violations: falling inside the active iteration (2047 -> 1988) |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 5_1_grt | 3.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 26.8 | last meaningful line 7.0 h ago (58026/58026 lines) | PROGRESS: computing (2.62 cores), quiet 7.01 h < 12 h: silence is not a stall while the CP |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3026064 | dsdv_slice_c1x_C__t8 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 27 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-3434106 | dsdv_slice_c1x_C__t8 | 4_1_cts | 0.8 | repair_Violations best 0 last 0 rows 38 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-3584306 | dsdv_slice_lepe_mu_C__t1 | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 2.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 6.4 | drt_violations best 252235 last 252235 rows 1 | before-window best 252235, window best 252235 | PROGRESS: drt_violations: active iteration at 191300 < best completed total 252235 (in-ite |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 16.7 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 4.7 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 23.7 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 15.3 | last meaningful line 8.8 h ago (66695/66695 lines) | PROGRESS: computing (2.37 cores), quiet 8.76 h < 12 h: silence is not a stall while the CP |  |

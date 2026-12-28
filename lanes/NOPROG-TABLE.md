# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 05:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'YOUNG': 113, 'NO-DATA': 16, 'KEEP': 3, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 5.9 | drt_violations best 1077 last 1077 rows 13 | R5 iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 | DRT-BOX-STALL: iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | otc-235702-17672 | 235702 | drc | 47.4 | last meaningful line 23.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 25.7 | drt_violations best 3990 last 3990 rows 16 | before-window best 4107, window best 3990 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 6_report | 11.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-533149-0-check | ot-rb-533149-0-check | check | 0.0 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1369435-16427 | 1369435 | short | 1.5 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 4.4 | last meaningful line 1.3 h ago (23/23 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-1766156-17812 | 1766156 | short | 1.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | otc-183265-5893 | 183265 | short | 0.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2726519-10206 | 2726519 | deck | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-319290-21135 | 319290 | short | 2.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-465470-6900 | 465470 | obs | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 4.8 | last meaningful line 0.5 h ago (488/489 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.3 h ago (1340/1340 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 154.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-2359625-16461 | 2359625 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 1.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-9304-10855 | 9304 | short | 1.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 1.2 | overflow best 0.4054 last 0.4054 rows 20 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_3_place_gp | 3.8 | overflow best 0.0989 last 0.0989 rows 40 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 3.3 | last meaningful line 1.0 h ago (1731/1732 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 154.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2276463-0-check | ot-rb-2276463-0-check | check | 1.3 | last meaningful line 0.1 h ago (2558/2558 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | ot-rb-306588-0-check | ot-rb-306588-0-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-100928-1963 | 100928 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2479187-1716 | 2479187 | short | 1.2 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 1.0 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-302580-20219 | 302580 | eco | 0.0 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-303585-9274 | 303585 | eco | 0.0 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3042079-13310 | 3042079 | deck | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-304998-31594 | 304998 | eco | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3109262-4349 | 3109262 | tiled | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-335000-21091 | 335000 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3539213-25659 | 3539213 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-3601682-3764 | 3601682 | deep | 0.4 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3717705-29646 | 3717705 | deep | 0.3 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3853947-11326 | 3853947 | short | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-4106225-29953 | 4106225 | ins_040b_2 | 0.2 | last meaningful line 0.0 h ago (8/8 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-52310-24985 | 52310 | deep | 0.1 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 5.7 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | short | 1.9 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-95019-11038 | 95019 | plan2 | 0.1 |  | NO-DATA: empty log |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 1.6 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | short | 1.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | short | 0.7 | last meaningful line 0.4 h ago (19/19 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1563053 | dsdv_slice_c1x_C__t1 | 1_2_yosys | 0.9 | last meaningful line 0.1 h ago (478/478 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1566450 | dsdv_slice_c1x_C__t4 | 1_2_yosys | 0.9 | last meaningful line 0.1 h ago (483/483 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1557610 | dsdv_slice_c1x_C__t6 | 1_2_yosys | 0.9 | last meaningful line 0.1 h ago (492/492 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1828328 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (61779/61779 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | ot-rb-3032801-0-check | ot-rb-3032801-0-check | check | 0.2 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3059716-0-check | ot-rb-3059716-0-check | check | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3087567-0-check | ot-rb-3087567-0-check | check | 0.2 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-3176912-0-check | ot-rb-3176912-0-check | check | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3196324-0-check | ot-rb-3196324-0-check | check | 0.1 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3227045-0-check | ot-rb-3227045-0-check | check | 0.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-3286843-0-check | ot-rb-3286843-0-check | check | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1492652-31489 | 1492652 | deck | 0.9 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1897573-11191 | 1897573 | beol_new | 0.7 | last meaningful line -0.0 h ago (608/608 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2017571-29705 | 2017571 | chk_new | 0.6 | last meaningful line -0.0 h ago (198/198 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2099625-21292 | 2099625 | chk_plant | 0.6 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2593544-17811 | 2593544 | chk_new | 0.4 | last meaningful line -0.0 h ago (208/208 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2621647-31759 | 2621647 | chk_plant | 0.4 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2637682-30854 | 2637682 | obs | 0.4 | last meaningful line -0.0 h ago (529/529 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2659451-4328 | 2659451 | deck | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2670039-5186 | 2670039 | obs | 0.3 | last meaningful line -0.0 h ago (280/280 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2671618-25806 | 2671618 | obs | 0.3 | last meaningful line 0.0 h ago (276/276 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | short | 0.3 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2791416-13121 | 2791416 | deck | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2930970-10225 | 2930970 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | otc-2953324-10991 | 2953324 | deck | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2970655-15313 | 2970655 | deck | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3148318-4633 | 3148318 | asbuilt.yosys | 0.1 | last meaningful line -0.0 h ago (136629/136629 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3372510-8468 | 3372510 | w | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3375943-17612 | 3375943 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-3875137-26833 | 3875137 | short | 2.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | short | 2.0 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-427046-28944 | 427046 | short | 1.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | macros_only_3 | 1.2 | last meaningful line 0.1 h ago (200/200 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | so_2073008_short_f92deb259d | so_2073008_short_f92deb259d | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_2074122_ff_67596 | so_2074122_ff_67596 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | so_2074122_tt_67596 | so_2074122_tt_67596 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | tt_setup_repair | 5.9 | repair_Viol best 2 last 2 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 5_1_grt | 5.9 | grt_hold_TNS best 419.191 last 419.191 rows 3 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.3 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.6 | last meaningful line 0.0 h ago (2961/2961 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (54433/54433 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-0-check | ot-rb-1941800-0-check | check | 0.6 | last meaningful line 0.1 h ago (326/326 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-3902870-0-check | ot-rb-3902870-0-check | check | 0.1 | last meaningful line 0.0 h ago (11173/11173 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3922707-0-check | ot-rb-3922707-0-check | check | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 0.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2017937-27365 | 2017937 | dk | 0.6 |  | NO-DATA: empty log |  |
| epyc8 | otc-319884-6351 | 319884 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3276624-13710 | 3276624 | short_new | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3657906-2913 | 3657906 | chk_plant | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3765748-11931 | 3765748 | short | 2.1 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-422557-5932 | 422557 | short | 1.6 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-450588-3186 | 450588 | obs | 1.6 | last meaningful line 0.1 h ago (410/410 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 1.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.8319 last 0.8401 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1848396 | kv3_pv_v1n | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | generate_abstract | 10.9 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 10.4 | last meaningful line 0.2 h ago (412/413 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 4.6 | last meaningful line 0.5 h ago (421/422 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1254233 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 56.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3032305-0-check | ot-rb-3032305-0-check | check | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1064088-25978 | 1064088 | deck | 0.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-1326552-11892 | 1326552 | p_new | 0.8 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-2378925-399 | 2378925 | lec | 0.3 | LEC last write 0.3 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc9 | otc-2851914-30096 | 2851914 | deck | 2.1 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-2869440-8473 | 2869440 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2890783-16015 | 2890783 | deck | 2.0 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-3191855-10306 | 3191855 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-571188-20876 | 571188 | deck | 1.3 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-831567-1901 | 831567 | deck | 1.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 6_report | 13.4 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 6_report | 23.7 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | ot-rb-2956234-2-check_digest | ot-rb-2956234-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 154.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3810342-2-final.drc | ot-rb-3810342-2-final.drc | final.drc | 0.1 | last meaningful line 0.1 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 2.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 0.4 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3939081-6153 | 3939081 | short | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-4113218-641 | 4113218 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-579285-20424 | 579285 | short | 3.8 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | s81col-c3-pv110cabb8-3006012-1 | s81col-c3-pv110cabb8-3006012 | route | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81col-c3-pvf1445dce-1620887-1 | s81col-c3-pvf1445dce-1620887 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-4 | s81col-c3-pv8995e794-1885270 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 4_1_cts | 1.2 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 7.9 | last meaningful line 2.0 h ago (1719/2740 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 9.4 | last meaningful line 7.3 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 7.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 6.4 | last meaningful line 6.3 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 6.26 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | pregrt_ff_hold | 5.9 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 5_1_grt | 5.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.2 | last meaningful line 1.7 h ago (1596/2615 lines) | PROGRESS: log still growing |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 8.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-kv3_hub_Eo-2373479 | kv3_hub_Eo | 5_1_grt | 1.9 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 3_5_place_dp | 1.2 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_1_cts | 1.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 30.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

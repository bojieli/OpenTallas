# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 05:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 2, 'NO-PROGRESS': 1, 'YOUNG': 106, 'NO-DATA': 18, 'KEEP': 3, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 5.6 | drt_violations best 1211 last 1211 rows 12 | R5 iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 | DRT-BOX-STALL: iteration 10 report: 1556 of 1556 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc13 | otc-235702-17672 | 235702 | drc | 47.2 | last meaningful line 23.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 25.4 | drt_violations best 3990 last 3990 rows 16 | before-window best 4107, window best 3990 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-serdes__t16-2009062 | serdes__t16 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (422/422 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-2926596-0-check | ot-rb-2926596-0-check | check | 0.0 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1369435-16427 | 1369435 | short | 1.0 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | ext_cftx | 3.9 | last meaningful line 0.8 h ago (23/23 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1766156-17812 | 1766156 | short | 0.9 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-2726519-10206 | 2726519 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-2852996-19070 | 2852996 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2949187-22437 | 2949187 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2950891-23149 | 2950891 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-319290-21135 | 319290 | short | 1.8 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-369944-21981 | 369944 | short | 1.8 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 4.5 | last meaningful line 0.4 h ago (486/487 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.1 h ago (1340/1340 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 154.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2045597-0-check | ot-rb-2045597-0-check | check | 0.1 | last meaningful line 0.0 h ago (296/296 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1782954-16139 | 1782954 | short | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-808693-19536 | 808693 | short | 1.0 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-9304-10855 | 9304 | short | 1.7 | last meaningful line 0.4 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-2372418 | kv3_pv_v1n | 3_3_place_gp | 1.0 | overflow best 0.5841 last 0.5841 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_3_place_gp | 3.5 | overflow best 0.0989 last 0.0989 rows 40 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 3.1 | last meaningful line 0.8 h ago (1731/1732 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 154.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2276463-0-check | ot-rb-2276463-0-check | check | 1.1 | last meaningful line 0.1 h ago (2554/2554 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | ot-rb-3255622-1-check_digest | ot-rb-3255622-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-3533336-0-check | ot-rb-3533336-0-check | check | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2479187-1716 | 2479187 | short | 0.9 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-2636947-10226 | 2636947 | short | 0.7 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3042079-13310 | 3042079 | deck | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3109262-4349 | 3109262 | deep | 0.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3153145-28432 | 3153145 | tiled | 0.3 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3202644-15252 | 3202644 | tiled | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3539213-25659 | 3539213 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-3601682-3764 | 3601682 | deep | 0.1 | last meaningful line 0.0 h ago (25/25 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3717705-29646 | 3717705 | deep | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3853947-11326 | 3853947 | short | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 5.4 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-854332-4658 | 854332 | short | 1.7 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1a-pva2370bfd | sfcol3-m1v1a-pva2370bfd | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvc6132d1e_v2 | sfcol3-m1v1g-pvc6132d1e_v2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | sfcol3-m1v1g-pvf1445dce_v2 | sfcol3-m1v1g-pvf1445dce_v2 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t1-1563053 | dsdv_slice_c1x_C__t1 | 1_2_yosys | 0.6 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1566450 | dsdv_slice_c1x_C__t4 | 1_2_yosys | 0.6 | last meaningful line -0.0 h ago (144/144 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-1557610 | dsdv_slice_c1x_C__t6 | 1_2_yosys | 0.6 | last meaningful line -0.0 h ago (143/143 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-1828328 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (88/88 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 2.0 | last meaningful line 0.0 h ago (61688/61688 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-1492652-31489 | 1492652 | deck | 0.7 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1520468-31512 | 1520468 | core | 0.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1695360-30746 | 1695360 | core | 0.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1858805-31657 | 1858805 | short_new | 0.4 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1897573-11191 | 1897573 | chk_in | 0.4 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2017571-29705 | 2017571 | chk_in | 0.4 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2042577-17081 | 2042577 | core | 0.4 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2052653-23259 | 2052653 | beol_new | 0.4 | last meaningful line -0.0 h ago (287/287 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2099625-21292 | 2099625 | chk_new | 0.3 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2198363-27718 | 2198363 | deck | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2497892-8604 | 2497892 | deck | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-2593544-17811 | 2593544 | chk_plant | 0.1 | last meaningful line -0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2621647-31759 | 2621647 | chk_plant | 0.1 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2637682-30854 | 2637682 | obs | 0.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2659451-4328 | 2659451 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2670039-5186 | 2670039 | obs | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2671618-25806 | 2671618 | obs | 0.1 | last meaningful line 0.0 h ago (101/101 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2690624-30690 | 2690624 | rr | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2706427-31713 | 2706427 | gds | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2710016-15022 | 2710016 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2791416-13121 | 2791416 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2827487-18208 | 2827487 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2836387-30179 | 2836387 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2841307-2494 | 2841307 | deck | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2864988-22677 | 2864988 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3875137-26833 | 3875137 | gds | 1.9 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | gds | 1.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-427046-28944 | 427046 | gds | 1.4 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-972688-2600 | 972688 | deck_pin | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | pvso-uatt-sta | pvso-uatt-sta | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | so_2074122_ff_67596 | so_2074122_ff_67596 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_2074122_tt_67596 | so_2074122_tt_67596 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 5_1_grt | 5.7 | grt_hold_TNS best 419.2 last 419.2 rows 2 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (54163/54164 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.4 | last meaningful line 0.3 h ago (178/178 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (54111/54111 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ot-rb-1941800-0-check | ot-rb-1941800-0-check | check | 0.4 | last meaningful line 0.1 h ago (322/322 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1847282-16547 | 1847282 | short | 0.5 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2017937-27365 | 2017937 | deck | 0.4 | last meaningful line 0.0 h ago (577/577 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-319884-6351 | 319884 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-3252407-27760 | 3252407 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3765748-11931 | 3765748 | short | 1.9 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-4043115-16279 | 4043115 | deck | 1.7 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-422557-5932 | 422557 | short | 1.4 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-450588-3186 | 450588 | obs | 1.3 | last meaningful line 0.0 h ago (406/406 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-888568-22735 | 888568 | short | 1.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-986659 | dsdv_slice_c1x_C__t8 | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (98/98 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-1848396 | kv3_pv_v1n | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 6_report | 10.6 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 10.2 | last meaningful line 0.3 h ago (408/409 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 4.3 | last meaningful line 0.3 h ago (421/422 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t1-1254233 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.5 | repair_Viol best 5221 last 5221 rows 607 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 56.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2171849-1-check_digest | ot-rb-2171849-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1064088-25978 | 1064088 | deck | 0.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1326552-11892 | 1326552 | p_new | 0.5 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2346867-4737 | 2346867 | plan4 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | otc-2378925-399 | 2378925 | lec | 0.0 | LEC last write 0.0 h ago | YOUNG: evidence 0.0 h < 6 h |  |
| epyc9 | otc-2851914-30096 | 2851914 | deck | 1.8 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-2890783-16015 | 2890783 | deck | 1.8 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-571188-20876 | 571188 | deck | 1.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-831567-1901 | 831567 | deck | 0.8 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 6_report | 13.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 6_report | 23.4 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-2956234-0-check | ot-rb-2956234-0-check | check | 0.6 | last meaningful line 0.1 h ago (8098/8098 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2784863-4268 | 2784863 | sup | 0.8 | last meaningful line 0.3 h ago (21/21 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2832474 | dsdv_slice_c1x_C__t5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_hub_Eo-2373479 | kv3_hub_Eo | 5_1_grt | 1.6 | last meaningful line 0.2 h ago (487/1498 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 8.4 | last meaningful line 0.2 h ago (213/213 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (213/213 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 154.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-3810342-0-digest | ot-rb-3810342-0-digest | digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 2.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 4.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-3623520-17840 | 3623520 | short | 0.4 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3798292-22897 | 3798292 | short | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | short | 3.6 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc14 | s81col-c3-pv110cabb8-3006012-1 | s81col-c3-pv110cabb8-3006012 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81col-c3-pvf1445dce-1620887-1 | s81col-c3-pvf1445dce-1620887 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-fit3 | s81col-c3-pv8995e794-1885270-fit3 | core3 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 10.9 | drt_violations best 1310 last 1310 rows 4 | before-window best 277463, window best 1310 | PROGRESS: drt_violations improved 99.5 % in window |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 7.4 | last meaningful line 1.5 h ago (1719/2734 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 9.1 | last meaningful line 7.0 h ago (646/646 lines) | PROGRESS: computing (1 cores), quiet 7 h < 12 h: silence is not a stall while the CPU work |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 6.1 | last meaningful line 6.0 h ago (19/19 lines) | PROGRESS: computing (1 cores), quiet 6.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 4_2_tapbal_grt | 5.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | tt_setup_repair | 5.7 | repair_Violations best 0 last 0 rows 13 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | pregrt_ff_hold | 5.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.0 | last meaningful line 1.5 h ago (1596/2611 lines) | PROGRESS: log still growing |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 8.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 30.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |

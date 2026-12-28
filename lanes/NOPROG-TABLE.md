# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 14:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 118, 'NO-DATA': 21, 'KEEP': 1, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 56.7 | last meaningful line 25.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 19.7 | drt_violations best 7813 last 7813 rows 11 | before-window best 358461, window best 7813 | R5 iteration 10 report: 5902  | DRT-BOX-STALL: iteration 10 report: 5902 of 7813 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 34.9 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2687916 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.6 | last meaningful line 0.5 h ago (1573/2611 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3004951 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.6 | last meaningful line 0.5 h ago (1573/2611 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-861589 | svc_lo_dsdv_svc_rs_w__t1 | net_load | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-902518-0-check | ot-rb-902518-0-check | check | 0.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1001583-20826 | 1001583 | rr | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1080007-20442 | 1080007 | gds | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-1426869-11182 | 1426869 | short | 2.8 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-166111-4629 | 166111 | short | 0.7 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | short_in | 5.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3241931-19715 | 3241931 | short | 1.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | beol_in | 4.3 | last meaningful line 0.0 h ago (1865/1865 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3632207-834 | 3632207 | short | 1.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-3948412-13360 | 3948412 | deck | 3.9 | last meaningful line 0.8 h ago (75/75 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | otc-568258-16790 | 568258 | deck | 0.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-944093-26896 | 944093 | rr | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1462076_ff_37226 | so_1462076_ff_37226 | s2close.queue | 5.4 | last meaningful line 5.3 h ago (2/2 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 5.4 | last meaningful line 5.3 h ago (2/2 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 6_report | 14.0 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 2_1_floorplan | 0.8 | last meaningful line 0.3 h ago (1422/1422 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 4.1 | last meaningful line 0.0 h ago (2585/2585 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 164.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1406784-0-check | ot-rb-1406784-0-check | check | 0.1 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ot-rb-1445076-0-check | ot-rb-1445076-0-check | check | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1061581-2147 | 1061581 | gds | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-1092933-27959 | 1092933 | p_new | 0.3 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1160459-7671 | 1160459 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1177960-12000 | 1177960 | c1 | 0.2 | last meaningful line 0.2 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1203810-13507 | 1203810 | gen_lint_yosys | 0.2 | last meaningful line 0.1 h ago (11/11 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1226911-31029 | 1226911 | rr | 0.2 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1381369-13948 | 1381369 | w | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1381728-25632 | 1381728 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1388327-3752 | 1388327 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1469693-17973 | 1469693 | w | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1748188-1484 | 1748188 | deck | 2.9 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-295056-7700 | 295056 | gds | 0.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-2963432-2243 | 2963432 | beol_in | 5.2 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3156260-15466 | 3156260 | gds | 1.8 |  | NO-DATA: empty log |  |
| epyc13 | otc-3306198-10467 | 3306198 | gds_new | 4.9 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-778101-26838 | 778101 | w | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-934178-1961 | 934178 | gds | 3.5 |  | NO-DATA: empty log |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 2.6 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | svchirev-grtprobe-t1v5-1242983 | svchirev-grtprobe-t1v5 | grt | 0.2 | last meaningful line 0.1 h ago (50/51 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-930950 | kv3_pv_v1n | 3_5_place_dp | 4.5 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-569625 | svc_hi_dsdv_svc_rs__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 5.5 | last meaningful line 0.0 h ago (54421/54421 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.6609 last 0.6609 rows 20 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 163.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3709389-2-check_digest | ot-rb-3709389-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 2.6 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-2483965-12272 | 2483965 | short | 2.6 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-2661179-29361 | 2661179 | short | 2.5 | last meaningful line 0.2 h ago (16/16 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | otc-2920-22095 | 2920 | short | 0.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-336273-410 | 336273 | short | 0.4 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 1.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-3526860-26314 | 3526860 | deck | 1.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-3567043-23481 | 3567043 | short | 1.5 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-3876058-11188 | 3876058 | short | 1.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-412021-30759 | 412021 | deck | 0.3 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-449059-28716 | 449059 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-458442-2126 | 458442 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-473302-1457 | 473302 | deck_pin | 0.3 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-502857-32668 | 502857 | short | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-540134-3769 | 540134 | deck | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | short_in | 4.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-679420-15339 | 679420 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-683205-29689 | 683205 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-701028-26198 | 701028 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-714171-1751 | 714171 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-730018-32635 | 730018 | gds | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pv81a5dbf4_v2 | sfcol3-m1v1g-pv81a5dbf4_v2 | short | 2.6 | last meaningful line 0.4 h ago (46/46 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-1238770 | dsdv_slice_c1x_C__t4 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-312950 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 3.3 | repair_Violations best 1443 last 1443 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-538287 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 3.2 | overflow best 0.1939 last 0.7834 rows 4851 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | ot-rb-1176807-2-check_gaps | ot-rb-1176807-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-3437705-2-check_digest | ot-rb-3437705-2-check_digest | check_digest | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | ot-rb-863495-0-check | ot-rb-863495-0-check | check | 0.4 | last meaningful line 0.1 h ago (318/318 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1000052-27857 | 1000052 | short | 0.3 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1101397-31030 | 1101397 | short | 3.1 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1204951-16967 | 1204951 | fd_d6d40f1e1de9 | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1211787-29315 | 1211787 | fd_d6d40f1e1de9 | 0.1 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1272445-24984 | 1272445 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-2681027-26780 | 2681027 | short | 2.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3114265-22534 | 3114265 | short | 1.6 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-875745-30738 | 875745 | short | 0.3 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-1923624 | coll_core | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (2045/2045 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 5.0 | drt_violations best 159756 last 159756 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 4.4 | drt_violations best 214173 last 214173 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3975728 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.8 | last meaningful line 1.7 h ago (1600/2615 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | ot-rb-1997817-1-check | ot-rb-1997817-1-check | check | 0.3 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-2328181-0-check | ot-rb-2328181-0-check | check | 0.2 | last meaningful line 0.1 h ago (11297/11297 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | short_in | 5.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | otc-2344863-8570 | 2344863 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2549944-28864 | 2549944 | gds | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 6.1 | last meaningful line 2.0 h ago (37/37 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | otc-543240-24763 | 543240 | short | 1.5 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-638579-18340 | 638579 | short | 1.4 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_2205948_ff_74071 | so_2205948_ff_74071 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2205948_tt_74071 | so_2205948_tt_74071 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2292944_ff_521 | so_2292944_ff_521 | sta | 0.2 | last meaningful line 0.0 h ago (767/767 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2292944_tt_521 | so_2292944_tt_521 | sta | 0.2 | last meaningful line 0.0 h ago (765/765 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 3.6 | repair_TNS best 28965 last 28965 rows 127 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 3.5 | repair_TNS best 24593.9 last 24593.9 rows 96 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 66.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1476174-29625 | 1476174 | short | 2.9 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-1912856-13888 | 1912856 | short | 2.5 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-197639-12953 | 197639 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2865395-24549 | 2865395 | deck | 1.5 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2934214-22931 | 2934214 | deck | 1.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-3082195-28525 | 3082195 | deck | 1.4 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | otc-3802197-18284 | 3802197 | deck | 0.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-3831446-2562 | 3831446 | deck | 0.6 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-4051001-18870 | 4051001 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-624935-25102 | 624935 | short_in | 3.8 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | short_new | 3.6 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 6.5 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 6.5 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 10.6 | last meaningful line 0.2 h ago (430/431 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 6.4 | last meaningful line 0.2 h ago (62555/62555 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 164.2 |  | NO-DATA: no log found |  |
| intel3 | otc-1011723-31477 | 1011723 | beol_in | 5.2 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-1116743-13244 | 1116743 | short | 0.9 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-1181075-19935 | 1181075 | short_in | 5.0 | last meaningful line 1.3 h ago (86/86 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-1581111-7582 | 1581111 | chk_new | 4.6 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 4.4 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-1852106-18828 | 1852106 | short_new | 4.4 | last meaningful line 1.0 h ago (86/86 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | chk_new | 4.3 | last meaningful line 0.2 h ago (119/119 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | short_in | 4.2 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-2042834-24258 | 2042834 | short | 4.2 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel3 | otc-2196181-30339 | 2196181 | short | 4.0 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel3 | otc-3425679-23117 | 3425679 | short | 2.7 | last meaningful line 0.1 h ago (52/52 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-3507601-17477 | 3507601 | short | 2.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | otc-3607632-18352 | 3607632 | short | 2.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel3 | otc-372382-5812 | 372382 | short | 1.6 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | so_1612566_ff_85719 | so_1612566_ff_85719 | sta | 0.2 | last meaningful line 0.1 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | so_1612566_tt_85719 | so_1612566_tt_85719 | sta | 0.4 | last meaningful line 0.0 h ago (58089/58089 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2286345 | s2eco-dp_col_h10_r0_p1__t1 | route | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 13.7 | last meaningful line 9.0 h ago (13/13 lines) | PROGRESS: computing (1 cores), quiet 9 h < 12 h: silence is not a stall while the CPU work |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 10.9 | overflow best 0.3199 last 0.4663 rows 73 | before-window best 0.5362, window best 0.3199 | PROGRESS: overflow improved 40.3 % in window |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 15.1 | drt_violations best 559 last 559 rows 24 | before-window best 738, window best 559 | PROGRESS: drt_violations improved 24.3 % in window |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443 | dsdv_eng_rr_e_hw16 | 5_1_grt | 1.0 | repair_TNS best 0 last 0 rows 23 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443-lec | dsdv_eng_rr_e_hw16 | 5_1_grt | 0.9 | repair_TNS best 0 last 0 rows 22 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 12.6 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best 708968 | PROGRESS: drt_violations: active iteration at 545891 < best completed total 708968 (in-ite |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-344584 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 3.3 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-kv3_pv_v1-2949482 | kv3_pv_v1 | 4_1_cts | 6.7 | last meaningful line 0.3 h ago (19381/19381 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 7.1 | last meaningful line 1.3 h ago (1799/1800 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | postcts_gate_TT | 10.4 | last meaningful line 0.3 h ago (37/37 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 7.1 | last meaningful line 0.0 h ago (54894/54894 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 11.6 | last meaningful line 0.0 h ago (63144/63144 lines) | PROGRESS: log still growing |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 14:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 1, 'YOUNG': 123, 'NO-DATA': 10, 'KEEP': 1, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 56.2 | last meaningful line 25.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 34.4 | drt_violations best 3912 last 13238 rows 18 | before-window best 3912, window best - | R5 iteration 15 report: 2460 of 3 | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1152545 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (51598/51598 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2687916 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (1573/1577 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3004951 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (1573/1577 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | ot-rb-179658-0-check | ot-rb-179658-0-check | check | 0.2 | last meaningful line 0.0 h ago (5579/5579 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | ot-rb-4173838-0-check | ot-rb-4173838-0-check | check | 0.3 | last meaningful line 0.0 h ago (11792/11792 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1426869-11182 | 1426869 | short | 2.3 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-166111-4629 | 166111 | short | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-186226-15879 | 186226 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | beol_in | 4.7 | last meaningful line 0.0 h ago (821/821 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-310426-6397 | 310426 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3241931-19715 | 3241931 | short | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | beol_in | 3.8 | last meaningful line 0.0 h ago (230/230 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3632207-834 | 3632207 | short | 0.7 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-3907118-10547 | 3907118 | deck | 0.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3948412-13360 | 3948412 | deck | 3.4 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | so_1462076_ff_37226 | so_1462076_ff_37226 | s2close.queue | 4.9 | last meaningful line 4.8 h ago (2/2 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 4.9 | last meaningful line 4.8 h ago (2/2 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 6_1_fill | 13.5 | last meaningful line 0.2 h ago (35/35 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_Wi-279015 | kv3_hub_Wi | 2_1_floorplan | 0.3 | repair_Viol best 2755 last 2755 rows 852 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 10.4 | overflow best 0.3199 last 0.4777 rows 52 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 3.6 | last meaningful line 0.3 h ago (232/232 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443 | dsdv_eng_rr_e_hw16 | 5_1_grt | 0.5 | repair_TNS best 4810.48 last 4810.48 rows 30 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | klegacy-dsdv_eng_rr_e_hw16-16443-lec | dsdv_eng_rr_e_hw16 | 5_1_grt | 0.4 | repair_TNS best 4810.48 last 4810.48 rows 30 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 163.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1883315-2-check_digest | ot-rb-1883315-2-check_digest | check_digest | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | ot-rb-364360-0-check | ot-rb-364360-0-check | check | 0.2 | last meaningful line 0.0 h ago (227/227 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1748188-1484 | 1748188 | deck | 2.4 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-181739-24025 | 181739 | merged | 0.4 | last meaningful line -0.0 h ago (1880/1880 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-295056-7700 | 295056 | short | 0.3 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | gds_new | 4.7 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3156260-15466 | 3156260 | short | 1.3 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | chk_plant | 4.4 | last meaningful line 0.2 h ago (271/271 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-442616-31722 | 442616 | apply | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-516775-10561 | 516775 | rr | 0.1 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-538839-7898 | 538839 | w | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-596901-6323 | 596901 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-612037-18793 | 612037 | rr | 0.1 | last meaningful line 0.0 h ago (280/280 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-652523-13352 | 652523 | w | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-736546-29485 | 736546 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-933336-16621 | 933336 | short | 3.0 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-934178-1961 | 934178 | short | 3.0 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | sfs81_rt_t27_ffix | sfs81_rt_t27_ffix | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | so_641034_ff_60061 | so_641034_ff_60061 | sta | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_641034_tt_60061 | so_641034_tt_60061 | sta | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-930950 | kv3_pv_v1n | 3_4_place_resized | 4.0 | last meaningful line 0.1 h ago (870/870 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 5.0 | last meaningful line -0.0 h ago (24530/24530 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4029090 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7912 last 0.7912 rows 7 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 163.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-139940-0-check | ot-rb-139940-0-check | check | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-26348-1-check_digest | ot-rb-26348-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-3709389-0-check | ot-rb-3709389-0-check | check | 0.8 | last meaningful line 0.1 h ago (6181/6181 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | ot-rb-4013-1-check | ot-rb-4013-1-check | check | 0.1 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-155572-9775 | 155572 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1956030-31087 | 1956030 | short | 2.9 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-217912-27474 | 217912 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2189791-27263 | 2189791 | short | 2.5 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-238779-31786 | 238779 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2482734-19039 | 2482734 | short | 2.1 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2483965-12272 | 2483965 | short | 2.1 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2661179-29361 | 2661179 | short | 2.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2920-22095 | 2920 | short | 0.3 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 1.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3526860-26314 | 3526860 | deck | 1.0 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-3567043-23481 | 3567043 | short | 1.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3876058-11188 | 3876058 | short | 0.6 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | short_in | 4.3 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1g-pv81a5dbf4_v2 | sfcol3-m1v1g-pv81a5dbf4_v2 | short | 2.1 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-312950 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 2.8 | overflow best 0.1825 last 0.1904 rows 253 | YOUNG: stage 1.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-344584 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 2.8 | overflow best 0.1924 last 0.1979 rows 195 | YOUNG: stage 0.9 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1347269 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.4 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-538287 | svc_hi_dsdv_svc_rs__t6 | 3_3_place_gp | 2.7 | overflow best 0.4277 last 0.4944 rows 2106 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | ot-rb-3437705-0-check | ot-rb-3437705-0-check | check | 0.9 | last meaningful line 0.1 h ago (118934/118934 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-1101397-31030 | 1101397 | short | 2.6 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-168179-24957 | 168179 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-2066869-27034 | 2066869 | short | 1.9 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-244430-23735 | 244430 | beol_c | 0.2 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2681027-26780 | 2681027 | short | 1.5 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3114265-22534 | 3114265 | short | 1.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-374380-23339 | 374380 | deck | 0.2 | last meaningful line 0.0 h ago (18/18 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-588906-19361 | 588906 | beol_c | 0.0 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-595239-13191 | 595239 | base.cdrc | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_ucie-1523500 | coll_ucie | 3_3_place_gp | 0.3 | overflow best 0.1377 last 0.1523 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949482 | kv3_pv_v1 | 4_1_cts | 6.2 | last meaningful line 0.0 h ago (19318/19318 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 4.5 | drt_violations best 159756 last 159756 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 3.9 | drt_violations best 214173 last 214173 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3975728 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 5.3 | last meaningful line 1.3 h ago (1600/2613 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-1365609-18196 | 1365609 | route | 0.4 | last meaningful line 0.0 h ago (1009/1009 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1545560-11785 | 1545560 | flat | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | short_in | 5.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-1838804-32270 | 1838804 | plan5 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 5.6 | last meaningful line 1.5 h ago (37/37 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-3995250-23382 | 3995250 | deck | 1.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-543240-24763 | 543240 | short | 1.0 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-638579-18340 | 638579 | short | 0.9 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 3.1 | repair_TNS best 74702.7 last 74702.7 rows 12 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 2.9 | repair_Viol best 205 last 205 rows 14 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 65.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3892233-0-check | ot-rb-3892233-0-check | check | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1476174-29625 | 1476174 | short | 2.4 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-1912856-13888 | 1912856 | short | 2.0 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-2342803-7911 | 2342803 | deck | 1.6 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-2865395-24549 | 2865395 | deck | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-2934214-22931 | 2934214 | deck | 1.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-3082195-28525 | 3082195 | deck | 0.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3802197-18284 | 3802197 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3831446-2562 | 3831446 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-624935-25102 | 624935 | short_in | 3.3 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | beol_in | 3.1 | last meaningful line 0.0 h ago (1283/1283 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-837497-14226 | 837497 | run | 3.1 | last meaningful line 2.3 h ago (11/11 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | abstract_exact | 32.4 | last meaningful line 1.2 h ago (10/10 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 6.0 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 6.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 5_1_grt | 9.9 | last meaningful line 0.0 h ago (2316/2322 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 10.1 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (62364/62364 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 163.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1011723-31477 | 1011723 | short_new | 4.7 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-1116743-13244 | 1116743 | short | 0.4 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-1181075-19935 | 1181075 | short_in | 4.5 | last meaningful line 0.8 h ago (86/86 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | otc-1581111-7582 | 1581111 | short_in | 4.1 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | short_new | 3.9 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-1852106-18828 | 1852106 | short_new | 3.9 | last meaningful line 0.5 h ago (86/86 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | plant | 3.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | short_in | 3.7 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-2042834-24258 | 2042834 | short | 3.7 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel3 | otc-2196181-30339 | 2196181 | short | 3.5 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-3425679-23117 | 3425679 | short | 2.2 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-3507601-17477 | 3507601 | short | 2.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | otc-3607632-18352 | 3607632 | short | 2.0 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel3 | otc-372382-5812 | 372382 | short | 1.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-795120-9895 | 795120 | short | 4.9 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel3 | otc-1543763-544 | 1543763 | rail_before | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 13.2 | last meaningful line 8.5 h ago (13/13 lines) | PROGRESS: computing (1 cores), quiet 8.5 h < 12 h: silence is not a stall while the CPU wo |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 14.6 | drt_violations best 559 last 559 rows 24 | before-window best 738, window best 559 | PROGRESS: drt_violations improved 24.3 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 12.1 | drt_violations best 708968 last 708968 rows 1 | before-window best 708968, window best 708968 | PROGRESS: drt_violations: active iteration at 545891 < best completed total 708968 (in-ite |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_1_grt | 1.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 19.2 | drt_violations best 10746 last 10746 rows 10 | before-window best 358461, window best 10746 | PROGRESS: drt_violations improved 97.0 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 6.6 | last meaningful line 0.7 h ago (1799/1800 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-877964 | dsdv_slice_c1x_C__t5 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 20 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 6.6 | last meaningful line 0.0 h ago (54559/54559 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 11.1 | last meaningful line 0.0 h ago (63098/63098 lines) | PROGRESS: log still growing |  |

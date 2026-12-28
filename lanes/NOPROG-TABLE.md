# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 12:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 1, 'YOUNG': 128, 'NO-DATA': 24, 'KEEP': 3, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 53.9 | last meaningful line 25.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 25.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 32.2 | drt_violations best 3912 last 13238 rows 18 | before-window best 3990, window best 3912 | NO-PROGRESS: drt_violations best 3912 vs 3990 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 9.8 | grt rounds 11 overflow 5:265722 -> 6:243241 -> 7:235678 -> 8:241065 -> 9:231740 -> 10:228425 | GRT-LABEL: DESIGN-FAIL: overflow 228425 at round 10 > 1000 |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1152545 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2687916 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.9 | last meaningful line 0.1 h ago (1453/1453 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-525925 | svc_lo_dsdv_svc_rs_w__t1 | port_bind | 0.7 |  | NO-DATA: empty log |  |
| epyc10 | ot-rb-2737195-2-check_digest | ot-rb-2737195-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1273297-29854 | 1273297 | deck | 0.2 |  | NO-DATA: empty log |  |
| epyc10 | otc-1412431-4756 | 1412431 | cd | 0.1 | last meaningful line 0.1 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1426869-11182 | 1426869 | short | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1460555-27402 | 1460555 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1468123-25348 | 1468123 | plan | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | otc-1893138-10840 | 1893138 | chk_plant | 2.4 | last meaningful line 0.5 h ago (126/126 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-2463148-22408 | 2463148 | short | 2.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-269492-281 | 269492 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | chk_new | 1.5 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3948412-13360 | 3948412 | deck | 1.1 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-433816-11324 | 433816 | deck | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-55154-23844 | 55154 | deck | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-603339-4770 | 603339 | short | 0.7 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | otc-815247-14476 | 815247 | base | 0.5 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-997891-13384 | 997891 | short | 3.0 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | sfcol3-route53 | sfcol3-route53 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | so_1075306_pg_30281 | so_1075306_pg_30281 | pg_check | 0.1 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | so_1462076_ff_37226 | so_1462076_ff_37226 | s2close.queue | 2.7 | last meaningful line 2.6 h ago (2/2 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | so_1462076_tt_37226 | so_1462076_tt_37226 | s2close.queue | 2.7 | last meaningful line 2.6 h ago (2/2 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t2-268287 | ot_s81sl_kv_leaf__t2 | 3_3_place_gp | 8.2 | overflow best 0.5362 last 0.5362 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t14-3451091 | serdes__t14 | 5_2_route | 2.1 | last meaningful line 0.3 h ago (417/418 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-1469932 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 3.7 | last meaningful line 0.0 h ago (61234/61234 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-88198 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.4 | overflow best 0.5629 last 0.5629 rows 23 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 161.4 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1322259-0-check | ot-rb-1322259-0-check | check | 0.4 | last meaningful line 0.0 h ago (429/429 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-1169783-20842 | 1169783 | deck | 0.6 |  | NO-DATA: empty log |  |
| epyc13 | otc-1481174-5206 | 1481174 | obs | 0.3 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1528962-8116 | 1528962 | rr | 0.3 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1531633-19720 | 1531633 | rr | 0.3 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1565319-13911 | 1565319 | deck | 0.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1644487-31743 | 1644487 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1711095-19291 | 1711095 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1748188-1484 | 1748188 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2098335-535 | 2098335 | short | 3.2 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-2293804-3791 | 2293804 | short | 3.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | chk_plant | 2.5 | last meaningful line 0.3 h ago (128/128 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-3185840-4825 | 3185840 | short | 2.3 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | chk_in | 2.2 | last meaningful line 0.2 h ago (127/127 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3383055-14767 | 3383055 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-3482030-29233 | 3482030 | short | 2.0 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-933336-16621 | 933336 | short | 0.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-934178-1961 | 934178 | short | 0.8 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | sfs81_rt_t27_tt_orig | sfs81_rt_t27_tt_orig | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | sfs81_rt_t4_tt_orig | sfs81_rt_t4_tt_orig | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1p3__r838481cd7-4117686 | kv3_hg_v1p3__r838481cd7 | 3_5_place_dp | 2.9 | last meaningful line 0.1 h ago (241/241 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hub_Wo-995346 | kv3_hub_Wo | 3_3_place_gp | 1.7 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1119979 | kv3_pv_v1n | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (26411/26411 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-930950 | kv3_pv_v1n | 3_1_place_gp_skip_io | 1.8 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-1599670 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2099 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 2.8 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 160.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2337519-0-check | ot-rb-2337519-0-check | check | 0.0 | last meaningful line 0.0 h ago (106/106 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1306465-20674 | 1306465 | short | 1.4 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1956030-31087 | 1956030 | short | 0.6 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-2065508-2101 | 2065508 | det | 0.4 | last meaningful line 0.3 h ago (233/233 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-2106800-21168 | 2106800 | gds | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2146692-22285 | 2146692 | deck | 0.3 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2189791-27263 | 2189791 | short | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2200233-5462 | 2200233 | deck | 0.2 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2203751-14855 | 2203751 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2248744-3671 | 2248744 | deck | 0.1 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3601096-8822 | 3601096 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-4121767-19574 | 4121767 | short | 2.9 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-657230-7665 | 657230 | short | 2.1 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | chk_in | 2.1 | last meaningful line 0.1 h ago (253/253 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_2311684_short_176bcbd13e | so_2311684_short_176bcbd13e | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-312950 | dsdv_slice_c1x_C__t6 | 3_3_place_gp | 0.6 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-344584 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1347269 | kv3_pv_v1n | 2_1_floorplan | 0.1 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t6-538287 | svc_hi_dsdv_svc_rs__t6 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6323 last 0.6323 rows 26 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-2943762 | svc_lo_dsdv_svc_rs__t2 | 5_1_grt | 4.1 | last meaningful line 0.3 h ago (1729/1735 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc7 | ot-rb-1542339-0-check | ot-rb-1542339-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ot-rb-4009037-1-check | ot-rb-4009037-1-check | check | 0.2 | last meaningful line 0.1 h ago (317/317 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1101397-31030 | 1101397 | short | 0.3 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1176882-5263 | 1176882 | chkp | 0.3 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1249846-25468 | 1249846 | planted | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1369215-5059 | 1369215 | short | 2.7 | last meaningful line 0.9 h ago (37/37 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-2591019-17128 | 2591019 | short | 1.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2772583-19140 | 2772583 | deck | 1.8 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-2797621-2050 | 2797621 | short | 1.8 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3293226-25609 | 3293226 | short | 1.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3915362-16742 | 3915362 | short | 1.0 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-4144591-15603 | 4144591 | short | 0.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-530716-10460 | 530716 | short | 0.4 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949482 | kv3_pv_v1 | 4_1_cts | 3.9 | last meaningful line 0.5 h ago (18640/18640 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1-2949989 | kv3_pv_v1 | 4_1_cts | 3.9 | last meaningful line 0.3 h ago (18750/18750 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | 5_2_route | 2.2 | last meaningful line 0.3 h ago (434/435 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 1.6 | last meaningful line 0.3 h ago (422/423 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3975728 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.1 | last meaningful line 1.3 h ago (1479/1479 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-4082429 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 8.3 | last meaningful line 1.7 h ago (3603/4618 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | ot-rb-1795115-0-check | ot-rb-1795115-0-check | check | 1.3 | last meaningful line 0.0 h ago (375684/375684 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-2686153-0-check | ot-rb-2686153-0-check | check | 0.6 | last meaningful line 0.1 h ago (11305/11305 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-2769902-0-check | ot-rb-2769902-0-check | check | 0.5 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1106611-12886 | 1106611 | short | 1.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | otc-1321087-31913 | 1321087 | route | 1.7 | last meaningful line 0.1 h ago (437/437 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | chk_in | 2.9 | last meaningful line 0.2 h ago (263/263 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-3620863-20994 | 3620863 | short | 3.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | so_2754077_ff_37413 | so_2754077_ff_37413 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2754077_tt_37413 | so_2754077_tt_37413 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | 4_1_cts | 0.9 | last meaningful line 0.0 h ago (18581/18581 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (18161/18162 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 4.3 | last meaningful line 1.0 h ago (1793/1794 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 63.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-764026-0-check | ot-rb-764026-0-check | check | 0.9 | last meaningful line 0.1 h ago (118748/118748 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-108893-15641 | 108893 | deck | 1.6 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-1093676-18795 | 1093676 | deck | 0.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1476174-29625 | 1476174 | short | 0.2 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1576139-10620 | 1576139 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2308392-25349 | 2308392 | short | 3.4 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-4124191-29773 | 4124191 | deck | 1.7 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-426033-24670 | 426033 | deck | 1.2 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-623565-15152 | 623565 | m1v1 | 1.1 |  | NO-DATA: empty log |  |
| epyc9 | otc-624935-25102 | 624935 | p_new | 1.0 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | p_new | 0.9 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-837497-14226 | 837497 | run | 0.8 | last meaningful line 0.2 h ago (11/11 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-889313-23111 | 889313 | obs | 0.8 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | so_1420476_ff_37417 | so_1420476_ff_37417 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | so_1420476_tt_37417 | so_1420476_tt_37417 | signoff | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | svchi-spread4-ctl | svchi-spread4-ctl | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | svchi-spread4-spread | svchi-spread4-spread | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | abstract_exact | 19.9 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | abstract_exact | 30.2 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3617215-16368 | 3617215 | dk | 3.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 3.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617217-712 | 3617217 | dk | 3.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 3.7 |  | NO-DATA: empty log |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-4019526 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.5 | overflow best 0.4283 last 0.8575 rows 192 | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | dpkit-gunit__t1-3057851 | gunit__t1 | 3_4_place_resized | 0.2 | repair_Remaining best 94424 last 94424 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| intel3 | dpkit-kv3_hg_v1__r88f4bfb40-3972149 | kv3_hg_v1__r88f4bfb40 | 3_3_place_gp | 3.5 | overflow best 0.0991 last 0.0991 rows 46 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1__r8dffc461a-3964356 | kv3_hg_v1__r8dffc461a | 3_4_place_resized | 3.5 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | dpkit-kv3_hg_v1p4-3988330 | kv3_hg_v1p4 | 3_3_place_gp | 3.5 | overflow best 0.0986 last 0.0986 rows 45 | YOUNG: stage 0.9 h < 1 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-3094195 | serdes__t15 | 5_1_grt | 7.7 | repair_Viol best 55 last 55 rows 3 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-3709534 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-2861946 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 4.4 | last meaningful line 0.1 h ago (277/277 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 161.4 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-2933418-0-check | ot-rb-2933418-0-check | check | 0.4 | last meaningful line 0.0 h ago (326/326 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-1011723-31477 | 1011723 | short_new | 2.5 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1181075-19935 | 1181075 | beol_new | 2.3 | last meaningful line 0.0 h ago (461/461 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-1581111-7582 | 1581111 | beol_in | 1.9 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1830764-19080 | 1830764 | chk_in | 1.6 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-1852106-18828 | 1852106 | beol_new | 1.6 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-1932729-9690 | 1932729 | chk_plant | 1.5 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel3 | otc-2018527-16280 | 2018527 | chk_in | 1.4 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | otc-2042834-24258 | 2042834 | run | 1.4 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel3 | otc-2159511-28464 | 2159511 | short_in | 5.2 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel3 | otc-2196181-30339 | 2196181 | run | 1.3 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel3 | otc-3489384-14522 | 3489384 | run | 3.8 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel3 | otc-795120-9895 | 795120 | run | 2.7 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | s81col-c3-pvf1445dce-1654156-fit1 | s81col-c3-pvf1445dce-1654156-fit1 | core1 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv110cabb8-3985002-1 | s81col-c3-pv110cabb8-3985002 | route | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-scan5 | s81col-c3-pv8995e794-1885270-scan5 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1764894-16223 | 1764894 | deck_wbq | 10.9 | last meaningful line 6.2 h ago (13/13 lines) | PROGRESS: computing (1 cores), quiet 6.25 h < 12 h: silence is not a stall while the CPU w |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 11.3 | drt_violations best 5128 last 5128 rows 4 | before-window best 367709, window best 5128 | PROGRESS: drt_violations improved 98.6 % in window |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 12.4 | drt_violations best 577 last 577 rows 23 | before-window best 953, window best 577 | PROGRESS: drt_violations improved 39.5 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 9.8 | drt_violations best 708968 last 708968 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2857651 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 4.2 | repair_Violations best 0 last 0 rows 16 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 15.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400b-627114 | S81-SLICE-rstbench-iqf400b | 4_1_cts | 1.0 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 16.9 | drt_violations best 19711 last 19711 rows 6 | before-window best 358461, window best 19711 | PROGRESS: drt_violations improved 94.5 % in window |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | hat_gate_before_FF | 7.9 | last meaningful line 0.3 h ago (36/36 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 8.9 | last meaningful line 0.0 h ago (59173/59173 lines) | PROGRESS: log still growing |  |

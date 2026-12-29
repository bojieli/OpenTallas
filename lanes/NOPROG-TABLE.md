# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 22:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'NO-DATA': 18, 'YOUNG': 104, 'KEEP': 1, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 64.2 | last meaningful line 26.5 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.5 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 11.9 | drt_violations best 1342 last 1342 rows 15 | before-window best 4533, window best 1342 | R5 iteration 10 report: 1820 of | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 27.2 | drt_violations best 2349 last 10240 rows 18 | before-window best 4898, window best 2349 | R5 iteration 15 report: 2445 o | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 42.4 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | brave_euler | brave_euler | m8w | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | cool_mclaren | cool_mclaren | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1429266 | dsdv_slice_lepe_nh_mus_C__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.4335 last 0.4335 rows 35 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | ot-rb-1713508-0-check | ot-rb-1713508-0-check | check | 0.2 | last meaningful line 0.0 h ago (5579/5579 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1766044-21962 | 1766044 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1817700-22456 | 1817700 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1819150-21201 | 1819150 | gds | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1890715-11700 | 1890715 | rr | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 12.7 | last meaningful line 5.2 h ago (958/958 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 11.8 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-3813395-24325 | 3813395 | deck | 1.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | plant | 0.0 |  | NO-DATA: empty log |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | blissful_gates | blissful_gates | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 1.4 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 6.0 | last meaningful line 0.7 h ago (1729/2742 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc13 | epic_leakey | epic_leakey | chk_plant | 0.3 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | funny_montalcini | funny_montalcini | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 171.7 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1507422-0-check | ot-rb-1507422-0-check | check | 0.8 | last meaningful line 0.1 h ago (176688/176688 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2406621-30890 | 2406621 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2439963-22615 | 2439963 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2545758-5832 | 2545758 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 12.7 | last meaningful line 4.5 h ago (976/976 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 12.4 | last meaningful line 2.7 h ago (958/958 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | otc-4013086-11808 | 4013086 | deck | 2.2 | last meaningful line 0.2 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | silly_bose | silly_bose | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-828582 | kv3_pv_v1n | 5_1_grt | 1.0 | last meaningful line 0.1 h ago (472/472 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-1462678 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (2535/2535 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1011446 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (2209/2209 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 171.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1217529-0-check | ot-rb-1217529-0-check | check | 0.6 | last meaningful line 0.1 h ago (11314/11314 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 6.9 |  | NO-DATA: empty log |  |
| epyc14 | otc-1309359-23103 | 1309359 | p_in | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 6.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc14 | otc-1611112-5342 | 1611112 | deck | 0.2 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_1690235_ff_57593 | so_1690235_ff_57593 | sta | 0.1 | last meaningful line 0.0 h ago (52838/52838 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1690235_tt_57593 | so_1690235_tt_57593 | sta | 0.1 | last meaningful line 0.0 h ago (52847/52847 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1690553_ff_16271 | so_1690553_ff_16271 | sta | 0.1 | last meaningful line 0.0 h ago (52838/52838 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1690553_tt_16271 | so_1690553_tt_16271 | sta | 0.1 | last meaningful line 0.0 h ago (1448/1448 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 3.3 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 1.1 | repair_TNS best 1.01847e+07 last 1.01847e+07 rows 397 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.1 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-4033353 | dsdv_slice_c1x_C__t8 | 2_1_floorplan | 0.2 | repair_Viol best 282 last 282 rows 192 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3102838 | kv3_pv_v1n | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (437/437 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | pg_in | 0.5 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | chk_new | 2.8 | last meaningful line 0.1 h ago (247/247 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | keen_taussig | keen_taussig | sta_new | 2.4 | last meaningful line 0.0 h ago (916/917 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3528525-0-check | ot-rb-3528525-0-check | check | 0.5 | last meaningful line 0.2 h ago (118920/118920 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-100000-32088 | 100000 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-149847-25649 | 149847 | or | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1549798-19250 | 1549798 | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-2190410-10382 | 2190410 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-2217394-6668 | 2217394 | m8w | 1.3 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-24816-15086 | 24816 | lec | 0.1 | LEC last write 0.1 h ago | YOUNG: evidence 0.1 h < 6 h |  |
| epyc7 | otc-2512193-368 | 2512193 | merged | 1.1 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2552807-25853 | 2552807 | m1v1 | 1.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-3021324-5953 | 3021324 | macros_only_13 | 0.8 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3139992-5404 | 3139992 | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 0.8 | last meaningful line 0.2 h ago (244/244 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-3480848-28215 | 3480848 | macros_only.clip | 0.5 |  | NO-DATA: empty log |  |
| epyc7 | otc-3848245-14735 | 3848245 | rr | 0.3 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4074503-26856 | 4074503 | lec | 0.2 | LEC last write 0.2 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc7 | otc-4104583-25898 | 4104583 | plant | 0.1 |  | NO-DATA: empty log |  |
| epyc7 | otc-4130142-3051 | 4130142 | w | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2984129_short_553050cf78 | so_2984129_short_553050cf78 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6b-3772058 | svchirev-grtprobe-t6b | grt | 0.4 | last meaningful line 0.1 h ago (55/56 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 5.7 | last meaningful line 0.7 h ago (91/92 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 5.6 | last meaningful line 0.2 h ago (139/140 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | admiring_mirzakhani | admiring_mirzakhani | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 3.1 | drt_violations best 82149 last 82149 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 9.6 | drt_violations best 26301 last 26301 rows 2 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 5_1_grt | 6.9 | last meaningful line 0.1 h ago (272/272 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ecstatic_cartwright | ecstatic_cartwright | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | elastic_banach | elastic_banach | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | epic_rhodes | epic_rhodes | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 3.1 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | ot-rb-1383575-0-check | ot-rb-1383575-0-check | check | 1.4 | last meaningful line 0.0 h ago (11315/11315 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-1098082-32508 | 1098082 | short | 1.6 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1780084-31709 | 1780084 | short | 1.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1804635-16153 | 1804635 | short | 1.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1876870-22353 | 1876870 | short | 0.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2074082-30691 | 2074082 | rr_2 | 0.8 | last meaningful line 0.0 h ago (380/380 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2074682-16173 | 2074682 | rr_2 | 0.8 | last meaningful line 0.0 h ago (374/374 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2080078-19019 | 2080078 | short | 0.8 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2107216-20394 | 2107216 | short | 0.8 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2147974-18583 | 2147974 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-2355899-5548 | 2355899 | rr | 0.5 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2632867-24241 | 2632867 | rr | 0.3 | last meaningful line 0.0 h ago (357/357 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2976178-12998 | 2976178 | rr | 0.0 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3032737-14784 | 3032737 | ir_in | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | silly_rosalind | silly_rosalind | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | svchirev-grtprobe-t6b-2271157 | svchirev-grtprobe-t6b | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-2107382 | dsdv_slice_lepw_mu_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 73.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1236532-0-check | ot-rb-1236532-0-check | check | 0.9 | last meaningful line 0.1 h ago (118752/118752 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | ot-rb-1423041-0-check | ot-rb-1423041-0-check | check | 0.7 | last meaningful line 0.1 h ago (9168/9168 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | ot-rb-1440718-0-check | ot-rb-1440718-0-check | check | 0.7 | last meaningful line 0.1 h ago (11314/11314 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1034549-24828 | 1034549 | short | 1.2 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2100555-18877 | 2100555 | core | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 3.6 | last meaningful line 3.5 h ago (5/5 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | short_new | 11.1 | last meaningful line 0.4 h ago (75/75 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-82009-10069 | 82009 | short | 2.4 | last meaningful line 0.1 h ago (55/55 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 14.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 6_report | 18.1 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 171.7 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2348995 | s2eco-dp_col_h10_r0_p1__t1 | route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 3.0 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 22.6 | drt_violations best 489 last 489 rows 32 | before-window best 533, window best 489 | PROGRESS: drt_violations improved 8.3 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 7.1 | last meaningful line 1.0 h ago (46/46 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 11.1 | repair_TNS best 537.96 last 537.96 rows 2434 | before-window best 3004.11, window best 537.96 | PROGRESS: repair_TNS improved 82.1 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 11.0 | repair_TNS best 154.12 last 154.12 rows 2416 | before-window best 2169.44, window best 154.12 | PROGRESS: repair_TNS improved 92.9 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 14.6 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 188681 < best completed total 462674 (in-ite |  |
| intel2 | otc-3617216-29464 | 3617216 | deck | 14.0 | last meaningful line 1.3 h ago (694/694 lines) | PROGRESS: log still growing |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 7.3 | last meaningful line 7.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 7.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 7.3 | last meaningful line 7.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 7.26 h < 12 h: silence is not a stall while the CPU w |  |

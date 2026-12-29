# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 21:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 3, 'GRT-LABEL': 1, 'YOUNG': 97, 'NO-DATA': 14, 'KEEP': 1, 'PROGRESS': 11}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 63.4 | last meaningful line 26.4 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.4 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 11.1 | drt_violations best 1585 last 1585 rows 14 | before-window best 57818, window best 1585 | R5 iteration 10 report: 1820 o | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 26.4 | drt_violations best 2349 last 10240 rows 18 | before-window best 6092, window best 2349 | R5 iteration 15 report: 2445 o | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 41.7 | drt_violations best 3912 last 8111 rows 19 | before-window best 3912, window best 8111 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 2.2 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | ot-rb-515210-0-check | ot-rb-515210-0-check | check | 0.2 | last meaningful line 0.0 h ago (11780/11780 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1893138-10840 | 1893138 | sta_new | 11.9 | last meaningful line 4.5 h ago (958/958 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | otc-200250-802 | 200250 | deck | 0.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3310779-29772 | 3310779 | short_new | 11.0 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3813395-24325 | 3813395 | deck | 0.9 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-484490 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | adoring_rosalind | adoring_rosalind | chk_in | 0.2 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | amazing_matsumoto | amazing_matsumoto | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | blissful_gates | blissful_gates | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.2441 last 0.2441 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t1-3333278 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 5.3 | last meaningful line 0.2 h ago (1712/1728 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | focused_sutherland | focused_sutherland | chk_plant | 0.9 | last meaningful line 0.0 h ago (108/108 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | goofy_shannon | goofy_shannon | chk_plant | 0.9 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 170.9 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-1507422-0-check | ot-rb-1507422-0-check | check | 0.0 | last meaningful line 0.0 h ago (176503/176503 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1367802-31416 | 1367802 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1455866-30616 | 1455866 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1501396-16084 | 1501396 | plant | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1530272-7573 | 1530272 | deck | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2963432-2243 | 2963432 | sta_new | 12.0 | last meaningful line 3.8 h ago (976/976 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 11.7 | last meaningful line 2.0 h ago (958/958 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-4013086-11808 | 4013086 | deck | 1.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | sfs81_rt_t4_ffix | sfs81_rt_t4_ffix | - | 7.1 |  | NO-DATA: no log found |  |
| epyc13 | silly_bose | silly_bose | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | wizardly_johnson | wizardly_johnson | chk_in | 0.1 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t4-2494892 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 4.1 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-828582 | kv3_pv_v1n | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (62/62 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1011446 | svc_lo_dsdv_svc_rs__t7 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 170.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-466648-0-check | ot-rb-466648-0-check | check | 0.6 | last meaningful line 0.0 h ago (11802/11802 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | ot-rb-996594-0-check | ot-rb-996594-0-check | check | 0.1 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1149579-2800 | 1149579 | plant | 6.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 5.5 | last meaningful line 0.2 h ago (86/86 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | otc-4169512-10263 | 4169512 | deck | 1.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-678896-20874 | 678896 | sta_new | 11.6 | last meaningful line 4.8 h ago (960/960 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc14 | otc-980205-31423 | 980205 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1041088_pg_16307 | so_1041088_pg_16307 | pg_check | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 2.6 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | blissful_shtern | blissful_shtern | m8w | 1.5 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | distracted_antonelli | distracted_antonelli | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 0.4 | repair_TNS best 1.06614e+07 last 1.06614e+07 rows 65 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.7102 last 0.7102 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3102838 | kv3_pv_v1n | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2692393 | svc_lo_dsdv_svc_rs__t6 | 5_1_grt | 5.8 | last meaningful line 0.4 h ago (2778/2784 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | keen_taussig | keen_taussig | - | 1.7 |  | NO-DATA: no log found |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | magical_allen | magical_allen | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-1549798-19250 | 1549798 | m8w | 1.0 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 6.4 | last meaningful line 0.3 h ago (46/46 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc7 | otc-2190410-10382 | 2190410 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2217394-6668 | 2217394 | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2512193-368 | 2512193 | m1v1 | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-2552807-25853 | 2552807 | m1v1 | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | otc-2770965-26217 | 2770965 | lec | 0.2 | LEC last write 0.2 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc7 | otc-3021324-5953 | 3021324 | parent | 0.1 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3050158-503 | 3050158 | rr | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3114575-1069 | 3114575 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3139992-5404 | 3139992 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 0.0 | last meaningful line 0.0 h ago (26/26 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2984129_ff_68516 | so_2984129_ff_68516 | sta | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2984129_tt_68516 | so_2984129_tt_68516 | sta | 0.1 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 5.0 | last meaningful line 0.5 h ago (89/90 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | svchirev-grtprobe-t6rsB-102729 | svchirev-grtprobe-t6rsB | grt | 4.8 | last meaningful line 0.1 h ago (133/134 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | wizardly_nash | wizardly_nash | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | admiring_mirzakhani | admiring_mirzakhani | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | amazing_napier | amazing_napier | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | crazy_zhukovsky | crazy_zhukovsky | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | 5_2_route | 2.4 | drt_violations best 82149 last 82149 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 8.8 | drt_violations best 26301 last 26301 rows 2 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t3-764231 | serdes__t3 | merged_gds_drc | 11.7 | last meaningful line 1.9 h ago (2/2 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | ecstatic_cartwright | ecstatic_cartwright | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | elastic_banach | elastic_banach | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | elated_bose | elated_bose | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | eloquent_turing | eloquent_turing | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | epic_rhodes | epic_rhodes | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | gallant_mirzakhani | gallant_mirzakhani | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | objective_cray | objective_cray | m8w | 2.3 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | ot-rb-1383575-0-check | ot-rb-1383575-0-check | check | 0.6 | last meaningful line 0.1 h ago (11301/11301 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1098082-32508 | 1098082 | short | 0.9 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1264538-3557 | 1264538 | rr | 0.2 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1630686-14372 | 1630686 | rr | 0.4 | last meaningful line 0.0 h ago (293/293 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-17246-16861 | 17246 | short_in | 12.4 | last meaningful line 0.1 h ago (86/86 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-1780084-31709 | 1780084 | beol | 0.3 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1804635-16153 | 1804635 | beol | 0.3 | last meaningful line 0.0 h ago (233/233 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1876870-22353 | 1876870 | beol | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2035105-6369 | 2035105 | rr | 0.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2074082-30691 | 2074082 | rr_2 | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2074682-16173 | 2074682 | rr_2 | 0.0 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2080078-19019 | 2080078 | beol | 0.0 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2107216-20394 | 2107216 | gds | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2107258-18398 | 2107258 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | priceless_kapitsa | priceless_kapitsa | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | serene_brahmagupta | serene_brahmagupta | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | silly_rosalind | silly_rosalind | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | strange_brattain | strange_brattain | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 2.3 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 72.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-1236532-0-check | ot-rb-1236532-0-check | check | 0.2 | last meaningful line 0.1 h ago (118588/118588 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1034549-24828 | 1034549 | short | 0.4 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-297687-25145 | 297687 | deck | 1.3 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 2.8 | last meaningful line 2.8 h ago (5/5 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-3592491-3122 | 3592491 | deck | 2.6 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | otc-800047-2412 | 800047 | sta_new | 10.4 | last meaningful line 4.2 h ago (950/950 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-82009-10069 | 82009 | short | 1.7 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 13.2 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 13.2 |  | NO-DATA: empty log |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 170.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2348995 | s2eco-dp_col_h10_r0_p1__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | abstract_exact | 20.8 | last meaningful line 1.0 h ago (10/10 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 21.9 | drt_violations best 489 last 489 rows 32 | before-window best 533, window best 489 | PROGRESS: drt_violations improved 8.3 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 19.3 | drt_violations best 191729 last 191729 rows 2 | before-window best 708968, window best 191729 | PROGRESS: drt_violations improved 73.0 % in window |  |
| epyc14 | otc-3394089-31574 | 3394089 | short | 8.4 | last meaningful line 0.2 h ago (86/86 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | tt_setup_repair | 6.1 | repair_Violations best 0 last 0 rows 11 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_repair | 10.4 | repair_TNS best 537.96 last 537.96 rows 2226 | before-window best 7034.44, window best 537.96 | PROGRESS: repair_TNS improved 92.4 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_repair | 10.2 | repair_TNS best 154.12 last 154.12 rows 2213 | before-window best 5769.26, window best 154.12 | PROGRESS: repair_TNS improved 97.3 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 13.8 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best 462674 | PROGRESS: drt_violations: active iteration at 233579 < best completed total 462674 (in-ite |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 6.5 | last meaningful line 6.5 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 6.5 | last meaningful line 6.5 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | 5_2_route | 17.4 | drt_violations best 1 last 1 rows 19 | before-window best 214165, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 80, 'NO-DATA': 7, 'PROGRESS': 12}. Hosts without report: ['epyc14'].

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 67.2 | last meaningful line 26.9 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.9 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 14.9 | drt_violations best 1198 last 1198 rows 16 | before-window best 1589, window best 1198 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 30.2 | drt_violations best 2349 last 4038 rows 20 | before-window best 2821, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 45.4 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-625408 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 1.0 | grt rounds 2 overflow 5:8656 -> 10:7404 | GRT-LABEL: DESIGN-FAIL: overflow 7404 at round 10 > 1000 |  |
| epyc10 | acl-2740141 | acl | s2close.queue | 2.5 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 3.1 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-756854 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 0.9 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | jovial_antonelli | jovial_antonelli | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | ot-rb-619825-0-check | ot-rb-619825-0-check | check | 1.0 | last meaningful line 0.0 h ago (240432/240432 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1687065-7230 | 1687065 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1837954-2720 | 1837954 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 3.1 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 3.1 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 2.9 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | beautiful_hopper | beautiful_hopper | chk_in | 0.1 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 6.0 | last meaningful line 5.8 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-3011682 | svc_lo_dsdv_svc_rs__t3 | net_load | 2.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | interesting_chebyshev | interesting_chebyshev | chk_in | 0.1 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 174.7 |  | NO-DATA: no log found |  |
| epyc13 | nifty_napier | nifty_napier | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-1890082-4998 | 1890082 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1975332-3626 | 1975332 | deck | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 15.4 | last meaningful line 5.7 h ago (958/958 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc13 | otc-555678-26724 | 555678 | deck | 1.3 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 1.9 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.1 | overflow best 0.1941 last 0.1961 rows 359 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3620263 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.6881 last 0.6881 rows 13 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3834492 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (110/110 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 3.5 | last meaningful line 0.7 h ago (897/897 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | exciting_nightingale | exciting_nightingale | pg_in | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 3.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-104856-17241 | 104856 | m8w | 0.1 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-106842-22900 | 106842 | rr | 0.1 | last meaningful line 0.0 h ago (236/236 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-109627-22289 | 109627 | rr | 0.1 | last meaningful line 0.0 h ago (1626/1626 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-138146-16653 | 138146 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | otc-169115-19045 | 169115 | rr | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-3121659-9332 | 3121659 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 3.8 | last meaningful line 0.3 h ago (304/304 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-3611896-6359 | 3611896 | m1v1 | 0.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-3613988-16132 | 3613988 | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3614819-13225 | 3614819 | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3748935-286 | 3748935 | deck | 0.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 2.9 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-3804604-28389 | 3804604 | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 2.9 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 2.6 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | ir_new | 1.4 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 5_1_grt | 9.9 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | ot-rb-1835000-1-check | ot-rb-1835000-1-check | check | 0.1 | last meaningful line 0.0 h ago (282/282 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-1986436-0-check | ot-rb-1986436-0-check | check | 0.2 | last meaningful line 0.0 h ago (392/392 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ot-rb-2140501-0-check | ot-rb-2140501-0-check | check | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1699570-4478 | 1699570 | rr | 0.6 | last meaningful line 0.0 h ago (377/377 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1746202-1568 | 1746202 | m8w | 0.5 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1777769-10276 | 1777769 | deck | 0.5 | last meaningful line 0.2 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1813860-12675 | 1813860 | lb_1995_1995 | 0.4 | last meaningful line 0.4 h ago (156/156 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1825424-21034 | 1825424 | rr | 0.4 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1970658-28632 | 1970658 | gds | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-2121344-11344 | 2121344 | rr | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | reverent_keldysh | reverent_keldysh | m8w | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 1.6 | overflow best 0.4605 last 0.6485 rows 216 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-212039 | dsdv_slice_lepw_mu_C__t1 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (2493/2493 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 76.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3072480-1-check_digest | ot-rb-3072480-1-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-129900-11933 | 129900 | p_in | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-202155-27196 | 202155 | obs | 0.4 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 2.5 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 2.1 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | otc-3219972-22887 | 3219972 | short | 1.7 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-4170416-22871 | 4170416 | p_in | 0.7 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-493001-8836 | 493001 | short | 0.1 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 17.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | merged_gds_drc | 21.1 | last meaningful line 0.8 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 1.7 | last meaningful line 0.7 h ago (2545/2546 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 174.7 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 25.6 | drt_violations best 457 last 1122 rows 35 | before-window best 496, window best 457 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 4.1 | repair_TNS best 8.32365e+06 last 8.32365e+06 rows 1732 | before-window best 9.69213e+06, window best 8.32365e+06 | PROGRESS: repair_TNS improved 14.1 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 10.1 | last meaningful line 2.1 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 8.7 | last meaningful line 0.7 h ago (101/102 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 12.6 | drt_violations best 40 last 40 rows 9 | before-window best 95926, window best 40 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 14.1 | repair_TNS best 0 last 0 rows 323 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 14.0 | repair_TNS best 0 last 0 rows 290 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 17.6 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 6.6 | last meaningful line 6.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | otc-3617218-3863 | 3617218 | deck | 17.0 | last meaningful line 3.4 h ago (694/694 lines) | PROGRESS: log still growing |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 10.3 | last meaningful line 10.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 10.3 | last meaningful line 10.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 10.26 h < 12 h: silence is not a stall while the CPU  |  |

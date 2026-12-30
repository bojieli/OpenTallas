# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 18:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 17, 'NO-DATA': 6, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 84.2 | last meaningful line 29.2 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 29.2 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | m8w | 13.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | chk_new | 5.7 | last meaningful line 0.1 h ago (277/277 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 191.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 191.0 |  | NO-DATA: no log found |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | pg_in | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | cranky_hertz | cranky_hertz | chk_new | 2.8 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | chk_new | 3.3 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-1322787-11577 | 1322787 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | abstract_exact | 34.6 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 93.5 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 4.5 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | generate_abstract | 18.7 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 191.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 3.0 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 2.7 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | otc-1411845-29028 | 1411845 | m8w | 2.6 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 2.2 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | otc-1942647-20686 | 1942647 | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-779388-17907 | 779388 | m8w | 3.4 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel3 | so_3059322_short_8ce60db626 | so_3059322_short_8ce60db626 | generate_abstract | 0.6 | last meaningful line 0.3 h ago (72/72 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3270406-26073 | 3270406 | m8w | 8.2 | last meaningful line 8.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.02 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 21.1 | repair_TNS best 47603.4 last 47603.4 rows 1667 | before-window best 796408, window best 47603.4 | PROGRESS: repair_TNS improved 94.0 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 15.9 | drt_violations best 37725 last 37725 rows 2 | before-window best 492474, window best 37725 | PROGRESS: drt_violations improved 92.3 % in window |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 25.7 | last meaningful line 1.3 h ago (143/144 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 31.9 | drt_violations best 818 last 818 rows 31 | before-window best 851, window best 818 | PROGRESS: drt_violations improved 3.9 % in window |  |
| intel3 | otc-1147951-6266 | 1147951 | m8w | 8.1 | last meaningful line 8.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 8.0 | last meaningful line 7.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.77 h < 12 h: silence is not a stall while the CPU w |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-06 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 462, 'NO-DATA': 29, 'KEEP': 5, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-cbn_q11__cl49ae4555-625548 | cbn_q11 | 5_2_route | 22.3 | drt_violations best 79877 last 79877 rows 1 | before-window best 79877, window best 79877 | NO-PROGRESS: drt_violations best 79877 vs 79877 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc10 | otc-1489013-18486 | 1489013 | run | 14.3 | last meaningful line 7.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 7.0 h | REPORT-ONLY: lane-own kit (CODEX3-QCNODE decides;  |
| epyc10 | otc-73227-24851 | 73227 | 5_2_route | 22.7 | drt_violations best 6455 last 6455 rows 6 | before-window best 197382, window best 6455 | R5 iteration 5 report: 4514 of | DRT-BOX-STALL: iteration 5 report: 4514 of 6455 markers inside one 100 um box at x600 y1000 (>  | REPORTED (cancel next pass) |
| epyc10 | tiles_htree_legal_tiles_plan | tiles_htree_legal_tiles_plan | plan | 12.9 | last meaningful line 12.8 h ago (10/10 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (CODEX3-QCSEAM decides;  |
| epyc7 | dpkit-glue-898500 | glue | 5_2_route | 20.0 | drt_violations best 54750 last 54750 rows 1 | before-window best 54750, window best 54750 | NO-PROGRESS: drt_violations best 54750 vs 54750 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-sle_sc_v1__cl115da35f-793429 | sle_sc_v1 | 5_2_route | 20.1 | drt_violations best 162774 last 162774 rows 1 | before-window best 162774, window best 162774 | NO-PROGRESS: drt_violations best 162774 vs 162774 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc7 | otc-1098052-14544 | 1098052 | fresh | 12.4 | last meaningful line 12.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 12.3 h | REPORT-ONLY: lane-own kit (HEAD-DECKFIX2 decides;  |
| epyc7 | otc-1443234-21609 | 1443234 | fresh | 14.4 | last meaningful line 14.3 h ago (90/90 lines) | NO-PROGRESS: no new non-iteration log line for 14.3 h | REPORT-ONLY: lane-own kit (HEAD-DECKFIX2 decides;  |
| epyc9 | otc-2573752-27569 | 2573752 | 5_2_route | 14.4 | last meaningful line 11.8 h ago (247/248 lines) | NO-PROGRESS: no new non-iteration log line for 11.8 h | REPORT-ONLY: lane-own kit (CODEX3-HEADCLK decides; |
| epyc13 | otc-3543081-4683 | 3543081 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:57058 -> 10:45868 | GRT-LABEL: DESIGN-FAIL: overflow 45868 at round 10 > 1000 |  |
| epyc10 | dpkit-hd_lep0N-1442041 | hd_lep0N | 4_1_cts | 5.9 | last meaningful line 0.0 h ago (768/768 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N_w-3866323 | hd_lep0N_w | 5_2_route | 2.8 | last meaningful line 0.5 h ago (263/264 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-4141904 | kv3_hub_Wo | 3_3_place_gp | 4.6 | overflow best 0.3366 last 0.7848 rows 28 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-2861767 | kv3_pc | 3_5_place_dp | 5.1 | last meaningful line 0.5 h ago (66/66 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl5a95b461__r882954158-1622136 | kv3_pc | 3_5_place_dp | 5.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1719512 | kv3_pc_v1 | 3_5_place_dp | 5.7 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2775126 | kv3_pc_v1 | 3_4_place_resized | 5.2 | last meaningful line -0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2846554 | kv3_pc_v1 | 3_3_place_gp | 5.1 | overflow best 0.7765 last 0.7784 rows 8 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3853647 | kv3_pc_v1 | 3_5_place_dp | 7.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2793595 | kv3_pc_v1 | 3_3_place_gp | 5.2 | overflow best 0.2051 last 0.2051 rows 40 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-3038137 | kv3_pc_v1 | 3_5_place_dp | 10.2 | last meaningful line 2.3 h ago (67/67 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-3671502 | kv3_pc_v1 | 3_5_place_dp | 7.2 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2658530 | kv3_pc_v1 | 3_5_place_dp | 10.4 | last meaningful line 1.8 h ago (67/67 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3018478 | kv3_pc_v1 | 3_5_place_dp | 10.2 | last meaningful line 3.5 h ago (80/80 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3036706 | kv3_pc_v1 | 3_5_place_dp | 10.2 | last meaningful line 1.8 h ago (68/68 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-2811920 | kv3_pc_v1 | 3_5_place_dp | 10.3 | last meaningful line 2.3 h ago (67/67 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3035108 | kv3_pc_v1 | 3_5_place_dp | 10.2 | last meaningful line 2.3 h ago (67/67 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_3_place_gp | 5.1 | overflow best 0.7849 last 0.7849 rows 2 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v3-2926020 | kv3_pc_v3 | 3_3_place_gp | 5.1 | overflow best 0.6416 last 0.6416 rows 24 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2-2225076 | kv3_pv_v2 | 3_4_place_resized | 3.6 | last meaningful line 0.2 h ago (309/309 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v3n-3557812 | kv3_pv_v3n | 3_3_place_gp | 3.0 | overflow best 0.0979 last 0.0979 rows 43 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6n-2921913 | kv3_pv_v6n | 3_5_place_dp | 5.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-1201679 | kv3_pv_v6ne | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (351/351 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81_spine_h9r2__t1-3135365 | ot_s81_spine_h9r2__t1 | 6_1_fill | 5.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-557749 | ot_s81sl_leaf__t24 | 3_3_place_gp | 2.5 | overflow best 0.2996 last 0.5665 rows 144 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3578917 | ot_s81sl_leaf__t26 | 3_3_place_gp | 3.0 | overflow best 0.3157 last 0.6148 rows 84 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t34-1823445 | ot_s81sl_leaf__t34 | 3_3_place_gp | 5.7 | overflow best 0.3017 last 0.5757 rows 175 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t35-2219987 | ot_s81sl_leaf__t35 | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t37-2223473 | ot_s81sl_leaf__t37 | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-963193 | ot_s81sl_leaf__t39 | 3_3_place_gp | 6.2 | overflow best 0.2974 last 0.4267 rows 209 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-3612668 | ot_s81sl_leaf__t40 | 3_3_place_gp | 2.9 | overflow best 0.2982 last 0.3983 rows 179 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t42-2772345 | ot_s81sl_leaf__t42 | 5_2_route | 5.2 | last meaningful line 0.2 h ago (268/269 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t43-3316826 | ot_s81sl_leaf__t43 | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (7366/7366 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t5-3884703 | ot_s81sl_leaf__t5 | 3_3_place_gp | 2.8 | overflow best 0.3016 last 0.4096 rows 210 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t73-3699928 | ot_s81sl_leaf__t73 | 3_3_place_gp | 2.9 | overflow best 0.2978 last 0.4562 rows 115 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-2202828 | seqhost__t1 | 3_4_place_resized | 3.6 | last meaningful line 0.1 h ago (348/348 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-3329560 | serdes__t15 | 3_3_place_gp | 4.9 | overflow best 0.8959 last 0.8959 rows 9 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-serdes__t3-2928410 | serdes__t3 | 3_3_place_gp | 5.1 | overflow best 0.1997 last 0.2206 rows 113 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1880293 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 5.6 | last meaningful line 0.3 h ago (98/98 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2889873 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 5.1 | last meaningful line 2.0 h ago (83/83 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-749879 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 2.4 | overflow best 0.3363 last 0.3396 rows 26 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2231438 | svc_hi_dsdv_svc_rs__t4_att | 3_4_place_resized | 3.6 | repair_Remaining best 293803 last 293803 rows 53 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2851884 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.1 | last meaningful line 0.5 h ago (70/70 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-756760 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 9.0 | last meaningful line -0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1341451-4309 | 1341451 | drt | 0.3 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1361467-1705 | 1361467 | drt | 0.3 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1435752-12966 | 1435752 | drt | 0.3 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1489658-20825 | 1489658 | merged_2 | 14.3 | last meaningful line 0.0 h ago (488/488 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc10 | otc-1523407-27749 | 1523407 | drt | 0.2 | last meaningful line 0.0 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1597049-25116 | 1597049 | drt | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1613389-15121 | 1613389 | drt | 0.2 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1681265-24396 | 1681265 | drt | 0.2 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1771318-4173 | 1771318 | drt | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1774265-20972 | 1774265 | drt | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1939256-7273 | 1939256 | drt | 0.1 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2038727-13100 | 2038727 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-2053944-26420 | 2053944 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2070830-16091 | 2070830 | drt | 0.0 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2715993-3742 | 2715993 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-3778220-17798 | 3778220 | 4_1_cts | 2.9 | repair_Violations best 25159 last 25218 rows 97 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | otc-3961479-19022 | 3961479 | gen_lint_yosys | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-4042633-27175 | 4042633 | gen_lint_yosys | 2.8 | last meaningful line 2.8 h ago (1/1 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-906821-13489 | 906821 | 4_1_cts | 2.3 | repair_Violations best 35125 last 35125 rows 11 | YOUNG: stage 0.5 h < 1 h |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8898d69cf--2082649 | ppr-dpkit-kv3_pc_v1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | ppr-dpkit-ot_s81sl_leaf__t43-3316826-2058878 | ppr-dpkit-ot_s81sl_leaf__t43-3316826 | tcl | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ap-ageom-kw-cbn-q00--cld7bf7197-dump-3972187 | cbn-q00--cld7bf7197-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-so_1120184_ff_87212-3498236 | ap-render-so_1120184_ff_87212 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbf_q00__cl870de686-4139867 | cbf_q00 | 3_3_place_gp | 2.1 | overflow best 0.1297 last 0.1297 rows 39 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-3251418 | cbn_q00 | 5_1_grt | 2.5 | last meaningful line 0.2 h ago (284/1288 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cldbcda913-4138135 | cbn_q00 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (6172/6172 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-3955975 | col_h10_r0_p1__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-3228044 | col_h10_r2__t1 | 3_4_place_resized | 0.4 | last meaningful line -0.0 h ago (14/14 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3314836 | col_h9_r1__t1 | 3_3_place_gp | 0.3 | overflow best 0.5213 last 0.5213 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-coll_core-1905602 | coll_core | 2_4_floorplan_pdn | 1.0 | last meaningful line -0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_kv512_C__t1-2071249 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 8.8 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1918585 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | sdc_lint | 1.1 | last meaningful line 1.1 h ago (1/1 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-eng__t1-595111 | eng__t1 | 5_1_grt | 1.7 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn_wshim_rx-2608649 | hd_spn_wshim_rx | 5_2_route | 0.7 | last meaningful line 0.0 h ago (227/228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_st_n3_turn-3715488 | hd_st_n3_turn | 3_3_place_gp | 0.2 | overflow best 0.3247 last 0.3253 rows 13 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-kv3_hg-1018847 | kv3_hg | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (6394/6394 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-1058603 | kv3_hg_v1p2 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (125/125 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p3__r81da466fe-1492279 | kv3_hg_v1p3__r81da466fe | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6706/6706 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-2125239 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.5 h ago (486/486 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v1__cl141fc26e-3608931 | kv3_hgi_v1 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (4023/4023 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-2062454 | kv3_hgi_v2 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (494/494 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v2__cle0015330-3622046 | kv3_hgi_v2 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (3864/3864 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v5-2140458 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.3 h ago (495/495 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v5-3639518 | kv3_hgi_v5 | 3_5_place_dp | 2.3 | last meaningful line 0.2 h ago (136/136 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-2143313 | kv3_hgi_v8 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.3 h ago (503/503 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hgi_v8-3658652 | kv3_hgi_v8 | 3_4_place_resized | 2.3 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_io_cor-3675938 | kv3_io_cor | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (3882/3882 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-306816 | kv3_pc_v1 | 3_3_place_gp | 1.9 | overflow best 0.0999 last 0.0999 rows 46 | YOUNG: stage 0.7 h < 1 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (154/154 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4n-3301908 | kv3_pv_v4n | 4_1_cts | 0.3 | last meaningful line 0.1 h ago (102/102 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-1102494 | kv3_sys_c | 3_5_place_dp | 1.3 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_kv_leaf__t1-557519 | ot_s81sl_kv_leaf__t1 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (280/282 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t1-4142100 | ot_s81sl_leaf__t1 | 4_1_cts | 2.0 | last meaningful line 0.2 h ago (8326/8326 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t2-313497 | ot_s81sl_leaf__t2 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (7081/7081 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t23-3666561 | ot_s81sl_leaf__t23 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (7923/7923 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t36-2158291 | ot_s81sl_leaf__t36 | 5_1_grt | 3.2 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-1279432 | ot_s81sl_leaf__t55 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t55-1650365 | ot_s81sl_leaf__t55 | 5_1_grt | 3.4 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t62-4124841 | ot_s81sl_leaf__t62 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (357/357 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (778/778 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t71-4105475 | ot_s81sl_leaf__t71 | 4_1_cts | 2.1 | last meaningful line 0.0 h ago (6934/6934 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (153/153 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-1909117 | sle_ctl | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (83/83 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-3672232 | sle_ctl | 4_1_cts | 2.3 | last meaningful line 1.0 h ago (15876/15876 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-581083 | sle_hc0 | postcts_gate_FF | 3.9 | last meaningful line -0.0 h ago (63000/63000 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (7203/7203 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-4138962 | sle_st_a_v1 | 4_1_cts | 2.1 | last meaningful line 0.2 h ago (7333/7333 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-sle_su_c-4133631 | sle_su_c | 3_3_place_gp | 2.1 | overflow best 0.3764 last 0.3764 rows 22 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | 4_1_cts | 3.9 | last meaningful line 0.5 h ago (9144/9144 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-4134067 | slw_st_a_v1 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (6647/6647 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-1857862 | slw_su_c | 3_3_place_gp | 1.0 | last meaningful line 0.1 h ago (233/233 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-1910186 | slw_su_c | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-1911555 | slw_su_c | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1918893 | slw_su_c | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (207/207 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-4136238 | slw_su_l1 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1032781-30141 | 1032781 | 5_2_route | 1.4 | last meaningful line 0.3 h ago (262/263 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | otc-1161678-21950 | 1161678 | 5_2_route | 1.3 | last meaningful line 0.5 h ago (264/265 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1251372-13239 | 1251372 | route | 1.3 | last meaningful line 0.1 h ago (355/355 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | otc-1254405-2388 | 1254405 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-2151603-7301 | 2151603 | route | 0.9 | last meaningful line 0.0 h ago (343/343 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2386266-14398 | 2386266 | shorts | 7.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-2399606-20885 | 2399606 | drt | 0.8 | last meaningful line 0.5 h ago (204/204 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | otc-2703133-25091 | 2703133 | 5_2_route | 0.6 | last meaningful line 0.3 h ago (148/148 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3077351-27382 | 3077351 | drv | 0.4 | last meaningful line 0.3 h ago (18/18 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3179896-23298 | 3179896 | follow-upper-local | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3180174-29451 | 3180174 | follow-upper-local | 0.4 |  | NO-DATA: empty log |  |
| epyc13 | otc-3245343-10864 | 3245343 | drv | 0.4 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3442299-11374 | 3442299 | route | 0.3 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3767801-2659 | 3767801 | follow-upper-local | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3856650-15610 | 3856650 | follow-upper-local | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | otc-3906138-15737 | 3906138 | proxy | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3955166-21827 | 3955166 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3961074-6546 | 3961074 | follow-upper-local | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-561126-20980 | 561126 | 5_2_route | 3.9 | drt_violations best 13 last 13 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | otc-659625-17304 | 659625 | 5_2_route | 1.6 | drt_violations best 129667 last 129667 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | otc-794065-2730 | 794065 | 5_2_route | 3.8 | last meaningful line 0.3 h ago (266/267 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | qcdrtmass-cl19-B1d | qcdrtmass-cl19-B1d | B1d | 0.4 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | qcdrtmass-cl19-S20d | qcdrtmass-cl19-S20d | B1d | 0.4 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | qcdrtmass-cl19-SY2d | qcdrtmass-cl19-SY2d | B1d | 0.4 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_1120184_ff_87212 | so_1120184_ff_87212 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_1120184_tt_87212 | so_1120184_tt_87212 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | so_3470124_pg_34574 | so_3470124_pg_34574 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-29183 | col_h10_r1__t1 | 3_5_place_dp | 0.9 | last meaningful line -0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-4152833 | col_h10_r1__t1 | 3_5_place_dp | 0.9 | last meaningful line -0.0 h ago (57/57 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r2__t1__cl8b686b3e-4974 | col_h10_r2__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv697f40c9-204919 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.8023 last 0.8023 rows 20 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-194339 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.6222 last 0.6222 rows 27 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-140068 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.1979 last 0.1979 rows 38 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-244745 | col_h9_r0_p2__t1 | 3_2_place_iop | 0.8 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-234032 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6197 last 0.6197 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-776151 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.9959 last 0.9959 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-566074 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.849 last 0.8705 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-576891 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8491 last 0.8491 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-790367 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.4363 last 0.4363 rows 28 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-625476 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.7396 last 0.7396 rows 19 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv35382794-646864 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8779 last 0.8779 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-839898 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9955 last 0.9955 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1355441 | col_h9_r0_p5__t1 | 2_4_floorplan_pdn | 0.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvb22875c0-586658 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8649 last 0.8666 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc1b82625-565838 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.8246 last 0.8467 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc93af856-602136 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.838 last 0.8465 rows 10 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-1336362 | col_h9_r1__t1 | 3_3_place_gp | 0.5 | overflow best 0.5214 last 0.5214 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-1214910 | col_h9_r1__t1 | 3_3_place_gp | 0.5 | overflow best 0.4573 last 0.4573 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-1116200 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4565 last 0.4574 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1269221 | col_h9_r1__t1 | 3_3_place_gp | 0.5 | last meaningful line -0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1658361 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-1144314 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4577 last 0.4577 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-1147117 | col_h9_r1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4575 last 0.4578 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-1657849 | col_h9_r1__t1 | 3_3_place_gp | 0.4 | overflow best 0.5247 last 0.5247 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1331219 | col_h9_r1__t1 | 3_3_place_gp | 0.5 | overflow best 0.5188 last 0.5188 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-1249307 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4681 last 0.4723 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-1957848 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | last meaningful line -0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-1872703 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4615 last 0.4615 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1334143 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4636 last 0.4741 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-1523008 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4633 last 0.4633 rows 2 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-1809988 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4657 last 0.4708 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv6827937d-1993533 | col_h9_r2__t1 | 3_2_place_iop | 0.3 | last meaningful line -0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-1418892 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4631 last 0.4753 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-1701949 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4636 last 0.4711 rows 6 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9a22736e-1944171 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | last meaningful line -0.0 h ago (69/69 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1591218 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.4661 last 0.4715 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-1518289 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4633 last 0.4709 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-1485388 | col_h9_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.4661 last 0.4747 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-1846370 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.5013 last 0.5013 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-1829284 | col_h9_r2__t1 | 3_3_place_gp | 0.4 | last meaningful line -0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-2045000 | col_h9_r2__t1 | 3_2_place_iop | 0.3 | last meaningful line -0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-983901 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 8.4 | overflow best 0.494 last 0.494 rows 72 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-167004 | dsdv_slice_c1x_C__t6 | 3_5_place_dp | 9.8 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-436758 | dsdv_slice_c1x_C__t7 | 3_5_place_dp | 9.8 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1803137 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 9.4 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-1064381 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 2.5 | last meaningful line 0.7 h ago (146/146 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-167685 | kit | 5_1_grt | 5.1 | last meaningful line 2.0 h ago (290/1296 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v6-3824311 | kv3_hgi_v6 | 2_4_floorplan_pdn | 1.0 | last meaningful line 0.0 h ago (506/506 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | postcts_gate_FF | 18.4 | last meaningful line 0.2 h ago (4896/4896 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-1877346 | ot_s81_spine_h9r0a__t1 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1157/1157 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b1__t1-1888680 | ot_s81_spine_h9r0b1__t1 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1147/1147 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0b2__t1-1876382 | ot_s81_spine_h9r0b2__t1 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1153/1153 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0c__t1-1890348 | ot_s81_spine_h9r0c__t1 | 5_2_route | 4.2 | last meaningful line 0.2 h ago (1268/1269 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-1916538 | ot_s81sl_kv_leaf__t3 | 3_3_place_gp | 4.2 | overflow best 0.2993 last 0.3956 rows 296 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-906393 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 4.7 | last meaningful line 0.1 h ago (161/161 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t11-2137198 | ot_s81sl_leaf__t11 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t2-1486815 | ot_s81sl_leaf__t2 | 4_1_cts | 4.4 | last meaningful line 0.0 h ago (8777/8778 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-948097 | ot_s81sl_leaf__t24 | 5_1_grt | 4.7 | last meaningful line 0.5 h ago (275/1281 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-1433285 | ot_s81sl_leaf__t25 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-2002863 | ot_s81sl_leaf__t47 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1447/1447 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t50-1311583 | ot_s81sl_leaf__t50 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (158/158 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t51-1940840 | ot_s81sl_leaf__t51 | 3_3_place_gp | 4.2 | overflow best 0.2456 last 0.2456 rows 272 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-4107152 | ot_s81sl_leaf__t53 | 5_1_grt | 5.2 | last meaningful line 0.3 h ago (275/1280 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-159686 | ot_s81sl_leaf__t54 | 3_3_place_gp | 0.9 | overflow best 0.6677 last 0.6815 rows 6 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-161597 | ot_s81sl_leaf__t54 | 3_3_place_gp | 0.8 | overflow best 0.5497 last 0.5497 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-162183 | ot_s81sl_leaf__t54 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t58-1649181 | ot_s81sl_leaf__t58 | 3_3_place_gp | 4.3 | overflow best 0.2983 last 0.506 rows 282 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2101296 | ot_s81sl_leaf__t70 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (1085/1085 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-1318498 | serdes__t12 | 5_1_grt | 2.3 | last meaningful line 0.5 h ago (165/165 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 3_3_place_gp | 2.3 | overflow best 0.8079 last 0.8079 rows 60 | YOUNG: stage 0.8 h < 1 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | postcts_gate_TT | 19.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | postcts_gate_FF | 20.1 | last meaningful line -0.0 h ago (13392/13392 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_1_grt | 18.6 | last meaningful line 0.7 h ago (157/157 lines) | YOUNG: evidence 1.7 h < 6 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | hat_gate_after_FF | 19.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 19.6 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | postcts_gate_TT | 18.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3882545 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 10.0 | last meaningful line 2.8 h ago (86/86 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4106246 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 5.2 | last meaningful line 0.0 h ago (8215/8216 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-811343 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 4.8 | last meaningful line 0.1 h ago (484/484 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-2936124 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 5.7 | last meaningful line 1.3 h ago (87/87 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 6.7 | overflow best 0.2952 last 0.456 rows 153 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-2577850 | tt_ctlm | 5_2_route | 19.2 | drt_violations best 67157 last 67157 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc7 | eco2-base-2384992 | eco2-base | s2close.queue | 5.9 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-187972-7162 | 187972 | signoff | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | otc-2102605-5234 | 2102605 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | otc-2811192-13889 | 2811192 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2811193-19898 | 2811193 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2852623-11082 | 2852623 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-831378-1826 | 831378 | route | 2.6 | last meaningful line 0.2 h ago (416/416 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | so_1173763_pg_12643 | so_1173763_pg_12643 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_1530295_pg_96320 | so_1530295_pg_96320 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_3913720_ff_65276 | so_3913720_ff_65276 | signoff | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | so_3913720_tt_65276 | so_3913720_tt_65276 | signoff | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q01_s2-2042004 | cbf_q01_s2 | 5_2_route | 4.9 | last meaningful line 0.5 h ago (287/288 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-2744397 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.6 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-3281421 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.4 | repair_Viol best 3306 last 3306 rows 512 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl911743eb-3462489 | col_h10_r0_p1__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (6830/6830 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 4_1_cts | 1.2 | last meaningful line -0.0 h ago (4112/4112 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-1773013 | col_h10_r0_p4__t1 | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-2933053 | col_h10_r1__t1 | 3_3_place_gp | 0.5 | overflow best 0.4679 last 0.4679 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-3428772 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.3 h ago (71/77 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2967574 | col_h10_r1__t1 | 3_3_place_gp | 0.5 | last meaningful line -0.0 h ago (279/279 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3024228 | col_h10_r1__t1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (63/63 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cld01bb4ae-3464240 | col_h10_r1__t1 | 4_2_tapbal_grt | 1.7 | last meaningful line 0.0 h ago (69/70 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-2934643 | col_h10_r2__t1 | 3_3_place_gp | 0.5 | overflow best 0.449 last 0.4525 rows 11 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3219299 | col_h10_r2__t1 | 3_3_place_gp | 0.4 | overflow best 0.5244 last 0.5244 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3302665 | col_h9_r0_p1__t1 | 2_1_floorplan | 0.4 | repair_Viol best 3023 last 3023 rows 1147 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3210164 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.4 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3437009 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (1541/1541 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-3365890 | col_h9_r0_p2__t1 | 2_3_floorplan_tapcell | 0.4 | last meaningful line -0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-3587074 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 595 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-3512668 | col_h9_r0_p3__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 1097 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-66550 | col_h9_r1__t1 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-4097021 | col_h9_r1__t1 | 2_1_floorplan | 0.2 | repair_Viol best 3589 last 3589 rows 213 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-4157189 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 62 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-4145786 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 62 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-309172 | col_h9_r2__t1 | abstract_exact | 10.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pv6a2b031b-4155109 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 232 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-200680 | col_h9_r2__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-325337 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv31e47bd5-52809 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-389065 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line -0.0 h ago (193/193 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-293278 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-169259 | col_h9_r2__t1 | 1_synth | 0.1 | last meaningful line 0.0 h ago (64/64 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva8c07948-656115 | col_h9_r2__t1 | abstract_exact | 9.9 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-399301 | col_h9_r2__t1 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-689120 | dsdv_slice_c1x_C__t5 | sdc_lint | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v1__cl42bc8b12-2098194 | kv3_hgi_v1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.5 h ago (486/486 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v1__cl42bc8b12-65207 | kv3_hgi_v1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (4008/4008 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-111465 | kv3_hgi_v3 | 3_4_place_resized | 2.3 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-2101242 | kv3_hgi_v3 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.3 h ago (492/492 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-161979 | kv3_hgi_v6 | 3_4_place_resized | 2.3 | last meaningful line 0.1 h ago (248/248 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 3_3_place_gp | 2.3 | overflow best 0.0983 last 0.0983 rows 52 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | 4_1_cts | 2.3 | last meaningful line 0.0 h ago (4682/4682 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t16-1627209 | ot_s81sl_leaf__t16 | 3_3_place_gp | 2.0 | overflow best 0.3168 last 0.4113 rows 74 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t21-4190265 | ot_s81sl_leaf__t21 | 3_3_place_gp | 2.3 | overflow best 0.3035 last 0.3903 rows 217 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t33-1362644 | ot_s81sl_leaf__t33 | 3_3_place_gp | 1.0 | last meaningful line -0.0 h ago (209/209 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t35-395708 | ot_s81sl_leaf__t35 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-ot_s81sl_leaf__t41-3971385 | ot_s81sl_leaf__t41 | 3_3_place_gp | 2.4 | overflow best 0.3003 last 0.619 rows 128 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3940514 | ot_s81sl_leaf__t44 | 3_3_place_gp | 2.4 | overflow best 0.2978 last 0.561 rows 151 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t6-3925438 | ot_s81sl_leaf__t6 | 3_3_place_gp | 2.4 | overflow best 0.3006 last 0.6126 rows 109 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-4103416 | ot_s81sl_leaf__t72 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-2546559 | serdes__t15 | 3_3_place_gp | 0.7 | overflow best 0.8334 last 0.8476 rows 36 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-2884311 | slw_hc2 | 5_2_route | 4.6 | last meaningful line 0.0 h ago (277/277 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl92142dac-303630 | slw_su_c | 4_1_cts | 3.2 | last meaningful line 0.5 h ago (1456/1456 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1347396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1338580 | svc_hi_dsdv_svc_rs__t1_rs | 4_1_cts | 1.0 | last meaningful line 0.1 h ago (9147/9147 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | hgiw-b9-3659464 | hgiw-b9 | x4m9.otrun | 0.3 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | hgiw-y15m9-3690565 | hgiw-y15m9 | x4m9.otrun | 0.3 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | hgiw-y2m9-3690545 | hgiw-y2m9 | x4m9.otrun | 0.3 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | hgiw-y3m9-3690513 | hgiw-y3m9 | x4m9.otrun | 0.3 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | hgiw-y4m8-3666080 | hgiw-y4m8 | x4m9.otrun | 0.3 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | hgiw-y4m9-3660399 | hgiw-y4m9 | x4m9.otrun | 0.3 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1005381-2708 | 1005381 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (254/255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-1267996-14644 | 1267996 | short.client | 1.1 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-2104268-19437 | 2104268 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (316/316 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2170285-21944 | 2170285 | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (1217/1220 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2183135-19206 | 2183135 | rotation-route | 0.8 | last meaningful line 0.0 h ago (685/685 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-2192904-15885 | 2192904 | 5_2_route | 0.8 | last meaningful line 0.2 h ago (1160/1160 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-228147-30017 | 228147 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-2579494-5379 | 2579494 | s2close.queue | 0.7 | last meaningful line 0.4 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2599766-29050 | 2599766 | route | 0.7 | last meaningful line 0.1 h ago (198/198 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 3_4_place_resized | 3.6 | last meaningful line 0.3 h ago (368/368 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3301552-2778 | 3301552 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (254/254 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-332794-29005 | 332794 | 3_3_place_gp | 3.3 | last meaningful line 0.0 h ago (704/704 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 3_4_place_resized | 3.5 | last meaningful line 0.2 h ago (381/381 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3485625-32052 | 3485625 | drt | 0.4 | last meaningful line 0.3 h ago (201/201 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3526375-29127 | 3526375 | drt | 0.3 | last meaningful line 0.2 h ago (198/198 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-455695-10310 | 455695 | route | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-580789-17279 | 580789 | 3_3_place_gp | 3.2 | last meaningful line 0.0 h ago (740/740 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_2095091_ff_15825 | so_2095091_ff_15825 | merged_gds_drc | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | so_2095091_tt_15825 | so_2095091_tt_15825 | merged_gds_drc | 0.8 |  | NO-DATA: empty log |  |
| epyc8 | so_2364081_pg_7891 | so_2364081_pg_7891 | abstract_exact | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ap-ageom-kw-serdes--t13-dump-2572056 | serdes--t13-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2068888 | col_h10_r0_p1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (297/297 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-2057585 | col_h10_r0_p1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pvc9270d09-1604149 | col_h10_r0_p4__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3842 last 3842 rows 511 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-2070224 | col_h10_r1__t1 | reg_fanout | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2064817 | col_h10_r1__t1 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2063501 | col_h9_r0_p1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2068420 | col_h9_r0_p1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1607437 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3023 last 3023 rows 734 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2212951 | col_h9_r0_p2__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (294/294 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-2194030 | col_h9_r0_p3__t1 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (299/299 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2210815 | col_h9_r0_p3__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2053655 | col_h9_r0_p4__t1 | 1_synth | 0.1 | last meaningful line -0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-1634818 | col_h9_r1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3589 last 3589 rows 1349 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2060531 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-1612239 | col_h9_r1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3589 last 3589 rows 1209 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2057097 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 57 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2067109 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (67/67 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-1645849 | col_h9_r1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3589 last 3589 rows 844 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-1607884 | col_h9_r1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3589 last 3589 rows 1125 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-1620292 | col_h9_r1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3589 last 3589 rows 1287 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1634427 | col_h9_r1__t1 | 2_1_floorplan | 0.3 | repair_Viol best 3589 last 3589 rows 1028 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-2159205 | col_h9_r1__t1 | 1_synth | 0.1 | last meaningful line -0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2156375 | col_h9_r1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2175133 | col_h9_r1__t1 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (237/237 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-2053326 | col_h9_r1__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3589 last 3589 rows 30 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-614271 | col_h9_r1__t1 | 3_5_place_dp | 0.6 | repair_Violations best 97 last 97 rows 19 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2060103 | col_h9_r2__t1 | port_bind | 0.1 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-1638664 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-2069708 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-1636497 | col_h9_r2__t1 | 2_2_floorplan_macro | 0.3 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-2061212 | col_h9_r2__t1 | 1_synth | 0.1 | last meaningful line -0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-2228664 | col_h9_r2__t1 | 1_2_yosys | 0.1 | last meaningful line -0.0 h ago (238/238 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-2058341 | col_h9_r2__t1 | 2_1_floorplan | 0.1 | repair_Viol best 2770 last 2770 rows 37 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-3134906 | dsdv_slice_c1x_C__t3 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t3-4051509 | dsdv_slice_c1x_C__t3 | selrange | 4.8 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-2142690 | dsdv_slice_c3x_C__t1 | sdc_lint | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (65/65 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3502970 | dsdv_slice_lepe_nh_mus_LP__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (3874/3874 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 4_1_cts | 1.3 | last meaningful line 0.1 h ago (5368/5368 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-1566761 | dsdv_slice_lepw_mus_LP__t2 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi-3487745 | kv3_hgi | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (509/509 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-3524073 | kv3_hgi_v2 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.1 h ago (490/490 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-77591 | kv3_hgi_v2 | 4_1_cts | 2.6 | last meaningful line 0.0 h ago (118/118 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v4-3505598 | kv3_hgi_v4 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.3 h ago (493/493 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v4-97478 | kv3_hgi_v4 | 3_3_place_gp | 2.6 | overflow best 0.201 last 0.2525 rows 34 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v7-115708 | kv3_hgi_v7 | 3_3_place_gp | 2.6 | overflow best 0.1974 last 0.244 rows 35 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | dpkit-kv3_hgi_v7-3501816 | kv3_hgi_v7 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.3 h ago (498/498 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-2725174 | kv3_hub_C | 2_1_floorplan | 1.3 | last meaningful line 0.8 h ago (1426/1426 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3218527 | kv3_hub_C | 2_1_floorplan | 1.2 | last meaningful line 0.5 h ago (1425/1425 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3236485 | kv3_hub_C | 2_1_floorplan | 1.2 | last meaningful line 0.5 h ago (1426/1426 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-876092 | kv3_hub_C | 2_1_floorplan | 0.5 | repair_Viol best 1705 last 1705 rows 720 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_hub_Wi-672760 | kv3_hub_Wi | 2_1_floorplan | 2.3 | last meaningful line 1.0 h ago (1415/1415 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl254f2e73__r8b421e514-630890 | kv3_pc | 3_3_place_gp | 2.3 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-1987386 | kv3_pc_v1 | 3_3_place_gp | 1.7 | last meaningful line -0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-2039926 | kv3_pc_v1 | 3_1_place_gp_skip_io | 1.6 | overflow best 0.785 last 0.785 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pc_v1__cl23f6a148-673870 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.6839 last 0.6839 rows 28 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v12e-3127724 | kv3_pv_v12e | 2_4_floorplan_pdn | 1.2 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_sys_c-1023299 | kv3_sys_c | postplace_setup | 2.2 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 3_3_place_gp | 3.9 | overflow best 0.2959 last 0.3696 rows 213 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b1__t1-1602345 | ot_s81_spine_h9r0b1__t1 | 4_2_tapbal_grt | 3.9 | last meaningful line 0.1 h ago (93/94 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b2__t1-1617760 | ot_s81_spine_h9r0b2__t1 | 4_2_tapbal_grt | 3.9 | last meaningful line 0.1 h ago (95/96 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1616905 | ot_s81_spine_h9r0c__t1 | 5_1_grt | 3.9 | last meaningful line 0.1 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r2__t1-1296545 | ot_s81_spine_h9r2__t1 | 5_2_route | 4.1 | drt_violations best 9021 last 9021 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 5.8 | last meaningful line 0.1 h ago (873/873 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-236824 | ot_s81sl_kv_leaf__t4 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-1695555 | ot_s81sl_kv_leaf__t5 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-376339 | ot_s81sl_leaf__t10 | 3_4_place_resized | 2.4 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 4_1_cts | 4.0 | last meaningful line 0.2 h ago (8924/8924 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-4134980 | ot_s81sl_leaf__t13 | 3_3_place_gp | 2.6 | overflow best 0.3048 last 0.5218 rows 74 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1624479 | ot_s81sl_leaf__t14 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8815 last 0.9157 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1637927 | ot_s81sl_leaf__t14 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1642601 | ot_s81sl_leaf__t14 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8847 last 0.8943 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-1740282 | ot_s81sl_leaf__t14 | 4_1_cts | 3.8 | last meaningful line 0.1 h ago (8047/8047 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t22-965011 | ot_s81sl_leaf__t22 | 3_3_place_gp | 2.2 | overflow best 0.3083 last 0.5736 rows 45 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t27-1737300 | ot_s81sl_leaf__t27 | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (155/155 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-1159228 | ot_s81sl_leaf__t28 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (298/298 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t29-3512213 | ot_s81sl_leaf__t29 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t30-1580027 | ot_s81sl_leaf__t30 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (157/157 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-1671609 | ot_s81sl_leaf__t31 | 3_3_place_gp | 3.9 | overflow best 0.3065 last 0.559 rows 83 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t38-2850065 | ot_s81sl_leaf__t38 | 3_3_place_gp | 5.4 | overflow best 0.3032 last 0.5261 rows 284 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-2052466 | ot_s81sl_leaf__t40 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (4808/4808 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2089172 | ot_s81sl_leaf__t44 | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-367735 | ot_s81sl_leaf__t45 | 3_3_place_gp | 2.4 | overflow best 0.2946 last 0.4601 rows 297 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t46-1549099 | ot_s81sl_leaf__t46 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1242715 | ot_s81sl_leaf__t52 | 3_3_place_gp | 2.1 | overflow best 0.3128 last 0.4366 rows 172 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-1707638 | ot_s81sl_leaf__t54 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (5457/5457 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1469574 | ot_s81sl_leaf__t56 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (8687/8687 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2082094 | ot_s81sl_leaf__t61 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1763726 | ot_s81sl_leaf__t74 | 4_1_cts | 3.8 | last meaningful line 0.0 h ago (6790/6790 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-2920508 | ot_s81sl_leaf__t74 | 6_report | 5.3 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t9-2597945 | ot_s81sl_leaf__t9 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (8046/8047 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-phy__t1-2352749 | phy__t1 | 5_2_route | 5.6 | drt_violations best 6292 last 6292 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-2236201 | sle_st_a_v2 | 5_2_route | 3.5 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-spread_clear_vb-1924896 | spread_clear_vb | postcts_gate_FF | 24.2 | last meaningful line -0.0 h ago (38370/38370 lines) | YOUNG: evidence 5.9 h < 6 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2578563 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.5 | overflow best 0.2983 last 0.4608 rows 208 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 5.6 | overflow best 0.445 last 0.445 rows 35 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1864101 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 1.7 | overflow best 0.8624 last 0.8765 rows 5 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2439750 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (1122/1122 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-626556 | svc_hi_dsdv_svc_rs__t6_rs | 3_5_place_dp | 2.3 | last meaningful line 0.8 h ago (71/71 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 4.6 | overflow best 0.7797 last 0.7797 rows 27 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | hgiw-b9-2313818 | hgiw-b9 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | hgiw-x4m9-2313797 | hgiw-x4m9 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | hgiw-xy4m8-2346595 | hgiw-xy4m8 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | hgiw-y15m9-2348020 | hgiw-y15m9 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | hgiw-y2m9-2351198 | hgiw-y2m9 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | hgiw-y3m9-2351560 | hgiw-y3m9 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | hgiw-y4m8-2346618 | hgiw-y4m8 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | hgiw-y4m9-2321664 | hgiw-y4m9 | xy4m9.otrun | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1983769-2257 | 1983769 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (12/12 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2042514-10326 | 2042514 | shorts | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2181998-18243 | 2181998 | drt | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2183054-24487 | 2183054 | drt | 0.1 | last meaningful line 0.0 h ago (204/204 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2183112-4612 | 2183112 | drt | 0.1 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2183117-31254 | 2183117 | drt | 0.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2328316-1863 | 2328316 | drt | 0.1 | last meaningful line 0.0 h ago (194/194 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2394995-4802 | 2394995 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2556562-15175 | 2556562 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2558692-1759 | 2558692 | drt | 0.0 | last meaningful line -0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-263144-28002 | 263144 | 5_2_route | 4.6 | drt_violations best 13 last 13 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | otc-3784154-7176 | 3784154 | merged_2 | 13.5 | last meaningful line 0.0 h ago (278/278 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | otc-4055934-31256 | 4055934 | 5_2_route | 2.7 | last meaningful line 1.0 h ago (297/298 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | sweet_dijkstra | sweet_dijkstra | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_regionwide_medium_tiles_recovered_plan | tiles_regionwide_medium_tiles_recovered_plan | plan | 3.9 | last meaningful line 3.8 h ago (12/12 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-3515406 | cbf_q00_s2 | 2_4_floorplan_pdn | 2.4 | last meaningful line 0.6 h ago (47/47 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-596161 | cbf_q00_s2 | 3_4_place_resized | 1.8 | last meaningful line 0.1 h ago (363/363 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-586364 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-1849924 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h10_r1__t1__cld01bb4ae-353201 | col_h10_r1__t1 | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1684450 | col_h9_r0_p2__t1 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-1638968 | col_h9_r0_p4__t1 | 2_1_floorplan | 0.1 | repair_Viol best 3023 last 3023 rows 16 | YOUNG: stage 0.0 h < 1 h |  |
| intel2 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1885287 | col_h9_r0_p6__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-737642 | col_h9_r1__t1 | 3_3_place_gp | 0.9 | overflow best 0.181 last 0.181 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-1878766 | col_h9_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-1946935 | col_h9_r2__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-1996878 | col_h9_r2__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-coll_core-942910 | coll_core | 3_3_place_gp | 3.4 | overflow best 0.5442 last 0.5553 rows 10 | YOUNG: stage 0.7 h < 1 h |  |
| intel2 | dpkit-kv3_hg-2020995 | kv3_hg | 3_3_place_gp | 3.0 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-424415 | kv3_hg | 3_4_place_resized | 3.5 | last meaningful line 0.1 h ago (388/388 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p2-2018602 | kv3_hg_v1p2 | 3_1_place_gp_skip_io | 3.0 | overflow best 0.1684 last 0.1684 rows 38 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p2-416942 | kv3_hg_v1p2 | 3_3_place_gp | 3.5 | overflow best 0.0999 last 0.0999 rows 47 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-kv3_hg_v1p2-429840 | kv3_hg_v1p2 | 2_4_floorplan_pdn | 3.5 | last meaningful line 0.3 h ago (544/544 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-3788059 | kv3_hg_v1p3__r81da466fe | 2_4_floorplan_pdn | 2.2 | last meaningful line 0.1 h ago (557/557 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-2809261 | kv3_hgi | 2_4_floorplan_pdn | 2.7 | last meaningful line 0.2 h ago (503/503 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-2809592 | kv3_hgi | 4_1_cts | 2.7 | last meaningful line 0.0 h ago (3958/3958 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | dpkit-kv3_hgi-3408297 | kv3_hgi | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-541962 | kv3_pc_v1 | 3_5_place_dp | 3.5 | last meaningful line 1.5 h ago (67/67 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2655698 | kv3_pv_v12e | 3_4_place_resized | 2.7 | repair_Remaining best 244496 last 244496 rows 49 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v12e-2668875 | kv3_pv_v12e | 3_4_place_resized | 2.7 | last meaningful line 0.2 h ago (350/350 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-3575464 | kv3_pv_v12e | 2_1_floorplan | 0.4 | last meaningful line 0.3 h ago (255/255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-994888 | kv3_pv_v12e | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.1 h ago (107/107 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t3-965507 | ot_s81sl_leaf__t3 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (9421/9421 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-1882316 | ot_s81sl_leaf__t32 | 3_3_place_gp | 3.1 | overflow best 0.2996 last 0.5497 rows 323 | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t66-1172694 | ot_s81sl_leaf__t66 | 4_1_cts | 3.3 | last meaningful line 0.1 h ago (8547/8547 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-134299 | sle_ctl | 3_1_place_gp_skip_io | 2.0 | overflow best 0.14 last 0.14 rows 42 | YOUNG: stage 0.8 h < 1 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-356010 | sle_ctl | 3_3_place_gp | 0.9 | overflow best 0.0992 last 0.2956 rows 87 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-582676 | slw_su_c | 3_3_place_gp | 1.8 | overflow best 0.0985 last 0.0985 rows 42 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-583580 | slw_su_c | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl92142dac-577690 | slw_su_c | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-slw_su_c__cl92142dac-581130 | slw_su_c | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (81/81 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | eco2-base-484148 | eco2-base | s2close.queue | 3.5 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | hgiw-b9-1672094 | hgiw-b9 | y4m9.otrun | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | hgiw-y4m9-1678278 | hgiw-y4m9 | y4m9.otrun | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-1923186-6943 | 1923186 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | otc-3715856-26113 | 3715856 | signoff | 4.0 | last meaningful line 3.9 h ago (2/2 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| intel2 | widen-bind-svc-x4r | widen-bind-svc-x4r | lbl_release | 0.9 | last meaningful line 0.2 h ago (1347/1347 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-4023815 | col_h10_r1__t1 | 3_5_place_dp | 1.0 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv45d0c698-1308276 | col_h9_r2__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h9_r2__t1__clc9ad8f7e__pv45d0c698	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-170178 | col_h9_r1__t1 | 1_synth | 0.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-7784 | col_h9_r2__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-2076468 | col_h9_r1__t1 | 1_synth | 0.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-2793009 | ot_s81sl_leaf__t60 | 5_2_route | 20.4 | drt_violations best 1031 last 1031 rows 5 | before-window best 100127, window best 1031 | PROGRESS: drt_violations improved 99.0 % in window |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2928274 | slw_su_l1 | 5_2_route | 23.5 | drt_violations best 34402 last 34402 rows 2 | before-window best 125971, window best 34402 | PROGRESS: drt_violations improved 72.7 % in window |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 6.2 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2022615-17364 | 2022615 | 3_3_place_gp | 5.6 | overflow best 0 last 0.1097 rows 330 | PROGRESS: overflow reached 0 |  |
| epyc10 | otc-2721853-12990 | 2721853 | 5_2_route | 38.7 | drt_violations best 63 last 63 rows 16 | before-window best 8881, window best 63 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 10.4 | last meaningful line 2.0 h ago (303/304 lines) | PROGRESS: log still growing |  |
| epyc10 | otc-783055-1433 | 783055 | 4_1_cts | 2.4 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | otc-895617-10459 | 895617 | 5_2_route | 14.8 | drt_violations best 143049 last 143049 rows 1 | before-window best 143049, window best 143049 | PROGRESS: drt_violations: active iteration at 99916 < best completed total 143049 (in-iter |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2149897 | ot_s81sl_leaf__t57 | 3_3_place_gp | 8.8 | overflow best 0.1997 last 0.1997 rows 1215 | before-window best 0.401, window best 0.1997 | PROGRESS: overflow improved 50.2 % in window |  |
| epyc13 | dpkit-ot_s81sl_leaf__t67-1995689 | ot_s81sl_leaf__t67 | 3_3_place_gp | 8.8 | overflow best 0.2092 last 0.2371 rows 916 | before-window best 0.5264, window best 0.2092 | PROGRESS: overflow improved 60.3 % in window |  |
| epyc7 | dpkit-cbf_q01-2361684 | cbf_q01 | 5_2_route | 19.3 | drt_violations best 10534 last 10534 rows 2 | before-window best 64714, window best 10534 | PROGRESS: drt_violations improved 83.7 % in window |  |
| epyc7 | dpkit-cbn_q00__cl622f65d2-1383421 | cbn_q00 | 5_2_route | 9.5 | last meaningful line 0.5 h ago (298/299 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-83726 | col_h10_r2__t1 | 3_5_place_dp | 0.9 | repair_Violations best 0 last 0 rows 34 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-sle_hc0__cl05696ed1-191504 | sle_hc0 | 5_2_route | 8.7 | last meaningful line 0.7 h ago (299/300 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-sle_st_a_v1__cl67389ecd-1898045 | sle_st_a_v1 | 5_2_route | 19.6 | drt_violations best 20649 last 20649 rows 2 | before-window best 94373, window best 20649 | PROGRESS: drt_violations improved 78.1 % in window |  |
| epyc7 | otc-856862-24947 | 856862 | drt | 10.9 | last meaningful line 0.1 h ago (1197/1197 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-907883-27791 | 907883 | drt | 10.9 | last meaningful line 0.1 h ago (1131/1131 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-cbn_q00__cld7bf7197-679342 | cbn_q00 | 5_2_route | 9.9 | drt_violations best 82628 last 82628 rows 1 | before-window best 82628, window best 82628 | PROGRESS: drt_violations: active iteration at 32824 < best completed total 82628 (in-itera |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-2507270 | col_h9_r2__t1 | 5_2_route | 9.2 | drt_violations best 3773 last 3773 rows 2 | before-window best 40942, window best 3773 | PROGRESS: drt_violations improved 90.8 % in window |  |
| epyc8 | dpkit-slw_st_a_v2__clf4365a62-294661 | slw_st_a_v2 | 5_1_grt | 3.2 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 6.7 | LEC last write 0.4 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 30.2 | drt_violations best 1413 last 1413 rows 16 | before-window best 3747, window best 1413 | PROGRESS: drt_violations improved 62.3 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-2527719 | ot_s81sl_leaf__t75 | 3_3_place_gp | 8.2 | overflow best 0.1994 last 0.1994 rows 864 | before-window best 0.3041, window best 0.1994 | PROGRESS: overflow improved 34.4 % in window |  |
| epyc9 | otc-1639557-11742 | 1639557 | 3_3_place_gp | 3.9 | overflow best 0 last 0.099 rows 360 | PROGRESS: overflow reached 0 |  |

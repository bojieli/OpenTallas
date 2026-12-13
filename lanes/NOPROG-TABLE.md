# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 06:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'YOUNG': 118, 'NO-DATA': 47, 'KEEP': 43, 'PROGRESS': 27, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 40.8 | overflow best 0.2268 last 0.4959 rows 3901 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 7.2 | repair_TNS best 1.12162e+06 last 1.12162e+06 rows 5 | before-window best 1.12872e+06, window best 1.12162e+06 | NO-PROGRESS: repair_TNS best 1.12162e+06 vs 1.12872e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 33.1 | overflow best 0.2186 last 0.4735 rows 2390 | before-window best 0.2186, window best 0.3656 | NO-PROGRESS: overflow best 0.3656 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 77.7 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 27.8 | last meaningful line 12.6 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 27.8 | last meaningful line 12.6 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 27.8 | last meaningful line 12.6 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 12.6 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 3_3_place_gp | 0.8 | overflow best 0.4034 last 0.4034 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 5.5 | last meaningful line 0.2 h ago (370/370 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t13-3554417 | ot_s81sl_leaf__t13 | 3_3_place_gp | 0.8 | last meaningful line 0.1 h ago (350/350 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t15-3492298 | ot_s81sl_leaf__t15 | 3_3_place_gp | 0.8 | overflow best 0.6261 last 0.6309 rows 16 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (318/1337 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-3490424 | ot_s81sl_leaf__t29 | 3_3_place_gp | 0.8 | overflow best 0.3038 last 0.5551 rows 41 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-3490951 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.8 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-3491823 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.8 | last meaningful line 0.2 h ago (292/292 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.8 | repair_Viol best 4038 last 4038 rows 1241 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3536198 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.6152 last 0.6152 rows 35 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.3979 last 0.3979 rows 39 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | otc-1081934-31844 | 1081934 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2251623-3150 | 2251623 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (12/12 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 0.8 | last meaningful line 0.1 h ago (193/193 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3567704-31607 | 3567704 | run | 0.8 | last meaningful line 0.0 h ago (6985/6985 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3583091-14388 | 3583091 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-3586730-7765 | 3586730 | route | 0.8 | last meaningful line 0.1 h ago (162/162 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-631856-13730 | 631856 | 5_1_grt | 5.7 | last meaningful line 0.7 h ago (246/246 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 6.2 | last meaningful line 6.0 h ago (7/7 lines) | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 9.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc10 | so_1121557_pg_51333 | so_1121557_pg_51333 | pg_check | 0.8 | last meaningful line 0.1 h ago (35/35 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t13_25 | tiles_chainSb_tiles_t13_25 | drt | 0.0 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t15_5 | tiles_chainSb_tiles_t15_5 | drt | 0.3 | last meaningful line 0.0 h ago (881/881 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t5_11 | tiles_chainSb_tiles_t5_11 | drt | 0.4 | last meaningful line 0.0 h ago (498/498 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t6_27 | tiles_chainSb_tiles_t6_27 | drt | 0.0 | last meaningful line 0.0 h ago (579/579 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 4_1_cts | 5.2 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 5_1_grt | 6.6 | last meaningful line 0.8 h ago (375/1380 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.9 | last meaningful line 0.5 h ago (342/1346 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_2_route | 3.9 | last meaningful line 0.3 h ago (293/294 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 10.8 | last meaningful line 2.8 h ago (330/1336 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 9.7 | last meaningful line 4.0 h ago (1516/2523 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-1294965-32245 | 1294965 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1318992-21702 | 1318992 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1326742-28008 | 1326742 | winroute | 0.1 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3737464-20669 | 3737464 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1752354 | s2eco-dp_kv3_hub_Ei | route | 3.4 | last meaningful line 0.2 h ago (654/654 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 11.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-3184806 | s2eco-dp_ot_s81sl_leaf__t38 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2447463 | s2eco-dp_ot_s81sl_leaf__t65 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2904731_short_92791be758 | so_2904731_short_92791be758 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t12_8 | tiles_chainSb_tiles_t12_8 | drt | 0.4 | last meaningful line 0.0 h ago (501/501 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t13_13 | tiles_chainSb_tiles_t13_13 | drt | 0.1 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t17_20 | tiles_chainSb_tiles_t17_20 | drt | 0.9 | last meaningful line 0.1 h ago (503/503 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t25_16 | tiles_chainSb_tiles_t25_16 | drt | 0.3 | last meaningful line 0.0 h ago (585/585 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t27_8 | tiles_chainSb_tiles_t27_8 | drt | 0.4 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t9_13 | tiles_chainSb_tiles_t9_13 | drt | 0.8 | last meaningful line 0.0 h ago (443/443 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 5_2_route | 37.9 | drt_violations best 14427 last 14427 rows 2 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 24.8 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 6.9 | last meaningful line 0.5 h ago (380/381 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_3_place_gp | 1.7 | overflow best 0.2437 last 0.3428 rows 169 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 5.1 | last meaningful line 0.5 h ago (313/314 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 4.5 | last meaningful line 0.3 h ago (309/310 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | np-2479698 | np | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2057390-23448 | 2057390 | run | 0.6 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2429582-28086 | 2429582 | winroute | 0.1 | last meaningful line 0.0 h ago (231/231 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2449965-3670 | 2449965 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2451591-27442 | 2451591 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2452579-5292 | 2452579 | route | 0.1 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2475800-24520 | 2475800 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-2494165-20289 | 2494165 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-259195-11839 | 259195 | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (9708/9708 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-274210-22208 | 274210 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 57.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2988183-10915 | 2988183 | 5_1_grt | 5.0 | last meaningful line 0.5 h ago (283/1298 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-2989129-11467 | 2989129 | runG | 4.9 | last meaningful line 0.0 h ago (13681/13681 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-2990869-28425 | 2990869 | runG | 4.9 | last meaningful line 0.0 h ago (13685/13685 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-2996714-25686 | 2996714 | runG | 4.9 | last meaningful line 0.0 h ago (12326/12326 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | otc-469208-24414 | 469208 | run | 2.7 | last meaningful line 0.0 h ago (9618/9618 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-492461-13439 | 492461 | lower | 2.7 | last meaningful line 0.0 h ago (607/607 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-571162-7843 | 571162 | route | 2.6 | last meaningful line 0.4 h ago (298/298 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-862084 | s2eco-dp_ot_s81sl_leaf__t44 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-1371649 | s2eco-dp_slw_hc2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | so_2089829_short_f27a7cc082 | so_2089829_short_f27a7cc082 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 3.5 | last meaningful line 0.3 h ago (373/374 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-1305883-12765 | 1305883 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-3616547-12666 | 3616547 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-1040171 | s2eco-dp_kv3_pc_v1 | - | 7.5 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-1465584 | s2eco-dp_kv3_pc_v1 | - | 7.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 5_1_grt | 6.7 | last meaningful line 0.8 h ago (420/1429 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3019315 | kv3_hub_Wi | 5_1_grt | 1.7 | last meaningful line 0.5 h ago (385/1392 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 3.3 | last meaningful line 0.3 h ago (368/369 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 3.3 | last meaningful line 0.1 h ago (371/371 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-2381583 | kv3_pv_v4ne | 5_1_grt | 4.1 | last meaningful line 1.0 h ago (363/1382 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_1_grt | 4.1 | last meaningful line 0.1 h ago (1476/1482 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_1_grt | 4.1 | last meaningful line 0.8 h ago (365/1378 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 4.0 | last meaningful line 0.5 h ago (378/379 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 5.5 | drt_violations best 58072 last 58072 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 5.5 | last meaningful line 0.5 h ago (317/318 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | so_15935_pg_50157 | so_15935_pg_50157 | pg_check | 0.4 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t11_12 | tiles_chainSb_tiles_t11_12 | drt | 0.4 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t11_27 | tiles_chainSb_tiles_t11_27 | drt | 0.3 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_8 | tiles_chainSb_tiles_t19_8 | drt | 0.6 | last meaningful line 0.0 h ago (503/503 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t21_16 | tiles_chainSb_tiles_t21_16 | drt | 0.3 | last meaningful line 0.0 h ago (519/519 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t24_3 | tiles_chainSb_tiles_t24_3 | drt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t25_19 | tiles_chainSb_tiles_t25_19 | drt | 0.3 | last meaningful line 0.0 h ago (720/720 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 1.3 | last meaningful line 0.1 h ago (308/308 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_1_grt | 1.3 | last meaningful line 0.3 h ago (336/1349 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-487547 | svc_hi_dsdv_svc_rs__t2_att | 2_1_floorplan | 0.5 | repair_Viol best 4036 last 4036 rows 1144 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3761817 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.3 | overflow best 0.2977 last 0.2977 rows 38 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-2150749-20432 | 2150749 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-3765041-9047 | 3765041 | run | 1.3 | last meaningful line 0.0 h ago (6676/6677 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3774741-17148 | 3774741 | run | 1.3 | last meaningful line 0.0 h ago (9963/9963 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3780420-23565 | 3780420 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-3780714-10392 | 3780714 | run | 1.3 | last meaningful line 0.0 h ago (5695/5696 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-3953195-32140 | 3953195 | place | 1.1 | last meaningful line 0.8 h ago (517/517 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-503258-17465 | 503258 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-546759-15041 | 546759 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-599688-11935 | 599688 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-631024-14755 | 631024 | apply | 0.4 | repair_Violations best 43 last 188 rows 67 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | otc-786731-23598 | 786731 | final.truth | 0.2 |  | NO-DATA: empty log |  |
| epyc9 | otc-916421-26203 | 916421 | winroute | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-938126-27381 | 938126 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 10.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 11.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1018384 | s2eco-eng__t1 | route | 1.9 | last meaningful line 0.1 h ago (405/405 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | so_3940360_ff_14906 | so_3940360_ff_14906 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3940360_tt_14906 | so_3940360_tt_14906 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | so_519570_ff_80867 | so_519570_ff_80867 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_519570_tt_80867 | so_519570_tt_80867 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_948964_ff_84658 | so_948964_ff_84658 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_948964_tt_84658 | so_948964_tt_84658 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t10_25 | tiles_chainSb_tiles_t10_25 | drt | 0.3 | last meaningful line 0.0 h ago (774/774 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t21_10 | tiles_chainSb_tiles_t21_10 | drt | 0.0 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t23_23 | tiles_chainSb_tiles_t23_23 | drt | 0.2 | last meaningful line 0.0 h ago (461/461 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t25_9 | tiles_chainSb_tiles_t25_9 | drt | 0.2 | last meaningful line 0.0 h ago (549/549 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t5_15 | tiles_chainSb_tiles_t5_15 | drt | 0.5 | last meaningful line 0.0 h ago (629/629 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t7_10 | tiles_chainSb_tiles_t7_10 | drt | 0.2 | last meaningful line 0.1 h ago (678/678 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.1 | last meaningful line 1.0 h ago (60/60 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 7.2 | last meaningful line 2.3 h ago (49/49 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 7.6 | last meaningful line 5.5 h ago (50/50 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 7.6 | last meaningful line 3.0 h ago (342/1352 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | abstract_exact | 26.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | generate_abstract | 26.7 | last meaningful line 0.1 h ago (90/90 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 26.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 6_report | 27.0 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | 6_report | 7.7 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 5.9 | last meaningful line 1.8 h ago (85/85 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.9 | last meaningful line 2.0 h ago (98/98 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 5.9 | last meaningful line 3.8 h ago (72/72 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| intel2 | otc-110605-23207 | 110605 | replay | 0.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | 5_1_grt | 5.3 | last meaningful line 0.1 h ago (347/361 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-2541596-1297 | 2541596 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 0.3 | last meaningful line 0.0 h ago (89/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-3987917-18619 | 3987917 | trial | 0.2 | last meaningful line 0.0 h ago (699/699 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-459615-16413 | 459615 | 5_1_grt | 6.0 | last meaningful line 0.3 h ago (363/367 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 1.8 | repair_Violations best 2.65823e+06 last 2.65824e+06 rows 39 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | so_1695075_short_274f22209e | so_1695075_short_274f22209e | abstract_exact | 1.0 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_3219742_pg_90341 | so_3219742_pg_90341 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | so_390551_pg_72827 | so_390551_pg_72827 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_3979277_short_3b56dff434 | so_3979277_short_3b56dff434 | generate_abstract | 0.2 | last meaningful line 0.1 h ago (90/90 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 29.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 3_5_place_dp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1239109-22122 | 1239109 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1373280-31128 | 1373280 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3268345 | s2eco-col_h9_r2__t1 | - | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3598977 | s2eco-col_h9_r2__t1 | - | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3638573 | s2eco-col_h9_r2__t1 | - | 4.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3646958 | s2eco-col_h9_r2__t1 | - | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_1_grt | 4.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_1_grt | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-631612 | s2eco-col_h9_r1__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 14.4 | last meaningful line 3.2 h ago (439/440 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 14.4 | drt_violations best 21 last 23 rows 57 | before-window best 46624, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 27.8 | last meaningful line 11.6 h ago (5/5 lines) | PROGRESS: computing (3.15 cores), quiet 11.56 h < 12 h: silence is not a stall while the C |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 6.3 | last meaningful line 6.2 h ago (17/17 lines) | PROGRESS: computing (1.91 cores), quiet 6.25 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3290574 | kv3_pc_v1 | abstract_exact | 11.4 | last meaningful line 0.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 8.0 | drt_violations best 920 last 920 rows 8 | before-window best 129586, window best 920 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | abstract_exact | 42.6 | last meaningful line 0.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | 5_2_route | 12.4 | drt_violations best 44238 last 44238 rows 2 | before-window best 187526, window best 44238 | PROGRESS: drt_violations improved 76.4 % in window |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 7.1 | last meaningful line 0.0 h ago (2361/2361 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 16.6 | last meaningful line 8.5 h ago (12/12 lines) | PROGRESS: computing (1 cores), quiet 8.49 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 9.6 | repair_TNS best 613638 last 613638 rows 1 | PROGRESS: one repair_TNS row and no baseline a window old: not a measurement of progress |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 11.5 | drt_violations best 16475 last 16475 rows 2 | before-window best 116185, window best 16475 | PROGRESS: drt_violations improved 85.8 % in window |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 11.5 | drt_violations best 143829 last 143829 rows 1 | before-window best 143829, window best 143829 | PROGRESS: drt_violations: active iteration at 79335 < best completed total 143829 (in-iter |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 10.4 | drt_violations best 99806 last 99806 rows 1 | before-window best 99806, window best 99806 | PROGRESS: drt_violations: active iteration at 52226 < best completed total 99806 (in-itera |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 10.9 | drt_violations best 84083 last 84083 rows 1 | before-window best 84083, window best 84083 | PROGRESS: drt_violations: active iteration at 36040 < best completed total 84083 (in-itera |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 10.9 | drt_violations best 75118 last 75118 rows 1 | before-window best 75118, window best 75118 | PROGRESS: drt_violations: active iteration at 20755 < best completed total 75118 (in-itera |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 10.4 | drt_violations best 73573 last 73573 rows 1 | before-window best 73573, window best 73573 | PROGRESS: drt_violations: active iteration at 23616 < best completed total 73573 (in-itera |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 10.4 | drt_violations best 76578 last 76578 rows 1 | before-window best 76578, window best 76578 | PROGRESS: drt_violations: active iteration at 45901 < best completed total 76578 (in-itera |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 10.7 | drt_violations best 80973 last 80973 rows 1 | before-window best 80973, window best 80973 | PROGRESS: drt_violations: active iteration at 56382 < best completed total 80973 (in-itera |  |
| epyc7 | otc-1823469-4169 | 1823469 | session | 7.3 | last meaningful line 0.1 h ago (1551/1551 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 9.6 | grt_hold_TNS best 1.08348e+06 last 1.08348e+06 rows 13 | before-window best 1.22597e+06, window best 1.08348e+06 | PROGRESS: grt_hold_TNS improved 11.6 % in window |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 6.9 | drt_violations best 1508 last 1508 rows 6 | before-window best 134073, window best 1508 | PROGRESS: drt_violations improved 98.9 % in window |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 6.9 | drt_violations best 257165 last 257165 rows 1 | before-window best 257165, window best 257165 | PROGRESS: drt_violations: active iteration at 105810 < best completed total 257165 (in-ite |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 7.1 | last meaningful line 0.6 h ago (437/437 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 55.6 | overflow best 0.2979 last 0.5798 rows 239 | before-window best 0.6349, window best 0.2979 | PROGRESS: overflow improved 53.1 % in window |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 7.8 | last meaningful line 7.3 h ago (13/13 lines) | PROGRESS: computing (0.94 cores), quiet 7.29 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | s2close.queue | 27.7 | last meaningful line 2.3 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 33.9 |  | PAUSED: container cgroup is frozen |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |

# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 4, 'YOUNG': 131, 'NO-DATA': 44, 'KEEP': 42, 'PROGRESS': 17, 'PAUSED': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 20.3 | last meaningful line 20.0 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc14 | otc-3405756-725 | 3405756 | run | 3.4 | repair_TNS best 841499 last 841499 rows 5 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -334.43 ps (< -300, gate TT >= -42); job age 3. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 24.9 | drt_violations best 2258 last 2258 rows 15 | before-window best 3939, window best 2258 | R5 iteration 10 report: 1595 of | DRT-BOX-STALL: iteration 10 report: 1595 of 3699 markers inside one 100 um box at x850 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 34.5 | overflow best 0.2268 last 0.4963 rows 3298 | before-window best 0.2268, window best 0.3752 | NO-PROGRESS: overflow best 0.3752 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 26.8 | overflow best 0.2186 last 0.3938 rows 1867 | before-window best 0.2186, window best 0.3563 | NO-PROGRESS: overflow best 0.3563 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 71.4 | last meaningful line 71.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 71.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-kv3_hg_v1__r889141819-3456336 | kv3_hg_v1__r889141819 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:42803 -> 10:9942 | GRT-LABEL: DESIGN-FAIL: overflow 9942 at round 10 > 1000 |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-3451524 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 3.3 | grt rounds 2 overflow 5:65651 -> 10:2181 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | otc-3085571-27050 | 3085571 | 5_1_grt | 3.8 | grt rounds 2 overflow 5:23439 -> 10:11152 | GRT-LABEL: DESIGN-FAIL: overflow 11152 at round 10 > 1000 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 4.5 | grt rounds 2 overflow 5:46959 -> 10:39413 | GRT-LABEL: DESIGN-FAIL: overflow 39413 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 8.2 | last meaningful line 0.3 h ago (426/426 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 8.2 | drt_violations best 46624 last 46624 rows 1 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | otc-3753611-14830 | 3753611 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-3891023-23013 | 3891023 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 4.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-1088547 | s2eco-dp_kv3_pc_v1 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-976741 | s2eco-dp_ot_s81sl_leaf__t54 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t14_10 | tiles_chainSb_tiles_t14_10 | drt | 0.3 | last meaningful line 0.0 h ago (832/832 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t16_11 | tiles_chainSb_tiles_t16_11 | drt | 0.4 | last meaningful line 0.0 h ago (475/475 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t4_26 | tiles_chainSb_tiles_t4_26 | drt | 0.4 | last meaningful line 0.0 h ago (861/861 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t7_27 | tiles_chainSb_tiles_t7_27 | drt | 0.7 | last meaningful line 0.0 h ago (1030/1030 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | acl-95422 | acl | s2close.queue | 4.0 | last meaningful line 3.8 h ago (4/4 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.2 h ago (132/132 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3705132 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 4.6 | last meaningful line 0.1 h ago (88/88 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1568103 | hd_lep0N | 6_report | 7.4 | last meaningful line 0.1 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3290574 | kv3_pc_v1 | 5_2_route | 5.1 | drt_violations best 106523 last 106523 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-3238953 | ot_s81sl_leaf__t6 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-529054 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 3.5 | last meaningful line 0.7 h ago (2466/3472 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 4.5 | last meaningful line 2.3 h ago (86/86 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 3.4 | last meaningful line 0.1 h ago (185/185 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-645207 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 3.3 | overflow best 0.2983 last 0.4872 rows 158 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-1387131 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 2.5 | overflow best 0.405 last 0.405 rows 35 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-224637-24522 | 224637 | validate | 3.8 | last meaningful line 0.5 h ago (3500/3501 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-2501383-14562 | 2501383 | - | 11.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-2653546-18373 | 2653546 | winroute | 0.9 | last meaningful line 0.0 h ago (1243/1243 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2674352-22838 | 2674352 | winroute | 0.9 | last meaningful line 0.1 h ago (1247/1247 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2683102-5855 | 2683102 | winroute | 0.9 | last meaningful line 0.0 h ago (1331/1331 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-3374446-11345 | 3374446 | apply | 0.6 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3402462-23818 | 3402462 | apply | 0.6 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3513221-13207 | 3513221 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3600139-20981 | 3600139 | apply | 0.4 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3646393-22330 | 3646393 | apply | 0.4 | last meaningful line 0.2 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3772673-1496 | 3772673 | winroute | 0.3 | last meaningful line 0.1 h ago (395/395 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3872482-22118 | 3872482 | winroute | 0.2 | last meaningful line 0.0 h ago (197/197 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3876746-307 | 3876746 | drv | 0.2 | last meaningful line 0.1 h ago (18/18 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3886126-7107 | 3886126 | winroute | 0.1 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3904420-15161 | 3904420 | winroute | 0.1 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e08b358d-3923370 | s2eco-dp_kv3_pc_v1 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v6n-3452838 | s2eco-dp_kv3_pv_v6n | - | 5.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 5.3 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t38-1481131 | s2eco-dp_ot_s81sl_leaf__t38 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | so_2089957_short_9f446be56c | so_2089957_short_9f446be56c | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | so_2300901_ff_23667 | so_2300901_ff_23667 | sta | 0.9 | last meaningful line 0.0 h ago (60532/60532 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_2300901_tt_23667 | so_2300901_tt_23667 | sta | 0.9 | last meaningful line 0.0 h ago (5355/5355 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t10_23 | tiles_chainSb_tiles_t10_23 | drt | 0.3 | last meaningful line 0.0 h ago (477/477 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t13_19 | tiles_chainSb_tiles_t13_19 | drt | 0.8 | last meaningful line 0.1 h ago (921/921 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t17_21 | tiles_chainSb_tiles_t17_21 | drt | 0.8 | last meaningful line 0.1 h ago (681/681 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t18_19 | tiles_chainSb_tiles_t18_19 | drt | 0.8 | last meaningful line 0.0 h ago (693/693 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t18_7 | tiles_chainSb_tiles_t18_7 | drt | 0.1 | last meaningful line 0.0 h ago (647/647 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_6 | tiles_chainSb_tiles_t20_6 | drt | 0.4 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (273/274 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | pregrt_ff_hold | 31.7 | last meaningful line 0.0 h ago (1108/1108 lines) | YOUNG: evidence 0.5 h < 2.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 18.5 | last meaningful line 0.2 h ago (410/411 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 4_1_cts | 0.6 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3434061 | ot_s81sl_leaf__t44 | 5_2_route | 3.4 | drt_violations best 35143 last 35143 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-391113 | sle_ctl | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (303/305 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 5_1_grt | 36.3 | last meaningful line 0.1 h ago (151/151 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | 5_2_route | 6.2 | last meaningful line 0.1 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (13977/13977 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3328757 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 3.5 | last meaningful line 1.6 h ago (383/1391 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 0.9 | last meaningful line 0.2 h ago (1272/1272 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-1324758-21021 | 1324758 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-1468113-20107 | 1468113 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | otc-1529656-20647 | 1529656 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (229/229 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1531049-20797 | 1531049 | run | 0.6 | last meaningful line 0.2 h ago (238/238 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1535635-5767 | 1535635 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-1747841-2861 | 1747841 | seed.ff | 0.4 | last meaningful line 0.2 h ago (1445/1445 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-1859538-455 | 1859538 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-1881312-3079 | 1881312 | winroute | 0.2 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-263748-31065 | 263748 | scan | 1.9 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-285873-5975 | 285873 | run | 1.9 | last meaningful line 0.1 h ago (10071/10072 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 51.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-334507-28716 | 334507 | trial | 1.9 | last meaningful line 0.2 h ago (1412/1413 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-3499164-12349 | 3499164 | 5_2_route | 3.3 | last meaningful line 0.6 h ago (347/348 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc14 | otc-355355-4002 | 355355 | 5_1_grt | 1.9 | last meaningful line 0.8 h ago (391/1402 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 32.3 |  | NO-DATA: no log found |  |
| epyc14 | so_1703268_short_f7e6717e7a | so_1703268_short_f7e6717e7a | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1729994_pg_86650 | so_1729994_pg_86650 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_910308_ff_79174 | so_910308_ff_79174 | signoff_stage2_20261213_060944 | 1.4 |  | NO-DATA: empty log |  |
| epyc14 | so_910308_tt_79174 | so_910308_tt_79174 | signoff_stage2_20261213_060944 | 1.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-cbf_q00_s2-2301277 | cbf_q00_s2 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (148/148 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 5.2 | last meaningful line 0.8 h ago (384/385 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 17.9 | last meaningful line 0.8 h ago (116/116 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 5.2 | last meaningful line 1.0 h ago (392/393 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 4.1 | last meaningful line 0.2 h ago (389/389 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 4.7 | last meaningful line 0.3 h ago (374/375 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6ne-1231755 | kv3_pv_v6ne | 5_1_grt | 4.1 | last meaningful line 0.2 h ago (362/1369 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 4.7 | last meaningful line 0.2 h ago (370/370 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 4.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 4.1 | last meaningful line 0.0 h ago (353/353 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 4.5 | last meaningful line 4.0 h ago (1486/2492 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 4.4 | last meaningful line 1.0 h ago (2487/2488 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-1480159-28500 | 1480159 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1774120-31183 | 1774120 | run | 3.8 | last meaningful line 0.0 h ago (1421/1421 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | otc-1823469-4169 | 1823469 | session | 1.1 | last meaningful line 0.1 h ago (344/344 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | otc-1844792-23181 | 1844792 | run | 3.7 | last meaningful line 0.1 h ago (1386/1387 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | otc-1854480-4773 | 1854480 | run | 3.7 | last meaningful line 0.0 h ago (1416/1416 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | otc-2471289-27039 | 2471289 | run | 3.4 | repair_Remaining best 39040 last 39040 rows 173 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-2482716-18522 | 2482716 | run | 3.4 | last meaningful line 0.1 h ago (11367/11367 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-4030092-31341 | 4030092 | winroute | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-4087178-9074 | 4087178 | reduce | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-1040171 | s2eco-dp_kv3_pc_v1 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-1465584 | s2eco-dp_kv3_pc_v1 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 0.7 | last meaningful line 0.2 h ago (267/268 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | 4_1_cts | 72.3 | last meaningful line 0.8 h ago (12092/12092 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-2343727 | ot_s81sl_leaf__t67 | 5_1_grt | 1.0 | last meaningful line 0.3 h ago (326/1337 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-2344862 | ot_s81sl_leaf__t67 | 5_1_grt | 1.0 | last meaningful line 0.3 h ago (251/261 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 0.7 | last meaningful line 0.1 h ago (293/293 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-2447300-29319 | 2447300 | run | 0.9 | last meaningful line 0.0 h ago (5960/5960 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 0.9 | last meaningful line 0.3 h ago (162/162 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2846957-16253 | 2846957 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (70/70 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3557632-1465 | 3557632 | combo.tt | 0.2 | last meaningful line 0.2 h ago (1463/1463 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3584384-6047 | 3584384 | mapped8.ff | 0.2 | last meaningful line 0.2 h ago (1462/1462 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3777064-1026 | 3777064 | winroute | 0.1 | last meaningful line 0.0 h ago (275/275 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3815526-12959 | 3815526 | winroute | 0.0 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3817495-1492 | 3817495 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3818593-27518 | 3818593 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2299527 | s2eco-dp_kv3_pc_v1 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_2157759_ff_61043 | so_2157759_ff_61043 | s2close.queue | 1.1 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | so_2157759_tt_61043 | so_2157759_tt_61043 | s2close.queue | 1.1 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | so_3048858_short_cd7735e68b | so_3048858_short_cd7735e68b | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_3704104_ff_33836 | so_3704104_ff_33836 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_3704104_tt_33836 | so_3704104_tt_33836 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t12_24 | tiles_chainSb_tiles_t12_24 | drt | 0.8 | last meaningful line 0.1 h ago (721/721 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t28_18 | tiles_chainSb_tiles_t28_18 | drt | 0.1 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t8_11 | tiles_chainSb_tiles_t8_11 | drt | 0.1 | last meaningful line 0.0 h ago (421/421 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t8_14 | tiles_chainSb_tiles_t8_14 | drt | 0.3 | last meaningful line 0.0 h ago (631/631 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t8_27 | tiles_chainSb_tiles_t8_27 | drt | 0.6 | last meaningful line 0.0 h ago (1099/1099 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kit-2851217 | kit | abstract_exact | 15.2 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-1256698-25091 | 1256698 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (274/274 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 1.6 | last meaningful line 1.0 h ago (13/13 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-1470967-10674 | 1470967 | winroute | 0.2 | last meaningful line 0.0 h ago (337/337 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-1495663-28860 | 1495663 | winroute | 0.2 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-1512798-30849 | 1512798 | winroute | 0.1 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-209242-24075 | 209242 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2637441-4255 | 2637441 | stage2 | 2.5 | last meaningful line 2.0 h ago (6/6 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | otc-832007-32071 | 832007 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 4.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 4.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-4133757 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3843571 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 10.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 6.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3348091 | s2eco-dp_slw_su_c | - | 10.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-273917 | s2eco-eng__t1 | route | 1.3 | last meaningful line 0.1 h ago (397/397 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | so_598906_short_7c36c4ef5f | so_598906_short_7c36c4ef5f | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_807433_pg_25706 | so_807433_pg_25706 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t15_18 | tiles_chainSb_tiles_t15_18 | drt | 0.4 | last meaningful line 0.1 h ago (878/878 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t18_27 | tiles_chainSb_tiles_t18_27 | drt | 0.5 | last meaningful line 0.0 h ago (644/644 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t19_7 | tiles_chainSb_tiles_t19_7 | drt | 0.9 | last meaningful line 0.1 h ago (722/722 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t23_16 | tiles_chainSb_tiles_t23_16 | drt | 0.1 | last meaningful line 0.1 h ago (488/488 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t25_17 | tiles_chainSb_tiles_t25_17 | drt | 0.7 | last meaningful line 0.0 h ago (699/699 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t4_16 | tiles_chainSb_tiles_t4_16 | drt | 0.4 | last meaningful line 0.0 h ago (521/521 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.1 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.4 | overflow best 0.1983 last 0.1983 rows 75 | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kit-2543774 | kit | 2_4_floorplan_pdn | 0.7 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | abstract_exact | 21.5 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | 5_2_route | 1.4 | last meaningful line 0.3 h ago (310/311 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | serdes_final_bind | 91.7 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | otc-1276930-8017 | 1276930 | trial | 0.9 | last meaningful line 0.3 h ago (663/663 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_2117114_short_d6155a12eb | so_2117114_short_d6155a12eb | abstract_exact | 0.7 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 23.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | prd-s2eco-sigcol-pv74ebbc00-3644247 | s2eco-sigcol-pv74ebbc00 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3317518-26438 | 3317518 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3659769-6061 | 3659769 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3689759-31741 | 3689759 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3692785-3849 | 3692785 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3503784_pg_93707 | so_3503784_pg_93707 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3716676_pg_80120 | so_3716676_pg_80120 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-632298-29691 | 632298 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_1_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2450519 | s2eco-col_h9_r1__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3799484 | s2eco-dp_col_h9_r0_p2__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-2476906 | s2eco-dp_col_h9_r0_p5__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 50.0 | drt_violations best 83429 last 83429 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 21.5 | last meaningful line 5.3 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 21.5 | last meaningful line 6.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 34.3 | drt_violations best 59027 last 59027 rows 1 | before-window best 59027, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 10.4 | last meaningful line 2.2 h ago (12/12 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 0.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 72.5 | last meaningful line 0.6 h ago (70/70 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 49.4 | overflow best 0.7663 last 0.7663 rows 25 | before-window best 0.8745, window best 0.7663 | PROGRESS: overflow improved 12.4 % in window |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 21.5 | last meaningful line 6.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 21.5 | last meaningful line 6.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 21.5 | last meaningful line 6.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 20.2 | drt_violations best 12281 last 12281 rows 2 | before-window best 115778, window best 12281 | PROGRESS: drt_violations improved 89.4 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 20.5 | drt_violations best 13068 last 13068 rows 2 | before-window best 115365, window best 13068 | PROGRESS: drt_violations improved 88.7 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 20.2 | drt_violations best 12307 last 12307 rows 2 | before-window best 112371, window best 12307 | PROGRESS: drt_violations improved 89.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 20.7 | drt_violations best 120741 last 120741 rows 1 | before-window best 120741, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 24.6 | last meaningful line 0.0 h ago (8213/8213 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 21.5 | last meaningful line 3.8 h ago (8/8 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-hd_lep0N-1931592 | hd_lep0N | 6_report | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 27.6 |  | PAUSED: container cgroup is frozen |  |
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

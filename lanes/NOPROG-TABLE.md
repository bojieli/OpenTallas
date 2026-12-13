# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 02:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 4, 'YOUNG': 121, 'NO-DATA': 48, 'KEEP': 47, 'PROGRESS': 20, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 22.8 | last meaningful line 20.3 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 24.0 | last meaningful line 8.8 h ago (4/4 lines) | NO-PROGRESS: no new non-iteration log line for 8.8 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc14 | otc-3405756-725 | 3405756 | run | 5.9 | repair_TNS best 741446 last 741446 rows 6 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -334.43 ps (< -300, gate TT >= -42); job age 5. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 37.0 | overflow best 0.2268 last 0.3949 rows 3554 | before-window best 0.2268, window best 0.3871 | NO-PROGRESS: overflow best 0.3871 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2447300-29319 | 2447300 | 5_1_grt | 3.4 | grt_hold_TNS best 961136 last 961136 rows 3 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -334.43 ps (< -300, gate TT >= -42); job age 3. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 29.3 | overflow best 0.2186 last 0.5332 rows 2086 | before-window best 0.2186, window best 0.3646 | NO-PROGRESS: overflow best 0.3646 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 73.9 | last meaningful line 73.8 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 73.8 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:50633 -> 10:43041 | GRT-LABEL: DESIGN-FAIL: overflow 43041 at round 10 > 1000 |  |
| epyc14 | dpkit-kv3_hg_v1__r889141819-3456336 | kv3_hg_v1__r889141819 | 5_1_grt | 5.8 | grt rounds 1 overflow 5:32718 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 5.9 | grt rounds 2 overflow 5:21947 -> 10:16615 | GRT-LABEL: DESIGN-FAIL: overflow 16615 at round 10 > 1000 |  |
| epyc14 | otc-334507-28716 | 334507 | 5_1_grt | 4.4 | grt rounds 2 overflow 5:24567 -> 10:13088 | GRT-LABEL: DESIGN-FAIL: overflow 13088 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 10.7 | last meaningful line 2.3 h ago (435/436 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (10744/10744 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_sys_c-651298 | kv3_sys_c | 3_5_place_dp | 2.0 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-2656338-22460 | 2656338 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-2704177-685 | 2704177 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.1793 last 0.1793 rows 39 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | otc-2785144-15796 | 2785144 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3408898-24405 | 3408898 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3425567-27790 | 3425567 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3891023-23013 | 3891023 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-4094818-5891 | 4094818 | s2close.queue | 2.5 | last meaningful line 2.3 h ago (16/16 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | otc-631856-13730 | 631856 | 4_1_cts | 2.0 | last meaningful line 0.3 h ago (53/53 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 2.5 | last meaningful line 2.3 h ago (7/7 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 7.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-976741 | s2eco-dp_ot_s81sl_leaf__t54 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 2.5 | last meaningful line 2.5 h ago (17/17 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t16_13 | tiles_chainSb_tiles_t16_13 | drt | 0.3 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t24_23 | tiles_chainSb_tiles_t24_23 | drt | 0.0 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t27_24 | tiles_chainSb_tiles_t27_24 | drt | 0.3 | last meaningful line 0.0 h ago (564/564 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t6_22 | tiles_chainSb_tiles_t6_22 | drt | 0.3 | last meaningful line 0.0 h ago (622/622 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | ap-render-kvlane_hubc_dp-1816927 | ap-render-kvlane_hubc_dp | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 1.2 | last meaningful line 0.1 h ago (131/131 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 2.6 | overflow best 0.9939 last 0.9939 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.9 | overflow best 0.1994 last 0.1994 rows 42 | YOUNG: stage 0.3 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3705132 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 6.9 | last meaningful line 1.0 h ago (340/1346 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3290574 | kv3_pc_v1 | 6_report | 7.4 | last meaningful line -0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 4_1_cts | 6.8 | last meaningful line 0.2 h ago (11234/11234 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-1387131 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 4.8 | overflow best 0.2979 last 0.3236 rows 235 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | kvlane_hubc_dp | kvlane_hubc_dp | 3_5_place_dp | 1.9 | last meaningful line 1.4 h ago (167/167 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | otc-1437155-15411 | 1437155 | winroute | 0.6 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1438231-9175 | 1438231 | reduce | 0.6 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1455478-29848 | 1455478 | apply | 0.6 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1607722-10483 | 1607722 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-1642754-777 | 1642754 | apply | 0.4 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1752408-17223 | 1752408 | drv | 0.3 | last meaningful line 0.2 h ago (18/18 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1978515-13486 | 1978515 | reduce | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2501383-14562 | 2501383 | - | 13.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-3513221-13207 | 3513221 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-3876644 | s2eco-dp_kv3_hroot | route | 1.9 | last meaningful line 0.1 h ago (545/545 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_io_cor_v1-4044996 | s2eco-dp_kv3_io_cor_v1 | route | 1.7 | last meaningful line 0.1 h ago (409/409 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc13 | so_1347716_ff_89445 | so_1347716_ff_89445 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_1347716_tt_89445 | so_1347716_tt_89445 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_1831397_ff_78121 | so_1831397_ff_78121 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_1831397_tt_78121 | so_1831397_tt_78121 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | tiles_chainSb_tiles_t12_25 | tiles_chainSb_tiles_t12_25 | drt | 0.2 | last meaningful line 0.0 h ago (391/391 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t12_28 | tiles_chainSb_tiles_t12_28 | drt | 0.4 | last meaningful line 0.0 h ago (751/751 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t16_23 | tiles_chainSb_tiles_t16_23 | drt | 0.4 | last meaningful line 0.0 h ago (444/444 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_23 | tiles_chainSb_tiles_t20_23 | drt | 0.7 | last meaningful line 0.1 h ago (553/553 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_9 | tiles_chainSb_tiles_t20_9 | drt | 0.5 | last meaningful line 0.0 h ago (614/614 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t26_14 | tiles_chainSb_tiles_t26_14 | drt | 0.3 | last meaningful line 0.0 h ago (727/727 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 4.3 | drt_violations best 129586 last 129586 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 5_2_route | 34.2 | last meaningful line 0.2 h ago (281/282 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 21.0 | drt_violations best 102380 last 102380 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_1_grt | 3.1 | last meaningful line 0.5 h ago (359/1372 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3434061 | ot_s81sl_leaf__t44 | abstract_exact | 5.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (180/180 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2967873 | sle_ctl | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (179/179 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 4_1_cts | 0.7 | last meaningful line 0.2 h ago (15409/15409 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 5_2_route | 38.8 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | 5_2_route | 8.7 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 3.4 | last meaningful line 0.2 h ago (1341/1341 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-2170129-12493 | 2170129 | signal | 2.3 | repair_TNS best 961094 last 961094 rows 4 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-2171488-25550 | 2171488 | 5_1_grt | 2.3 | grt_hold_TNS best 830879 last 830879 rows 3 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 53.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2966061-2900 | 2966061 | place | 1.2 | repair_Remaining best 367179 last 367179 rows 138 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2974178-20266 | 2974178 | run | 1.2 | last meaningful line 0.0 h ago (5201/5202 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2988183-10915 | 2988183 | run | 1.2 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2989129-11467 | 2989129 | runG | 1.2 | last meaningful line 0.0 h ago (1004/1004 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2990869-28425 | 2990869 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.5563 last 0.6436 rows 11 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | otc-2996099-8128 | 2996099 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (283/1294 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-2996714-25686 | 2996714 | runG | 1.2 | last meaningful line 0.0 h ago (1009/1009 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | otc-3364742-10133 | 3364742 | run | 0.7 | last meaningful line 0.0 h ago (260/260 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-3436377-30090 | 3436377 | replay | 0.6 | last meaningful line 0.0 h ago (681/681 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3499164-12349 | 3499164 | validate | 5.8 | last meaningful line 0.2 h ago (1846/1846 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc14 | otc-3499563-13172 | 3499563 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-3499708-521 | 3499708 | abstract_exact | 0.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-355355-4002 | 355355 | trial | 4.4 | last meaningful line 0.7 h ago (1425/1426 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-3680653-2174 | 3680653 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-3790246-28719 | 3790246 | winroute | 0.2 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-2816173 | s2eco-dp_slw_hc2 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc14 | so_3768889_ff_74891 | so_3768889_ff_74891 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3768889_tt_74891 | so_3768889_tt_74891 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 6.6 | last meaningful line 0.8 h ago (400/401 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 7.2 | last meaningful line 0.5 h ago (386/387 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 7.2 | last meaningful line 0.3 h ago (385/386 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 6.6 | last meaningful line 0.5 h ago (381/382 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 6.6 | last meaningful line 0.5 h ago (373/374 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-104084-25051 | 104084 | winroute | 0.1 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1823469-4169 | 1823469 | session | 3.6 | last meaningful line 0.0 h ago (871/871 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-2471289-27039 | 2471289 | run | 5.9 | repair_TNS best 1.17957e+06 last 1.17957e+06 rows 6 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-29093-8996 | 29093 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-4121955-30853 | 4121955 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-1040171 | s2eco-dp_kv3_pc_v1 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-1465584 | s2eco-dp_kv3_pc_v1 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 3.2 | drt_violations best 134073 last 134073 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 3_3_place_gp | 2.9 | overflow best 0.1933 last 0.1933 rows 39 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-2381583 | kv3_pv_v4ne | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 4_1_cts | 0.4 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (224/224 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_1_grt | 1.8 | last meaningful line 1.0 h ago (325/1344 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-rs__t6_rs_route-4179808 | rs__t6_rs_route | 1_1_yosys_canonicalize | 0.0 | last meaningful line -0.0 h ago (230/230 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 3.2 | last meaningful line 0.5 h ago (310/311 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-2467822-30324 | 2467822 | run | 3.4 | repair_TNS best 1.18538e+06 last 1.18538e+06 rows 4 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 3.4 | last meaningful line 0.4 h ago (427/427 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | otc-2846957-16253 | 2846957 | s2close.queue | 3.2 | last meaningful line 3.0 h ago (70/70 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | otc-72835-11510 | 72835 | export_ss | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-822961-18934 | 822961 | scan | 1.6 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2299527 | s2eco-dp_kv3_pc_v1 | s2close.queue | 3.5 | last meaningful line 3.3 h ago (5/5 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3817413 | s2eco-dp_ot_s81sl_leaf__t51 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3428624_ff_7649 | so_3428624_ff_7649 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_3428624_tt_7649 | so_3428624_tt_7649 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_10 | tiles_chainSb_tiles_t19_10 | drt | 1.0 | last meaningful line 0.1 h ago (699/699 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t22_15 | tiles_chainSb_tiles_t22_15 | drt | 0.4 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t23_24 | tiles_chainSb_tiles_t23_24 | drt | 0.2 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t4_27 | tiles_chainSb_tiles_t4_27 | drt | 0.4 | last meaningful line 0.0 h ago (674/674 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t7_28 | tiles_chainSb_tiles_t7_28 | drt | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t9_20 | tiles_chainSb_tiles_t9_20 | drt | 0.5 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-kit-2851217 | kit | abstract_exact | 17.7 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 4.1 | last meaningful line 3.5 h ago (13/13 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | otc-2150749-20432 | 2150749 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2633528-22229 | 2633528 | future.truth | 1.4 |  | NO-DATA: empty log |  |
| epyc9 | otc-2637441-4255 | 2637441 | stage2 | 5.0 | last meaningful line 4.5 h ago (6/6 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3165103-10689 | 3165103 | tool | 0.9 | repair_Violations best 1329 last 1329 rows 79 | YOUNG: stage 0.9 h < 1 h |  |
| epyc9 | otc-3949078-11214 | 3949078 | drc | 0.0 | last meaningful line 0.0 h ago (52/52 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-3951495-10401 | 3951495 | drc | 0.0 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 6.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 6.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-4133757 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3843571 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 7.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 13.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 8.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-273917 | s2eco-eng__t1 | route | 3.8 | last meaningful line 0.4 h ago (413/413 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc9 | so_2896454_ff_33227 | so_2896454_ff_33227 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2896454_tt_33227 | so_2896454_tt_33227 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t14_27 | tiles_chainSb_tiles_t14_27 | drt | 0.3 | last meaningful line 0.0 h ago (424/424 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t16_16 | tiles_chainSb_tiles_t16_16 | drt | 1.1 | last meaningful line 0.0 h ago (617/617 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t23_29 | tiles_chainSb_tiles_t23_29 | drt | 0.1 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t26_9 | tiles_chainSb_tiles_t26_9 | drt | 0.3 | last meaningful line 0.0 h ago (612/612 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t27_15 | tiles_chainSb_tiles_t27_15 | drt | 0.5 | last meaningful line 0.0 h ago (624/624 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t7_2 | tiles_chainSb_tiles_t7_2 | drt | 0.1 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 3.4 | last meaningful line 1.3 h ago (134/134 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 3.4 | last meaningful line 0.3 h ago (57/57 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 3.9 | last meaningful line 1.8 h ago (50/50 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.9 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | abstract_exact | 24.0 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | 5_2_route | 3.9 | last meaningful line 0.5 h ago (322/323 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 2.1 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_3_place_gp | 2.1 | overflow best 0.7964 last 0.7964 rows 25 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.1 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | ctsgrt | 1.6 | last meaningful line 1.0 h ago (59/59 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-2068018-31134 | 2068018 | trial | 1.3 | last meaningful line 0.1 h ago (529/529 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-3509015-31785 | 3509015 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | otc-3675738-12398 | 3675738 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-459615-16413 | 459615 | ctsgrt | 2.2 | last meaningful line 0.4 h ago (60/60 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | so_3219742_short_2953740b98 | so_3219742_short_2953740b98 | stage1 | 0.6 |  | NO-DATA: empty log |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 25.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1850276-19337 | 1850276 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1869555-16004 | 1869555 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3268345 | s2eco-col_h9_r2__t1 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3598977 | s2eco-col_h9_r2__t1 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3638573 | s2eco-col_h9_r2__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3646958 | s2eco-col_h9_r2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 4_1_cts | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-631612 | s2eco-col_h9_r1__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-282850-7681 | 282850 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3565990-27869 | 3565990 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3577264-7997 | 3577264 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_1_grt | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3626684 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2106529_pg_35296 | so_2106529_pg_35296 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3161598-15356 | 3161598 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3799484 | s2eco-dp_col_h9_r0_p2__t1 | - | 3.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-2476906 | s2eco-dp_col_h9_r0_p5__t1 | - | 3.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 52.5 | drt_violations best 12135 last 12135 rows 2 | before-window best 83429, window best 12135 | PROGRESS: drt_violations improved 85.5 % in window |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 10.7 | drt_violations best 46624 last 46624 rows 1 | before-window best 46624, window best 46624 | PROGRESS: drt_violations: active iteration at 20089 < best completed total 46624 (in-itera |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 24.0 | last meaningful line 7.8 h ago (5/5 lines) | PROGRESS: computing (4.62 cores), quiet 7.81 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-hd_lep0N-1568103 | hd_lep0N | generate_abstract | 9.6 | last meaningful line 0.3 h ago (55/55 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 12.9 | last meaningful line 4.7 h ago (12/12 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 7.7 | drt_violations best 116185 last 116185 rows 1 | before-window best 116185, window best 116185 | PROGRESS: drt_violations: active iteration at 108005 < best completed total 116185 (in-ite |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 20.4 | last meaningful line 0.5 h ago (123/123 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 7.7 | last meaningful line 1.0 h ago (400/401 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 7.0 | last meaningful line 6.5 h ago (1486/2494 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 6.9 | last meaningful line 1.0 h ago (2493/2494 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 7.0 | last meaningful line 5.3 h ago (1451/2459 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 75.0 | last meaningful line 3.1 h ago (70/70 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 51.9 | overflow best 0.3075 last 0.453 rows 80 | before-window best 0.8745, window best 0.3075 | PROGRESS: overflow improved 64.8 % in window |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 24.0 | last meaningful line 8.8 h ago (4/4 lines) | PROGRESS: computing (2.85 cores), quiet 8.82 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 24.0 | last meaningful line 8.8 h ago (4/4 lines) | PROGRESS: computing (5.05 cores), quiet 8.82 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 24.0 | last meaningful line 8.8 h ago (4/4 lines) | PROGRESS: computing (4.2 cores), quiet 8.82 h < 12 h: silence is not a stall while the CPU |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 22.7 | drt_violations best 21 last 21 rows 51 | before-window best 115778, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 23.0 | drt_violations best 23 last 23 rows 40 | before-window best 115365, window best 23 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 22.7 | drt_violations best 21 last 38 rows 47 | before-window best 112371, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 23.2 | drt_violations best 5495 last 5495 rows 3 | before-window best 120741, window best 5495 | PROGRESS: drt_violations improved 95.4 % in window |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 29.9 |  | PAUSED: container cgroup is frozen |  |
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

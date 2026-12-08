# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 15:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'NO-DATA': 33, 'YOUNG': 75, 'KEEP': 64, 'PROGRESS': 21, 'PAUSED': 109}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-2136352 | svc_hi_dsdv_svc_rs__t5 | 4_1_cts | 7.2 | last meaningful line 0.0 h ago (10106/10106 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -2851.54 ps (< -300, gate TT >= -42); job age 7.2  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 7.6 | overflow best 0.2992 last 0.6874 rows 1438 | before-window best 0.3036, window best 0.2992 | NO-PROGRESS: overflow best 0.2992 vs 0.3036 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (QC-PLACE decides; never |
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 5.4 | grt rounds 2 overflow 5:48278 -> 10:11467 | GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000 |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-2289046 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 6.8 | grt rounds 2 overflow 5:56206 -> 10:32671 | GRT-LABEL: DESIGN-FAIL: overflow 32671 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-ot-s81sl-leaf--t33-dump-1275296 | ot-s81sl-leaf--t33-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-coll_core-479540 | coll_core | 3_3_place_gp | 2.6 | overflow best 0.2969 last 0.5151 rows 215 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-23294 | dsdv_slice_iq_C__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.4544 last 0.4544 rows 34 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 5_2_route | 11.2 | last meaningful line 0.5 h ago (289/290 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3897296 | ot_s81sl_leaf__t26 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-2513174 | ot_s81sl_leaf__t28 | 6_report | 7.5 | last meaningful line 0.0 h ago (129/129 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-2392344 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.8 | overflow best 0.3 last 0.5117 rows 133 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-412052 | svc_hi_dsdv_svc_rs__t3 | 3_4_place_resized | 2.6 | last meaningful line 0.0 h ago (488/488 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_2924824_pg_66941 | so_2924824_pg_66941 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-glue-3641919 | glue | 6_report | 5.9 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t25__cl431c660f-2349806 | ot_s81sl_leaf__t25 | 6_report | 3.7 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-631404 | ot_s81sl_leaf__t38 | 5_2_route | 5.0 | drt_violations best 35118 last 35118 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t34-3395505 | s2eco-dp_ot_s81sl_leaf__t34 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2068666 | s2eco-dp_ot_s81sl_leaf__t65 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc13 | so_1175198_pg_27763 | so_1175198_pg_27763 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_1568939_pg_84769 | so_1568939_pg_84769 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_1574681_pg_15824 | so_1574681_pg_15824 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_1775955_ff_23943 | so_1775955_ff_23943 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1775955_tt_23943 | so_1775955_tt_23943 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_1824666_short_0d591c5c3a | so_1824666_short_0d591c5c3a | s2close.queue | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_57306_pg_20577 | so_57306_pg_20577 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-native59-1699392 | native59 | 5_2_route | 7.8 | drt_violations best 12055 last 12055 rows 2 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_stm_v2__cl7b3062fa-1703506 | sle_stm_v2 | 5_2_route | 7.8 | drt_violations best 6832 last 6832 rows 2 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc14 | otc-2273629-30176 | 2273629 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2398943-24162 | 2398943 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3576549-28855 | 3576549 | 5_2_route | 4.8 | drt_violations best 440 last 440 rows 3 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | otc-3894483-10182 | 3894483 | 5_2_route | 4.5 | drt_violations best 680 last 680 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-1801845 | s2eco-dp_hd_lep0N_w | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | abstract_exact | 13.1 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-514026 | serdes__t14 | 5_2_route | 10.4 | drt_violations best 55640 last 55640 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 10.4 | last meaningful line 4.2 h ago (375/1424 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_3_place_gp | 1.6 | overflow best 0.3057 last 0.6093 rows 113 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-38976 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 6.6 | last meaningful line 2.8 h ago (1331/2338 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-39436 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 6.6 | last meaningful line 3.5 h ago (2462/3470 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-1552581-8498 | 1552581 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1554640-20491 | 1554640 | drt | 0.3 | last meaningful line 0.0 h ago (648/648 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1555752-7021 | 1555752 | drt | 0.3 | last meaningful line 0.0 h ago (707/707 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1687178-17231 | 1687178 | lec | 0.2 | LEC last write 0.0 h ago | YOUNG: evidence 0.2 h < 6 h |  |
| epyc7 | otc-1802286-940 | 1802286 | drt | 0.2 | last meaningful line 0.0 h ago (450/450 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1803606-16458 | 1803606 | drt | 0.2 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1891220-22374 | 1891220 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2009285-15720 | 2009285 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2015395-3042 | 2015395 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | pdaudit2-ot_s81sl_leaf__t33.dfd52d.pl_-2039035 | pdaudit2-ot_s81sl_leaf__t33.dfd52d.pl_ | dump | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | pdaudit2-ot_s81sl_leaf__t57.d374c1.pl_-2052833 | pdaudit2-ot_s81sl_leaf__t57.d374c1.pl_ | dump | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | pdaudit2-svc_hi_dsdv_svc_rs__t3.5d2aa3.pl_-2055378 | pdaudit2-svc_hi_dsdv_svc_rs__t3.5d2aa3.pl_ | dump | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | prd-s2eco-dp_hd_spn-1339846 | s2eco-dp_hd_spn | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | s81svc-gunit-pg-stock-shorts-1208 | s81svc-gunit-pg-stock-shorts | s2close.queue | 0.4 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t0_21 | tiles_head13s_tiles_t0_21 | drt | 0.1 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_15 | tiles_head13s_tiles_t1_15 | drt | 0.4 | last meaningful line 0.0 h ago (638/638 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_16 | tiles_head13s_tiles_t1_16 | drt | 0.3 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_23 | tiles_head13s_tiles_t1_23 | drt | 0.1 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_27 | tiles_head13s_tiles_t1_27 | drt | 0.7 | last meaningful line 0.1 h ago (664/664 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t1_8 | tiles_head13s_tiles_t1_8 | drt | 0.1 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t2_15 | tiles_head13s_tiles_t2_15 | drt | 0.2 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_head13s_tiles_t2_19 | tiles_head13s_tiles_t2_19 | drt | 0.3 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-170038 | kv3_hgi_v5 | 5_1_grt | 5.7 | last meaningful line 1.0 h ago (386/1403 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-173774 | kv3_hgi_v5 | 5_1_grt | 5.6 | last meaningful line 1.0 h ago (385/1406 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | 5_2_route | 4.7 | drt_violations best 44917 last 44917 rows 1 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_2_route | 4.7 | drt_violations best 53779 last 53779 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4118309 | ot_s81sl_kv_leaf__t3 | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t14-691907 | ot_s81sl_leaf__t14 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-3948126 | ot_s81sl_leaf__t17 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (112/112 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t52-3650804 | ot_s81sl_leaf__t52 | 5_1_grt | 1.1 | last meaningful line 0.2 h ago (322/1329 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3186525 | ot_s81sl_leaf__t66 | 5_1_grt | 5.1 | last meaningful line 0.7 h ago (326/1334 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1294825 | slw_hc3 | 5_2_route | 2.2 | last meaningful line 0.1 h ago (333/334 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-2877331-18513 | 2877331 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (24/24 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-3629625 | s2eco-dp_sle_fe_v2 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | qc-west-fe-tap-pg-1208 | qc-west-fe-tap-pg | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_ctl-3299149 | hd_ctl | 5_2_route | 1.4 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-3133183 | hd_host_e | 5_2_route | 1.5 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-4126770 | hd_lep0N | 3_3_place_gp | 0.9 | overflow best 0.2409 last 0.2639 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-hd_lep0N-585213 | hd_lep0N | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-3598910 | hd_mesh | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_spn_wshim_rx-3133387 | hd_spn_wshim_rx | 5_2_route | 1.5 | drt_violations best 4523 last 4523 rows 1 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_st_n3_turn-3133870 | hd_st_n3_turn | 5_2_route | 1.5 | last meaningful line 0.1 h ago (237/238 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_tile-3132691 | hd_tile | 5_2_route | 1.5 | last meaningful line 0.1 h ago (252/253 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-109776 | ot_s81sl_leaf__t11 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t2-2648490 | ot_s81sl_leaf__t2 | 3_4_place_resized | 1.8 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-596636 | ot_s81sl_leaf__t24 | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3170508 | ot_s81sl_leaf__t37 | 5_1_grt | 1.5 | last meaningful line 1.0 h ago (315/1332 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-699489 | ot_s81sl_leaf__t41 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (191/191 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-449971 | ot_s81sl_leaf__t43 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (192/192 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1022286 | ot_s81sl_leaf__t44 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-1627157 | ot_s81sl_leaf__t56 | 3_3_place_gp | 2.3 | overflow best 0.2111 last 0.2111 rows 344 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-808068 | ot_s81sl_leaf__t57 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-12866 | ot_s81sl_leaf__t6 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (322/328 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-4026918 | ot_s81sl_leaf__t68 | 5_2_route | 1.0 | last meaningful line 0.0 h ago (167/167 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-191849 | ot_s81sl_leaf__t71 | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (318/1329 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-4189479 | sle_ctl | 3_3_place_gp | 3.3 | overflow best 0.0988 last 0.0988 rows 366 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 12.2 | last meaningful line 2.0 h ago (13479/13479 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc9 | so_1314035_pg_91f045ffdd | so_1314035_pg_91f045ffdd | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_403044_ff_73679 | so_403044_ff_73679 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_403044_tt_73679 | so_403044_tt_73679 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (2/2 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | so_797713_pg_97491 | so_797713_pg_97491 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 22.0 | last meaningful line 0.3 h ago (346/347 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_1_grt | 19.6 | last meaningful line 0.4 h ago (403/420 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-465145-19143 | 465145 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-477069-26079 | 477069 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_2171301_ff_7457 | so_2171301_ff_7457 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | so_2171301_tt_7457 | so_2171301_tt_7457 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | so_629717_ff_13082 | so_629717_ff_13082 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel2 | so_629717_tt_13082 | so_629717_tt_13082 | signoff | 0.0 |  | NO-DATA: empty log |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv74ebbc00-125856 | col_h10_r1__t1 | 4_1_cts | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 4_1_cts | 0.7 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-151279 | col_h10_r1__t1 | 4_2_tapbal_grt | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 4_1_cts | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_2_route | 19.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_2_route | 19.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 4_1_cts | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 4_1_cts | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | abstract_exact | 19.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv6398a5b7-3553879 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-3567366 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-3572127 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-3571371 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-3570454 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvea45abf3-3974742 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | 4_2_tapbal_grt | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | abstract_exact | 20.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | abstract_exact | 21.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | abstract_exact | 21.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_2_route | 18.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-2348647 | col_h9_r0_p6__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-1190743 | col_h9_r1__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-1195039 | col_h9_r1__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-1201552 | col_h9_r1__t1 | 5_2_route | 8.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-1712873 | col_h9_r1__t1 | 5_2_route | 7.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 5_2_route | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-71275 | col_h10_r1__t1 | 5_2_route | 10.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_2_route | 9.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-1662529 | col_h9_r0_p4__t1 | 5_2_route | 9.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_2_route | 16.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | abstract_exact | 20.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | abstract_exact | 17.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_2_route | 20.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 5_2_route | 10.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | generate_abstract | 24.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 21.1 | drt_violations best 201 last 201 rows 24 | before-window best 68638, window best 201 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 21.5 | drt_violations best 196 last 196 rows 31 | before-window best 240, window best 196 | PROGRESS: drt_violations improved 18.3 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 21.1 | drt_violations best 207 last 220 rows 27 | before-window best 7310, window best 207 | PROGRESS: drt_violations improved 97.2 % in window |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 22.0 | drt_violations best 197 last 227 rows 27 | before-window best 4064, window best 197 | PROGRESS: drt_violations improved 95.2 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 7.8 | last meaningful line 0.3 h ago (14618/14618 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 11.2 | last meaningful line 5.5 h ago (2462/3472 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 19.8 | last meaningful line 8.8 h ago (1475/2482 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 14.0 | drt_violations best 224 last 224 rows 22 | before-window best 68381, window best 224 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 14.3 | drt_violations best 194 last 194 rows 21 | before-window best 69778, window best 194 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 17.2 | drt_violations best 196 last 196 rows 29 | before-window best 270, window best 196 | PROGRESS: drt_violations improved 27.4 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 19.8 | last meaningful line 12.3 h ago (328/1338 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 22.0 | last meaningful line 4.3 h ago (14715/14715 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hgi_v4-2676755 | kv3_hgi_v4 | 5_2_route | 7.6 | drt_violations best 53259 last 53259 rows 1 | before-window best 53259, window best 53259 | PROGRESS: drt_violations: active iteration at 11004 < best completed total 53259 (in-itera |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 18.4 | drt_violations best 237 last 237 rows 15 | before-window best 67545, window best 237 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 5_2_route | 16.6 | drt_violations best 64152 last 64152 rows 1 | before-window best 64152, window best 64152 | PROGRESS: drt_violations: active iteration at 18157 < best completed total 64152 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 5_2_route | 13.0 | drt_violations best 52028 last 52028 rows 1 | before-window best 52028, window best 52028 | PROGRESS: drt_violations: active iteration at 13333 < best completed total 52028 (in-itera |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 22.1 | drt_violations best 110868 last 110868 rows 1 | before-window best 110868, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 22.0 | drt_violations best 4135 last 4135 rows 3 | before-window best 67920, window best 4135 | PROGRESS: drt_violations improved 93.9 % in window |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 22.0 | drt_violations best 269 last 269 rows 11 | before-window best 67718, window best 269 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 22.0 | drt_violations best 255 last 255 rows 12 | before-window best 70560, window best 255 | PROGRESS: drt_violations improved 99.6 % in window |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 21.5 | drt_violations best 6454 last 6454 rows 3 | before-window best 90242, window best 6454 | PROGRESS: drt_violations improved 92.8 % in window |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-3561162 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-3573305 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-3583063 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3579951 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-3898367 | col_h9_r2__t1 | pregrt_ff_hold | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3914494 | col_h9_r2__t1 | 4_2_tapbal_grt | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hub_Wo-3425656 | kv3_hub_Wo | 3_1_place_gp_skip_io | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-947270 | ot_s81sl_leaf__t33 | 3_3_place_gp | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3786363-2425 | 3786363 | route | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 8.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 5_1_grt | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 11.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-1878551 | col_h10_r0_p4__t1 | 3_3_place_gp | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-1284569 | col_h10_r2__t1 | 5_2_route | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 5_1_grt | 9.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | 5_2_route | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 8.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 8.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 8.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 16.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1653667 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_hc1__cl68f9248e__cle683a076-192535 | slw_hc1 | 5_2_route | 4.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1951534-17930 | 1951534 | route | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | pdaudit2-sle_st_b_v1__pv0e7b1dcc.f8ee4b.pl_-2395117 | pdaudit2-sle_st_b_v1 | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-cbx_q10__cl89936551-fbe803c6 | s2eco-cbx_q10 | sqh_s2 | 4.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_2_route | 11.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_2_route | 9.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 5_2_route | 9.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 10.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 10.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 16.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 16.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 12.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-coll_core-2077048 | coll_core | 3_3_place_gp | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t29-2337481 | ot_s81sl_leaf__t29 | 4_1_cts | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 4.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1080818-7498 | 1080818 | route | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-1542778-23514 | 1542778 | lec | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 7.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3898205-13478 | 3898205 | lec | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3898250-23840 | 3898250 | lec | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3898258-5246 | 3898258 | lec | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-3898277-19754 | 3898277 | lec | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-496082-29143 | 496082 | lec | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 20.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 13.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 20.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3207026 | col_h9_r0_p4__t1 | 3_3_place_gp | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 9.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 4_1_cts | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_4_place_resized | 12.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-261091 | ot_s81sl_leaf__t32 | 3_1_place_gp_skip_io | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-707602 | ot_s81sl_leaf__t44 | 3_1_place_gp_skip_io | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t61-2550690 | ot_s81sl_leaf__t61 | 5_1_grt | 7.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 5_2_route | 12.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-s81dsdv-probe-y13 | s81dsdv-probe-y13 | grt | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 7.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 15.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 15.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 15.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | mus-lp-t2-drc-parent-original-23705 | mus-lp-t2-drc-parent-original | drc | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ot-rb-2228966-0-iter0 | ot-rb-2228966-0-iter0 | iter0 | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ot-rb-3052845-0-iter0 | ot-rb-3052845-0-iter0 | iter0 | 4.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 10.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3207703-32705 | 3207703 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-325815-14227 | 325815 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-994177-15883 | 994177 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_eng__t1-583125 | s2eco-dp_eng__t1 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | t37-vp-strobe-dpl-337760 | t37-vp-strobe-dpl | dpl | 0.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | ap-ageom-kw-ot-s81sl-leaf--t40--clf8bbdae1-dump-603862 | ot-s81sl-leaf--t40--clf8bbdae1-dump | - | 0.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0--237589 | ap-render-dpkit-kv3_pc_v1 | dump | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 16.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 16.8 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 16.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 16.8 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 2_1_floorplan | 3.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1470880 | ot_s81sl_leaf__t1 | 3_3_place_gp | 1.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t21-823869 | ot_s81sl_leaf__t21 | 3_3_place_gp | 1.8 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t36-1528188 | ot_s81sl_leaf__t36 | 3_3_place_gp | 1.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-1422217 | ot_s81sl_leaf__t45 | 3_3_place_gp | 1.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t62-1859054 | ot_s81sl_leaf__t62 | 3_3_place_gp | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t66-819803 | ot_s81sl_leaf__t66 | 3_3_place_gp | 2.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-781286 | ot_s81sl_leaf__t67 | 3_3_place_gp | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-1442383 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.4 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_3_place_gp | 1.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-114111-2255 | 114111 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-3116622-5258 | 3116622 | lec | 2.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-3805035-14127 | 3805035 | build_s81_srx0_m0_hc | 4.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-3805041-21312 | 3805041 | build_s81_srx0_m0_hc | 4.1 |  | PAUSED: Docker reports the container paused |  |
| intel2 | ppr-klegacy-dsdv_eng_rr_h0_rfpr-3042919-209302 | ppr-klegacy-dsdv_eng_rr_h0_rfpr-3042919 | signoff | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 13.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | s81-eng-e-source-2454992 | s81-eng-e-source | 1_2_yosys | 1.2 |  | PAUSED: Docker reports the container paused |  |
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

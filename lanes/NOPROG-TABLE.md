# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-10 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'GRT-LABEL': 1, 'YOUNG': 120, 'NO-DATA': 16, 'KEEP': 59, 'PROGRESS': 3, 'PAUSED': 91}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 11.2 | overflow best 0.2497 last 0.3371 rows 3560 | before-window best 0.2497, window best 0.312 | NO-PROGRESS: overflow best 0.312 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc8 | physloop-cong-ctl-3721892 | physloop-cong-ctl | 5_1_grt | 2.9 | grt rounds 2 overflow 5:12108 -> 10:6926 | GRT-LABEL: DESIGN-FAIL: overflow 6926 at round 10 > 1000 |  |
| epyc10 | acl-3601858 | acl | s2close.queue | 2.7 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-cbn_q00__cl622f65d2-973878 | cbn_q00 | 5_2_route | 3.7 | last meaningful line 0.2 h ago (363/364 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-hd_lep0N-2809751 | hd_lep0N | 5_2_route | 5.1 | drt_violations best 84747 last 84747 rows 1 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t17-1911087 | ot_s81sl_leaf__t17 | 5_2_route | 2.2 | last meaningful line 0.2 h ago (310/311 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-3653095 | ot_s81sl_leaf__t24 | 5_2_route | 2.7 | drt_violations best 30605 last 30605 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2110352 | ot_s81sl_leaf__t44 | 5_2_route | 2.2 | last meaningful line 0.2 h ago (305/306 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t65-3040645 | ot_s81sl_leaf__t65 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (308/309 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t68-2073335 | ot_s81sl_leaf__t68 | 5_2_route | 3.0 | drt_violations best 29087 last 29087 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3219828 | ot_s81sl_leaf__t71 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (313/314 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3998761 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2576517-26941 | 2576517 | p | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2651338-2915 | 2651338 | p | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q01__clab6e67f2-2685539 | s2eco-dp_cbn_q01 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_serdes__t1__clfe1f0815-1076498 | s2eco-dp_serdes__t1 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1184532_ff_42767 | so_1184532_ff_42767 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | so_1184532_tt_42767 | so_1184532_tt_42767 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3466552 | svc_hi_dsdv_svc_rs__t6_rs | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (10255/10255 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-189176 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 4.3 | last meaningful line 1.7 h ago (147/147 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-2670277-9444 | 2670277 | eco4 | 1.8 | last meaningful line 0.2 h ago (291/291 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t32_2 | tiles_qc8r_tiles_t32_2 | drt | 0.3 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t33_22 | tiles_qc8r_tiles_t33_22 | drt | 0.2 | last meaningful line 0.0 h ago (253/253 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t33_3 | tiles_qc8r_tiles_t33_3 | drt | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t34_19 | tiles_qc8r_tiles_t34_19 | drt | 0.9 | last meaningful line 0.1 h ago (634/634 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t35_34 | tiles_qc8r_tiles_t35_34 | drt | 0.1 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t36_19 | tiles_qc8r_tiles_t36_19 | drt | 0.5 | last meaningful line 0.0 h ago (390/390 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t36_6 | tiles_qc8r_tiles_t36_6 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t37_21 | tiles_qc8r_tiles_t37_21 | drt | 1.1 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t3_16 | tiles_qc8r_tiles_t3_16 | drt | 0.2 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t3_4 | tiles_qc8r_tiles_t3_4 | drt | 0.1 | last meaningful line 0.0 h ago (251/251 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t40_9 | tiles_qc8r_tiles_t40_9 | drt | 0.1 | last meaningful line 0.0 h ago (261/261 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t41_20 | tiles_qc8r_tiles_t41_20 | drt | 0.5 | last meaningful line 0.0 h ago (384/384 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t41_41 | tiles_qc8r_tiles_t41_41 | drt | 0.1 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t48_42 | tiles_qc8r_tiles_t48_42 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t49_24 | tiles_qc8r_tiles_t49_24 | drt | 0.3 | last meaningful line 0.0 h ago (388/388 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t4_21 | tiles_qc8r_tiles_t4_21 | drt | 0.4 | last meaningful line 0.0 h ago (504/504 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t50_31 | tiles_qc8r_tiles_t50_31 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t5_9 | tiles_qc8r_tiles_t5_9 | drt | 0.2 | last meaningful line 0.0 h ago (546/546 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_qc8r_tiles_t8_21 | tiles_qc8r_tiles_t8_21 | drt | 1.0 | last meaningful line 0.0 h ago (645/645 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_sc_v1__cl63e5a7a2-2344235 | s2eco-dp_slw_sc_v1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_t17_19 | tiles_qc8r_tiles_t17_19 | drt | 0.2 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t21_21 | tiles_qc8r_tiles_t21_21 | drt | 1.0 | last meaningful line 0.0 h ago (640/640 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t31_23 | tiles_qc8r_tiles_t31_23 | drt | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t31_29 | tiles_qc8r_tiles_t31_29 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t31_8 | tiles_qc8r_tiles_t31_8 | drt | 0.1 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_1 | tiles_qc8r_tiles_t32_1 | drt | 0.2 | last meaningful line 0.0 h ago (383/383 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t32_36 | tiles_qc8r_tiles_t32_36 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_10 | tiles_qc8r_tiles_t33_10 | drt | 0.1 | last meaningful line 0.0 h ago (311/311 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_2 | tiles_qc8r_tiles_t33_2 | drt | 0.2 | last meaningful line 0.0 h ago (315/315 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_20 | tiles_qc8r_tiles_t33_20 | drt | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_21 | tiles_qc8r_tiles_t33_21 | drt | 0.2 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_31 | tiles_qc8r_tiles_t33_31 | drt | 0.0 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_35 | tiles_qc8r_tiles_t33_35 | drt | 0.1 | last meaningful line 0.0 h ago (264/264 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_37 | tiles_qc8r_tiles_t33_37 | drt | 0.1 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_38 | tiles_qc8r_tiles_t33_38 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_5 | tiles_qc8r_tiles_t33_5 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t33_7 | tiles_qc8r_tiles_t33_7 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t36_22 | tiles_qc8r_tiles_t36_22 | drt | 1.1 | last meaningful line 0.0 h ago (899/899 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t37_22 | tiles_qc8r_tiles_t37_22 | drt | 0.3 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t41_22 | tiles_qc8r_tiles_t41_22 | drt | 0.3 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t47_7 | tiles_qc8r_tiles_t47_7 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t48_3 | tiles_qc8r_tiles_t48_3 | drt | 0.2 | last meaningful line 0.0 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_21 | tiles_qc8r_tiles_t50_21 | drt | 0.6 | last meaningful line 0.0 h ago (642/642 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t50_29 | tiles_qc8r_tiles_t50_29 | drt | 0.2 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t5_22 | tiles_qc8r_tiles_t5_22 | drt | 0.1 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t5_33 | tiles_qc8r_tiles_t5_33 | drt | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t7_0 | tiles_qc8r_tiles_t7_0 | drt | 0.6 | last meaningful line 0.0 h ago (753/753 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_t7_32 | tiles_qc8r_tiles_t7_32 | drt | 0.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1640509 | sle_ctl | 5_2_route | 11.1 | drt_violations best 226104 last 226104 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | hungry_rosalind | hungry_rosalind | s2close.queue | 1.7 | last meaningful line 0.5 h ago (61/61 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-2098542-15740 | 2098542 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-437478-25871 | 437478 | s2close.queue | 1.2 | last meaningful line 0.5 h ago (23/23 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | otc-49727-29340 | 49727 | s2close.queue | 1.3 | last meaningful line 0.5 h ago (23/23 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-52722-15990 | 52722 | s2close.queue | 1.3 | last meaningful line 0.8 h ago (24/24 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-691280-24197 | 691280 | s2close.queue | 1.2 | last meaningful line 0.8 h ago (22/22 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | so_192866_ff_99830 | so_192866_ff_99830 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | so_192866_tt_99830 | so_192866_tt_99830 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | tiles_qc8r_tiles_t13_21 | tiles_qc8r_tiles_t13_21 | drt | 0.9 | last meaningful line 0.0 h ago (576/576 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t31_17 | tiles_qc8r_tiles_t31_17 | drt | 0.1 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t31_22 | tiles_qc8r_tiles_t31_22 | drt | 0.1 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t31_6 | tiles_qc8r_tiles_t31_6 | drt | 0.3 | last meaningful line 0.0 h ago (633/633 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t32_24 | tiles_qc8r_tiles_t32_24 | drt | 0.0 | last meaningful line 0.0 h ago (239/239 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t32_4 | tiles_qc8r_tiles_t32_4 | drt | 0.2 | last meaningful line 0.0 h ago (322/322 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t32_42 | tiles_qc8r_tiles_t32_42 | drt | 0.0 | last meaningful line 0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t33_12 | tiles_qc8r_tiles_t33_12 | drt | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t33_29 | tiles_qc8r_tiles_t33_29 | drt | 0.0 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t33_4 | tiles_qc8r_tiles_t33_4 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cl622f65d2-415838 | cbn_q00 | 5_2_route | 3.8 | drt_violations best 58478 last 58478 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v7-12919 | kv3_hgi_v7 | 5_1_grt | 0.8 | last meaningful line 0.1 h ago (403/407 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-1213250 | kv3_pv_v12e | 5_2_route | 2.4 | last meaningful line 0.2 h ago (386/387 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-2928068 | ot_s81sl_leaf__t11 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-1193768 | ot_s81sl_leaf__t17 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (321/325 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-1400371 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 4.2 | last meaningful line 0.1 h ago (1490/1491 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (62/62 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | physloop-cong-rep-3722234 | physloop-cong-rep | 3_4_place_resized | 2.9 | last meaningful line 0.1 h ago (689/689 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbn_q00__cld7bf7197-1890062 | s2eco-dp_cbn_q00 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-2266291 | s2eco-dp_ot_s81sl_leaf__t11 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (81/81 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_slw_fe_v1__clfe325744__cl08d14f0d-1806980 | s2eco-dp_slw_fe_v1 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-hd_lep0N_w-3720432 | hd_lep0N_w | 5_2_route | 0.9 | last meaningful line 0.0 h ago (258/259 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t21-2640606 | ot_s81sl_leaf__t21 | 5_1_grt | 1.3 | last meaningful line 0.9 h ago (321/1342 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-2359265 | ot_s81sl_leaf__t24 | 5_2_route | 3.5 | last meaningful line 0.3 h ago (309/310 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-662339 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.5 | overflow best 0.2983 last 0.6135 rows 128 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3500407 | ot_s81sl_leaf__t37 | 5_2_route | 7.8 | drt_violations best 5879 last 5879 rows 3 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-52246 | ot_s81sl_leaf__t39 | 5_2_route | 3.0 | last meaningful line 0.7 h ago (304/305 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t53__cl958451dd-416048 | ot_s81sl_leaf__t53 | 5_2_route | 2.8 | last meaningful line 0.3 h ago (305/306 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-2801387 | ot_s81sl_leaf__t57 | 5_2_route | 5.2 | drt_violations best 38618 last 38618 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t59-2446291 | ot_s81sl_leaf__t59 | 5_2_route | 3.5 | drt_violations best 28560 last 28560 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-2756140 | ot_s81sl_leaf__t6 | 5_1_grt | 1.3 | last meaningful line 0.2 h ago (324/1333 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-714051 | ot_s81sl_leaf__t74 | 5_2_route | 2.6 | last meaningful line 0.1 h ago (303/304 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2810435-24361 | 2810435 | s2close.queue | 1.3 | last meaningful line 0.5 h ago (24/24 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2811534-18006 | 2811534 | s2close.queue | 1.3 | last meaningful line 0.5 h ago (24/24 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2813367-7581 | 2813367 | s2close.queue | 1.3 | last meaningful line 0.5 h ago (25/25 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2813462-6450 | 2813462 | s2close.queue | 1.3 | last meaningful line 0.7 h ago (24/24 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | so_583348_ff_97676 | so_583348_ff_97676 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_583348_tt_97676 | so_583348_tt_97676 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | tiles_qc8r_tiles_t13_22 | tiles_qc8r_tiles_t13_22 | drt | 1.2 | last meaningful line 0.0 h ago (1020/1020 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t31_34 | tiles_qc8r_tiles_t31_34 | drt | 0.1 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t31_38 | tiles_qc8r_tiles_t31_38 | drt | 0.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t31_40 | tiles_qc8r_tiles_t31_40 | drt | 0.0 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t32_10 | tiles_qc8r_tiles_t32_10 | drt | 0.2 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t32_19 | tiles_qc8r_tiles_t32_19 | drt | 0.0 | last meaningful line 0.0 h ago (242/242 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t32_22 | tiles_qc8r_tiles_t32_22 | drt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t32_3 | tiles_qc8r_tiles_t32_3 | drt | 0.2 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t32_41 | tiles_qc8r_tiles_t32_41 | drt | 0.2 | last meaningful line 0.0 h ago (543/543 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t33_30 | tiles_qc8r_tiles_t33_30 | drt | 0.1 | last meaningful line 0.0 h ago (257/257 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-1877351 | serdes__t3 | serdes_final_bind | 16.3 | last meaningful line 0.8 h ago (10/10 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-2677351-32294 | 2677351 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (3/3 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | otc-3259143-11574 | 3259143 | s2close.queue | 2.5 | last meaningful line 2.5 h ago (18/18 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_serdes__t16-504532 | s2eco-dp_serdes__t16 | - | 1.3 |  | NO-DATA: no log found |  |
| intel2 | so_1572505_pg_734 | so_1572505_pg_734 | pg_check | 3.0 | last meaningful line 1.6 h ago (37/37 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | so_4085190_short_53d4cf2469 | so_4085190_short_53d4cf2469 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | so_529290_short_28407f022d | so_529290_short_28407f022d | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | so_2216448_pg_5487 | so_2216448_pg_5487 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2219711_pg_85842 | so_2219711_pg_85842 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2243447_pg_87825 | so_2243447_pg_87825 | - | 0.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | so_2300525_short_54ca50a025 | so_2300525_short_54ca50a025 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3740749 | col_h9_r0_p1__t1 | 3_5_place_dp | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-2213937 | col_h9_r1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-2275244 | col_h9_r1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1142193-16829 | 1142193 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1191657-25171 | 1191657 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2152047-30161 | 2152047 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-430274-3348 | 430274 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-431233-25351 | 431233 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-804530-30658 | 804530 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_3307960_pg_73514 | so_3307960_pg_73514 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-733321 | col_h9_r1__t1 | generate_abstract | 15.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-745711 | col_h9_r1__t1 | 5_2_route | 15.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-1348918 | col_h9_r1__t1 | 5_2_route | 14.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-1431234 | col_h9_r1__t1 | abstract_exact | 14.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49636389-1978212 | col_h9_r1__t1 | 5_2_route | 14.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-2345762-10547 | 2345762 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3695246_short_13d9303283 | so_3695246_short_13d9303283 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_3840359_short_da759d5ef3 | so_3840359_short_da759d5ef3 | generate_abstract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-341505-26169 | 341505 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-836801-20793 | 836801 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2880277-13870 | 2880277 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2918268-11084 | 2918268 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2709888_pg_3547 | so_2709888_pg_3547 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_2933806_short_23b88411f1 | so_2933806_short_23b88411f1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3709622-5115 | 3709622 | - | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_483683_short_cbdcf3cf03 | so_483683_short_cbdcf3cf03 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_525331_short_199d17ced6 | so_525331_short_199d17ced6 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc14 | dpkit-slw_st_a_v2__cl9f076a5c-71681 | slw_st_a_v2 | 5_2_route | 16.2 | drt_violations best 51127 last 51127 rows 1 | before-window best 51127, window best 51127 | PROGRESS: drt_violations: active iteration at 10457 < best completed total 51127 (in-itera |  |
| epyc7 | dpkit-bk_sel__t2-500730 | bk_sel__t2 | 5_2_route | 14.0 | drt_violations best 551 last 925 rows 20 | before-window best 1164, window best 551 | PROGRESS: drt_violations improved 52.7 % in window |  |
| epyc8 | dpkit-kv3_hgi_v6-2187679 | kv3_hgi_v6 | 5_1_grt | 1.2 | grt_overflow best 0 last 13 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | colcredit_merge | colcredit_merge | - | 5.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t60-232145 | ot_s81sl_leaf__t60 | 3_3_place_gp | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-3965450 | ot_s81sl_leaf__t8 | 4_1_cts | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013184 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 5.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2013455 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 5.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_cbn_q01__cldd6ea846-3930398 | s2eco-dp_cbn_q01 | s2close.queue | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-2854064 | s2eco-dp_sle_st_a_v2 | s2close.queue | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-col_h9_r0_p6__t1__pv082a7609-3480523 | col_h9_r0_p6__t1 | 4_1_cts | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cld9ff4c40-1898225 | cbn_q01 | 5_2_route | 14.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1065743-16899 | 1065743 | s2close.queue | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1496456-10934 | 1496456 | s2close.queue | 6.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1772475-20239 | 1772475 | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1784123-756 | 1784123 | - | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1800696-32397 | 1800696 | - | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2082677-31496 | 2082677 | s2close.queue | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2988183-25676 | 2988183 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2988568-20695 | 2988568 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2989003-221 | 2989003 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2989293-31459 | 2989293 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2989558-950 | 2989558 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2990052-19332 | 2990052 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2990469-25255 | 2990469 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2990721-29913 | 2990721 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2991147-13630 | 2991147 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3004801-5342 | 3004801 | pv86_parent_only_29 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3077069-6638 | 3077069 | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3908676-29028 | 3908676 | s2close.queue | 7.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_ctl-988109 | s2eco-dp_hd_ctl | - | 5.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_host_e-4135107 | s2eco-dp_hd_host_e | - | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_hd_lep0N_w-670216 | s2eco-dp_hd_lep0N_w | - | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_sc_v3-575200 | s2eco-dp_slw_sc_v3 | - | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 43.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 43.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2169211-17531 | 2169211 | s2close.queue | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | placekv-kv3_hub_Wi_b-egrt-1473478 | placekv-kv3_hub_Wi_b-egrt | grt | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | placekv-spreadB-place | placekv-spreadB-place | 3_4_place_resized | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t42-3347709 | s2eco-dp_ot_s81sl_leaf__t42 | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3339246 | s2eco-dp_ot_s81sl_leaf__t51 | - | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-591678 | s2eco-dp_ot_s81sl_leaf__t58 | - | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2632013 | s2eco-dp_ot_s81sl_leaf__t60 | - | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-2757984 | s2eco-dp_ot_s81sl_leaf__t60 | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3716488 | ot_s81sl_leaf__t10 | 3_1_place_gp_skip_io | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-746223 | ot_s81sl_leaf__t10 | 5_2_route | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3688176 | ot_s81sl_leaf__t13 | 3_3_place_gp | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-3465836 | ot_s81sl_leaf__t14 | 5_2_route | 7.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t16-2432960 | ot_s81sl_leaf__t16 | 3_3_place_gp | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl2456157b-3942680 | ot_s81sl_leaf__t24 | 3_1_place_gp_skip_io | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t28-2448368 | ot_s81sl_leaf__t28 | 3_3_place_gp | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t31-2578958 | ot_s81sl_leaf__t31 | 3_3_place_gp | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-400442 | ot_s81sl_leaf__t32 | 3_1_place_gp_skip_io | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t34-3842987 | ot_s81sl_leaf__t34 | 3_3_place_gp | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t35-3858538 | ot_s81sl_leaf__t35 | 3_3_place_gp | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t39-3700878 | ot_s81sl_leaf__t39 | 3_3_place_gp | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-260774 | ot_s81sl_leaf__t43 | 5_2_route | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-56709 | ot_s81sl_leaf__t43 | 5_1_grt | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t45-3707653 | ot_s81sl_leaf__t45 | 3_3_place_gp | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t47-3332209 | ot_s81sl_leaf__t47 | 3_3_place_gp | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t54__cl706d9749-2584247 | ot_s81sl_leaf__t54 | 3_3_place_gp | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-786794 | ot_s81sl_leaf__t56 | 5_2_route | 6.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t57-140141 | ot_s81sl_leaf__t57 | 5_2_route | 7.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-3988097 | ot_s81sl_leaf__t75 | 3_1_place_gp_skip_io | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1814310-14376 | 1814310 | - | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-1832979-26166 | 1832979 | - | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2101527-4356 | 2101527 | - | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2103869-15322 | 2103869 | - | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3692748-4466 | 3692748 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3692879-18644 | 3692879 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693241-6908 | 3693241 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693309-9220 | 3693309 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693484-20203 | 3693484 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3693688-30300 | 3693688 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694064-19995 | 3694064 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3694382-4342 | 3694382 | pv387_merged_31 | 0.9 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 20.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 16.0 |  | PAUSED: Docker reports the container paused |  |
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

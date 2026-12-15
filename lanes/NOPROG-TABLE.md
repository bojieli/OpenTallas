# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 18:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 3, 'YOUNG': 40, 'NO-DATA': 13, 'KEEP': 7, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 15.7 | overflow best 0.218 last 0.3852 rows 1731 | before-window best 0.218, window best 0.2975 | NO-PROGRESS: overflow best 0.2975 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 28.3 | last meaningful line 20.6 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 19.7 | last meaningful line 19.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 17.3 | last meaningful line 17.3 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 19.6 | last meaningful line 19.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 24.8 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 114.2 | last meaningful line 21.4 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3821111 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 0.3 | grt rounds 2 overflow 5:61519 -> 10:40969 | GRT-LABEL: DESIGN-FAIL: overflow 40969 at round 10 > 1000 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3882966 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:55659 -> 10:48401 | GRT-LABEL: DESIGN-FAIL: overflow 48401 at round 10 > 1000 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-199692 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 0.2 | grt rounds 2 overflow 5:46959 -> 10:39413 | GRT-LABEL: DESIGN-FAIL: overflow 39413 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3185339 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2845175 | dsdv_slice_c1x_C__t4 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2973081 | dsdv_slice_c1x_C__t5 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3068250 | dsdv_slice_lepe_nh_mus_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2933898 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (2448/2462 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2482261 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.5205 last 0.5205 rows 37 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.2169 last 0.2278 rows 47 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2852456 | svc_lo_dsdv_svc_rs_w__t1 | 2_1_floorplan | 0.3 | repair_Viol best 4036 last 4036 rows 18 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | kvpc-r8b421-shortscan | kvpc-r8b421-shortscan | shortscan_patched | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | s81colmerge_armk_merge | s81colmerge_armk_merge | route | 0.5 | last meaningful line 0.1 h ago (91/92 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_3086331_short_ef6686a922 | so_3086331_short_ef6686a922 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-3927201 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_C__t1-3916626 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.2 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t3-2955229 | reseat1_rs__t3 | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (486/486 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t6-3641223 | reseat1_rs__t6 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.853 last 0.853 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-4041139 | sle_ctl | 5_2_route | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3140912 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (44/44 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3839720 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-4036435-864 | 4036435 | apply | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-2954573 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | modest_hermann | modest_hermann | stats_before | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 2_1_floorplan | 0.5 | repair_Viol best 4032 last 4032 rows 946 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-364425 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-709784 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3826364 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4021227 | dsdv_slice_lepw_mus_C__t1 | reg_fanout | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | abstract_exact | 20.8 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2785595 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.1 | last meaningful line 0.3 h ago (81/81 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-504147 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.933 last 0.9385 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 0.4 | last meaningful line 0.3 h ago (114/114 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-2902416 | s2eco-dp_kv3_pc | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_202477_short_0edaee371a | so_202477_short_0edaee371a | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_3407840_pg_99450 | so_3407840_pg_99450 | pg_check | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 19.7 |  | NO-DATA: no log found |  |
| epyc8 | ot-rb-3189486-0-digest | ot-rb-3189486-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2816907-26805 | 2816907 | s2close.queue | 1.1 | last meaningful line 1.0 h ago (64/64 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-2816369 | s2eco-dp_kv3_pv_v12 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2685041 | s2eco-dp_kv3_pv_v4 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-1157871 | kv3_pc | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (102/102 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | ot-rb-2036291-1-seed.drc | ot-rb-2036291-1-seed.drc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2257183-6002 | 2257183 | s2close.queue | 3.1 | last meaningful line 3.0 h ago (29/29 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-534647 | s2eco-dp_kv3_pc_v3 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2237903 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-1884093 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2452969 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 4.8 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__clb8d86cd5__pv8d57997d-710877 | s2eco-col_h9_r2__t1 | - | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 35.4 | grt_hold_TNS best 455066 last 455066 rows 119 | before-window best 653140, window best 455066 | PROGRESS: grt_hold_TNS improved 30.3 % in window |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | abstract_exact | 9.0 | last meaningful line 0.2 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 46.1 | grt_hold_TNS best 1319.5 last 1319.5 rows 99 | before-window best 34422.9, window best 1319.5 | PROGRESS: grt_hold_TNS improved 96.2 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 46.1 | grt_hold_TNS best 264371 last 264371 rows 86 | before-window best 339824, window best 264371 | PROGRESS: grt_hold_TNS improved 22.2 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 43.7 | grt_hold_TNS best 504563 last 504563 rows 59 | before-window best 593104, window best 504563 | PROGRESS: grt_hold_TNS improved 14.9 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

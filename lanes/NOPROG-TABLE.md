# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 19:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 9, 'GRT-LABEL': 3, 'YOUNG': 43, 'NO-DATA': 25, 'KEEP': 9, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 16.2 | overflow best 0.218 last 0.438 rows 1782 | before-window best 0.218, window best 0.2975 | NO-PROGRESS: overflow best 0.2975 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 35.9 | repair_TNS best 441993 last 441993 rows 2 | before-window best 442684, window best 441993 | NO-PROGRESS: repair_TNS best 441993 vs 442684 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LANE decides; never |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 28.8 | last meaningful line 20.6 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 20.2 | last meaningful line 20.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 17.8 | last meaningful line 17.8 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 17.8 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 20.1 | last meaningful line 20.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 25.3 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 114.7 | last meaningful line 21.4 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3821111 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 0.8 | grt rounds 2 overflow 5:61519 -> 10:40969 | GRT-LABEL: DESIGN-FAIL: overflow 40969 at round 10 > 1000 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3882966 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 0.7 | grt rounds 2 overflow 5:55659 -> 10:48401 | GRT-LABEL: DESIGN-FAIL: overflow 48401 at round 10 > 1000 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-199692 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 0.7 | grt rounds 2 overflow 5:46959 -> 10:39413 | GRT-LABEL: DESIGN-FAIL: overflow 39413 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-3185339 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 0.6 | last meaningful line 0.2 h ago (137/137 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t4-2845175 | dsdv_slice_c1x_C__t4 | selrange | 0.8 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2973081 | dsdv_slice_c1x_C__t5 | selrange | 0.7 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3068250 | dsdv_slice_lepe_nh_mus_C__t1 | selrange | 0.7 |  | NO-DATA: empty log |  |
| epyc10 | dpkit-kv3_hub_Wi-3722216 | kv3_hub_Wi | 2_1_floorplan | 0.1 | repair_Viol best 2755 last 2755 rows 623 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_hub_Wo-3455049 | kv3_hub_Wo | 5_2_route | 0.4 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2933898 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 0.8 | last meaningful line 0.5 h ago (2463/3467 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2482261 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 1.1 | last meaningful line 0.5 h ago (71/71 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 0.7 | overflow best 0.6352 last 0.6352 rows 28 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 0.8 | overflow best 0.657 last 0.657 rows 27 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2852456 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.9688 last 0.9688 rows 4 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | otc-3684506-28621 | 3684506 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | s81colmerge_armk_merge | s81colmerge_armk_merge | route | 1.0 | last meaningful line 0.1 h ago (105/106 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | so_3618540_ff_87239 | so_3618540_ff_87239 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | so_3618540_tt_87239 | so_3618540_tt_87239 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-3927201 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 0.7 | last meaningful line 0.2 h ago (131/131 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mu_C__t1-3916626 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 0.7 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t3-2955229 | reseat1_rs__t3 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t6-3641223 | reseat1_rs__t6 | 3_3_place_gp | 1.0 | overflow best 0.5933 last 0.5958 rows 26 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-4041139 | sle_ctl | 5_2_route | 0.5 | last meaningful line 0.2 h ago (377/378 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3140912 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 1.6 | last meaningful line 0.2 h ago (84/84 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-3839720 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 0.8 | overflow best 0.317 last 0.3928 rows 52 | YOUNG: stage 0.5 h < 1 h |  |
| epyc13 | otc-318734-31642 | 318734 | winroute | 0.0 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-2954573 | dsdv_slice_c1x_C__t10 | selrange | 0.5 |  | NO-DATA: empty log |  |
| epyc14 | modest_hermann | modest_hermann | stats_before | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_3120859_ff_37156 | so_3120859_ff_37156 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_3120859_tt_37156 | so_3120859_tt_37156 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 3_1_place_gp_skip_io | 1.0 | overflow best 0.996 last 0.996 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-364425 | dsdv_slice_c1x_C__t6 | sdc_lint | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-709784 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3826364 | dsdv_slice_kv512_C__t1 | 3_3_place_gp | 0.9 | overflow best 0.6787 last 0.7423 rows 46 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mus_C__t1-4021227 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.9 | overflow best 0.6543 last 0.6543 rows 24 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | abstract_exact | 21.3 | last meaningful line 1.4 h ago (9/9 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2785595 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 1.6 | last meaningful line 0.8 h ago (81/81 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-504147 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 0.6 | overflow best 0.8343 last 0.8343 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 0.9 | last meaningful line 0.7 h ago (115/115 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-1337454-28579 | 1337454 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-2902416 | s2eco-dp_kv3_pc | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | so_1787703_short_28c0e445c4 | so_1787703_short_28c0e445c4 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_3407840_short_ab247c0548 | so_3407840_short_ab247c0548 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 20.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-4065256 | dsdv_slice_c1x_C__t9 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.2 h ago (133/133 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-4060043 | kv3_pv_v5e | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (357/359 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-4056980 | kv3_pv_v6ne | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (362/364 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2816907-26805 | 2816907 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (64/64 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-2816369 | s2eco-dp_kv3_pv_v12 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2685041 | s2eco-dp_kv3_pv_v4 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | so_100846_ff_62467 | so_100846_ff_62467 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_100846_tt_62467 | so_100846_tt_62467 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-1157871 | kv3_pc | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | ot-rb-3210951-0-digest | ot-rb-3210951-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2257183-6002 | 2257183 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (29/29 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_kv3_pc_v3-534647 | s2eco-dp_kv3_pc_v3 | - | 1.6 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-1884093 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 0.9 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2452969 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 0.5 | last meaningful line 0.0 h ago (136/136 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2678893 | ot_s81sl_leaf__t75 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (308/322 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2633665 | serdes__t3 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (312/326 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-2649927-9426 | 2649927 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 5.3 |  | NO-DATA: no log found |  |
| intel2 | so_2885946_ff_95444 | so_2885946_ff_95444 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_2885946_tt_95444 | so_2885946_tt_95444 | - | 0.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3898779-16568 | 3898779 | core_dsfd_node_NNfd | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | interesting_einstein | interesting_einstein | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__clb8d86cd5__pv8d57997d-710877 | s2eco-col_h9_r2__t1 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | abstract_exact | 9.5 | last meaningful line 0.6 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 46.6 | grt_hold_TNS best 514.565 last 514.565 rows 100 | before-window best 29566.8, window best 514.565 | PROGRESS: grt_hold_TNS improved 98.3 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 46.6 | grt_hold_TNS best 260536 last 260536 rows 86 | before-window best 339824, window best 260536 | PROGRESS: grt_hold_TNS improved 23.3 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 44.2 | grt_hold_TNS best 499618 last 499618 rows 60 | before-window best 581388, window best 499618 | PROGRESS: grt_hold_TNS improved 14.1 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |

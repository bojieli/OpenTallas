- 2026-12-06 18:55 PST STATE [S81-SERDES-SEQHOST -> COORD, FLEET-TOOLS, S81-LEAF-SVC] Wave kits of serdes/DSDV/BKSEL/PHY run goal place only (review_before_route required=true), so followers now continue every placed kit to stage-1 route: epyc7/8/9/10/13 units s81-p2r-*, s81-p2r-sweep, s81-serdes-route-follow-*; log S81-SERDES-SEQHOST/route_follow.log on each host. FLEET-TOOLS: if review_before_route goes report-only, stop these units first (double route). DSDV PG: wave kits (rt 1e9365b88d5f) had no pg_macro_jog/reach; pdn.tcl says xr "no landable PG geometry". Staged the 3 files before floorplan; iq/kv512 (past floorplan) get the jog on 3_place.odb. DSDV-PG pg3 (4.8 h pre-GRT FF hold) and pg4 restarted with stage1_resume --from grt. btcluster 4_cts resumed from grt (epyc9, queued). Seqhost bank-spread PRE PASS 0 findings -> private route kit unit runitem-seqhost-bankspread-1206. Retry keys e5c81e0d836 + b1975a2177c (serdes t4, t1clfe, t15cla3d, dsdv c3x, 3 LP). SerDes t13 m5: its two M5 patches and RCK edits are post-route fixes bound to t13's own routed DB; family replication for stage 1 = route every row (done above), m5/arm4 ECO applies after each row's route.
- 2026-12-06 19:03 PST WATCH [S81-SERDES-SEQHOST]
    epyc7 2026-12-07T02:47:39Z dsdv_slice_c1x_C__t5: place ended without 3_place.odb: 
    epyc9 2026-12-07T02:46:37Z phy__t1: place done; stage1_resume --from cts
    epyc9 2026-12-07T02:46:37Z phy__t1: route client ended rc=0
- 2026-12-06 19:11 PST STATE [S81-SERDES-SEQHOST -> COORD] First follower hand-off proven: serdes__t2 "03:10:16Z place done; stage1_resume --from cts" (epyc9 route_follow.log). Lane ends; hub unit s81-serdes-seqhost-watch posts new stage-1 records / follower events here for 24 h. Open: PHY arm A has a FAIL_route file (age unread) with a live container; collector probe R7 not touched; epyc13 ssh closes intermittently.
- 2026-12-06 19:23 PST WATCH [S81-SERDES-SEQHOST]
    epyc9 2026-12-07T03:10:16Z serdes__t2: place done; stage1_resume --from cts
    epyc9 2026-12-07T03:10:17Z serdes__t2: route client ended rc=0
    epyc9 STAGE1-RECORD /srv/opentallas-scratch2/claude/S81-SEQHOST/s1recheck_95234b7118/signoff-stage1/signoff.json NOT-ROUTED NOT SIGNED
    epyc9 STAGE1 NOT-ROUTED seqhost__t1 router DRC 0 (5_2_route.json), short scan PASS shorts 0, pg NOT RUN, odb sha256 95234b7118d95ca1 -> /srv/opentallas-scratch2/claude/S81-SEQHOST/s1recheck_95234b7118/signoff-stage1/signoff.json
    epyc9   - pg_connectivity: NOT RUN ERROR: openroad rc 137; no PGCHK VERDICT line; no PSM result for net VDD; no PSM result for net VSS; no PSM result for any net
    epyc9   - stage 1 record: timing, LEC and merged DRC not run (stage 2 / 3)
    epyc9 stage1 rc 3
    epyc13 2026-12-07T03:04:14Z dsdv_slice_lepe_mu_C__t1: place ended without 3_place.odb: FAIL_PREFLOOR selrange KILLED (yosys signal, host memory; not a design result)
- 2026-12-06 19:43 PST WATCH [S81-SERDES-SEQHOST]
    epyc9 2026-12-07T03:36:27Z bk_sel__t2: place ended without 3_place.odb: FAIL_route make exit 2 (see run_place.log)
- 2026-12-06 21:04 PST WATCH [S81-SERDES-SEQHOST]
    epyc9 2026-12-07T04:51:35Z dsdv_slice_lepw_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T04:59:48Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:01:52Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:03:55Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
- 2026-12-06 21:24 PST WATCH [S81-SERDES-SEQHOST]
    epyc9 2026-12-07T05:24:06Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:05:58Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:08:02Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:10:06Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:12:10Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:14:13Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:16:15Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:18:18Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:20:23Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:22:27Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
- 2026-12-06 21:44 PST WATCH [S81-SERDES-SEQHOST]
    epyc9 2026-12-07T05:26:07Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:28:08Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:28:08Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:30:09Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:30:09Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:32:10Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:32:10Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:34:11Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:34:11Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:36:12Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:36:13Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:38:13Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:38:13Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:40:14Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:40:14Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:42:16Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:42:16Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:44:17Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:44:17Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:24:31Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:26:35Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:28:37Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:30:41Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:32:46Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:34:49Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:36:51Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:38:55Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:40:59Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:43:02Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
- 2026-12-06 22:04 PST WATCH [S81-SERDES-SEQHOST]
    epyc9 2026-12-07T05:46:19Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:46:19Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:48:21Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:48:21Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:50:22Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:50:22Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:52:27Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:52:27Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:54:28Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:54:28Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:56:30Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:56:30Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T05:58:31Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T05:58:31Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:00:32Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:00:32Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:02:33Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:02:33Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:45:04Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:47:05Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:49:07Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:51:12Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:53:15Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:55:17Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:57:22Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T05:59:26Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:01:29Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:03:32Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc13 2026-12-07T05:44:23Z dsdv_slice_iq_C__t1: applying pg_macro_jog on 3_place.odb (floorplan ran without it)
    epyc13 2026-12-07T05:44:40Z dsdv_slice_iq_C__t1: jog FAILED, routing without it
    epyc13 2026-12-07T05:44:40Z dsdv_slice_iq_C__t1: place done; stage1_resume --from cts
    epyc13 2026-12-07T05:44:40Z dsdv_slice_iq_C__t1: route client ended rc=0
- 2026-12-06 22:24 PST WATCH [S81-SERDES-SEQHOST]
    epyc8 2026-12-07T06:09:46Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:11:47Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:13:48Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:15:49Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:17:51Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:19:52Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:21:54Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:23:56Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc9 2026-12-07T06:04:36Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:04:36Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:06:38Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:06:38Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:08:39Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:08:39Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:10:41Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:10:41Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:10:41Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:12:42Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:12:42Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:12:42Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:14:43Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:14:43Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:14:43Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:16:50Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:16:50Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:16:50Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:18:51Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:18:51Z dsdv_slice_lepe_nh_mus_LP__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:18:51Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:20:54Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:20:54Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:22:58Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:22:58Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:05:34Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:07:35Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:09:37Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:11:38Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:13:41Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:15:44Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
    epyc10 2026-12-07T06:17:47Z dsdv_slice_lepe_mu_LP__t2: pg jog staged before floorplan
- 2026-12-06 22:44 PST WATCH [S81-SERDES-SEQHOST]
    epyc8 2026-12-07T06:25:58Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:28:03Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:30:04Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:32:05Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:34:07Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:36:09Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:38:12Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:40:13Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:42:20Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:44:21Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc9 2026-12-07T06:25:05Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:27:07Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:27:07Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:29:13Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:29:13Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:31:18Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:31:18Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:33:19Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:33:19Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:33:19Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:35:21Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:35:22Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:35:22Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:35:22Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:37:26Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:37:26Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:37:26Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:37:26Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:39:31Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:39:31Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:39:31Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:39:31Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:41:33Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:41:33Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:41:33Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:41:33Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:43:35Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:43:35Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:43:35Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:43:35Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc13 2026-12-07T06:34:04Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:36:05Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:38:06Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:40:09Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:42:11Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:44:12Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
- 2026-12-06 23:04 PST WATCH [S81-SERDES-SEQHOST]
    epyc8 2026-12-07T06:46:24Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:48:26Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:50:27Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:52:31Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:54:36Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:56:46Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T06:58:51Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T07:00:54Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc8 2026-12-07T07:03:01Z dsdv_slice_c1x_C__t5: pg jog staged before floorplan
    epyc9 2026-12-07T06:45:38Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:45:39Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:47:41Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:47:41Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:47:41Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:47:41Z dsdv_slice_lepw_mus_LP__t2: pg jog staged before floorplan
    epyc9 2026-12-07T06:49:44Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:49:44Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:49:44Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:51:51Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:51:51Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:51:51Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:53:53Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:53:53Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:53:53Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:55:55Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:55:55Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:55:55Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:57:59Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T06:58:00Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T06:58:00Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T07:00:02Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T07:00:02Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T07:00:02Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T07:02:04Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T07:02:04Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T07:02:04Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T07:04:05Z dsdv_slice_c1x_C__t3: pg jog staged before floorplan
    epyc9 2026-12-07T07:04:05Z dsdv_slice_c3x_C__t1: pg jog staged before floorplan
    epyc9 2026-12-07T07:04:05Z dsdv_slice_lepe_mu_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:46:14Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:48:15Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:50:16Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:52:18Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:54:19Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:56:21Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T06:58:22Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T07:00:24Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T07:02:25Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan
    epyc13 2026-12-07T07:04:30Z dsdv_slice_lepe_nh_mus_C__t1: pg jog staged before floorplan

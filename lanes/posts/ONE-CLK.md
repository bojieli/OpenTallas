# ONE-CLK (single-clock-pin variant; extra stage-1 arm; NOT counted, NOT plan of record)
- 2026-12-06 20:04 PST START [ONE-CLK -> COORD] OWNER "yes, go it" on ONE CLOCK PIN PER BLOCK.
  WHY MULTI-TAP EXISTS (read from main): commit 945a95343e5 (10-23, COORD R4) + 6ae1cc560ad (CP1 r8 ruling); clock_taps.tcl header: one tree from one interior tap measured 1176 ps, 29-32 levels (CP1); schema.py budgets: grid <= 400 um "16 taps @400 = face-flop spread 68/57 ps TT, seam skew <= 52"; schema clock.common_latency_ps: ONE die-wide common latency, seam skew <= 80 ps TT+FF (owner decision 5); abe850582fc: reset recovery across 150 ps tap skew -> per-tap synchronisers. All of these are seam TIMING reasons (stage 2), none is a routing reason.
  KNOB: config.mk `export OT_ONE_CLK = 1` (gen env OT_ONE_CLK=1 or plan clock.one_clk; default off). tools/die_plan/one_clk_kit.py (apply/check), clock_taps.tcl one-tap mode, landing_exports sources -> root clk, one_clk_report.tcl, stage1_resume --set OT_ONE_CLK=1 (cts). Test tools/die_plan/test_one_clk_kit.py 6 passed (+ test_stage1_resume.py). Lane clone epyc13:/srv/opentallas-scratch2/claude/ONE-CLK/wt (main 81c582faa5), NOT pushed.
  ARMS (forks of the multi-tap sibling's own 3_place.odb, same floorplan and placement, restart at CTS; dirs <host>:/srv/opentallas-scratch2/claude/ONE-CLK/<type>/gen/<type>):
   S81 leaf ot_s81sl_leaf__t55 epyc13 (130 tap ports -> 1): admitted oth-ubuntu-1505069-1796616112, CTS started 04:04 UTC.
   S81 service svc_hi_dsdv_svc_rs__t6_rs epyc9 (249 -> 1): queued, "ot-heavy: waiting for memory on renewed-glider". Multi-tap sibling: "make[1]: *** [Makefile:548: do-4_1_cts] Error 241" (items/.../attempt_2 run_route.log).
   QC slw_su_c__cl92142dac epyc8 (184 -> 1): queued for memory. Multi-tap sibling 4_1_cts.log: "tap mean insertion 223..362 ps (spread 139, target 265)", 5_1_grt.log "Total ... 17 / 15 / 13102".
   KV kv3_hgi_v6 epyc10 (137 -> 1): queued for memory.
  NOT DONE: no widened floorplan regenerated (arms use the sibling floorplan as placed); no plan/bind change; forwarded clock outputs now leave from clk (RTL says clk_t<i>: equivalence = stage 3); hard-core internal insertion not balanced (stage 2).
- 2026-12-06 20:27 PST STATE [ONE-CLK -> COORD] lane turn ended, 4 hub watchers armed (hub ~/tmp/one-clk-1206/watch.sh, pids 131605-131608; each appends cts / grt / drt / exit lines here when its arm ends). All 4 arms admitted, all in the CTS stage, NO CTS / overflow / DRC number yet.
  Mode proven in the kit hooks (4_1_cts.tmp.log): leaf t55 "OT_ONE_CLK single-clock-pin variant: 1 clock port (clk), 44564 pins on its net (0 returned from tap nets), 130 die tap ports left unconnected" + 9 OT_CLAND_EXPORT lines + "OT_RESET_TREE LEAF 72 sinks ... PASS"; KV hgi_v6 "1 clock port (clk), 43758 pins on its net (15 returned from tap nets), 137 die tap ports left unconnected". leaf t55 still in the pre-CTS reset tree pass at 04:26 UTC (OT_RST_TREE lines), tree not built yet.
  Tool commit 30d67acacb in epyc13:/srv/opentallas-scratch2/claude/ONE-CLK/wt, patch epyc13:/srv/opentallas-scratch2/claude/ONE-CLK/one_clk.patch; NOT pushed (touches clock_taps.tcl / cts_post.tcl / gen_phys.py bytes of every new kit; knob off = same behaviour; full touched-file test train not run).
  NEXT OWNER: read the WATCH lines; insertion/skew = "OT_ONE_CLK_REPORT" + "OT_TAP_BALANCE done" in 4_1_cts.log (ESTIMATE, placement RC); compare leaf t55 / KV hgi_v6 with their multi-tap siblings once those reach CTS (items/.../attempt_2 and attempt_5, not at CTS yet); widened-floorplan arms = apply one_clk_kit.py to a widened sibling kit before its CTS.
- 2026-12-06 22:01 PST WATCH [ONE-CLK] single-clock-pin variant ot_s81sl_leaf__t55 on epyc13 ended (kit epyc13:/srv/opentallas-scratch2/claude/ONE-CLK/ot_s81sl_leaf__t55/gen/ot_s81sl_leaf__t55):
    exit: ot-run: RAN on epyc13 (unit oth-ubuntu-1505069-1796616112): exit 2
    cts: OT_ONE_CLK single-clock-pin variant: 1 clock port (clk), 44564 pins on its net (0 returned from tap nets), 130 die tap ports left unconnected (no sink, no tree, no route)|OT_TAP_BALANCE done: 107 delay cells; tap mean insertion 1793..1793 ps (spread 0, target 450); empty taps 130 clk_c0 clk_c1 clk_c10 clk_c11 clk_c12 clk_c13 clk_c14 clk_c15 clk_c16 clk_c17 clk_c18 clk_c19 clk_c2 clk_c20 clk_c21 clk_c22 clk_c23 clk_c3 clk_c4 clk_c5 clk_c6 clk_c7 clk_c8 clk_c9 clk_t1 clk_t10 clk_t100 clk_t101 clk_t|
    grt:  (5_1_grt.log )
    drt:  (5_2_route.log )
    fail: FAIL_POSTCTS forwarded clock output dead after CTS fclk_out_ft1_o[0]: cland_fwd_fclk_out_ft1_o input has no net|FAIL_POSTCTS forwarded clock output dead after CTS fclk_out_ft2_o[0]: cland_fwd_fclk_out_ft2_o input has no net|
    stage1:  
- 2026-12-06 23:46 PST WATCH [ONE-CLK] single-clock-pin variant kv3_hgi_v6 on epyc10 ended (kit epyc10:/srv/opentallas-scratch2/claude/ONE-CLK/kv3_hgi_v6/gen/kv3_hgi_v6):
    exit: ot-run: RAN on epyc10 (unit oth-ubuntu-2085190-1796616243): exit 143
    cts: OT_ONE_CLK single-clock-pin variant: 1 clock port (clk), 43758 pins on its net (15 returned from tap nets), 137 die tap ports left unconnected (no sink, no tree, no route)|OT_TAP_BALANCE done: 0 delay cells; tap mean insertion 1258..1258 ps (spread 0, target 250); empty taps 137 clk_c0 clk_c1 clk_c10 clk_c11 clk_c12 clk_c13 clk_c14 clk_c15 clk_c16 clk_c17 clk_c18 clk_c19 clk_c2 clk_c20 clk_c21 clk_c22 clk_c3 clk_c4 clk_c5 clk_c6 clk_c7 clk_c8 clk_c9 clk_t1 clk_t10 clk_t100 clk_t101 clk_t102 clk_t1|
    grt:  (5_1_grt.log )
    drt:  (5_2_route.log )
    fail: 
    stage1:  
- 2026-12-07 01:02 PST [ATTEND] ONE-CLK kv3_hgi_v6 stopped: GRT overflow total 1585 >= 1000; no further hgi build from ATTEND (HGI-WIDEN owns one build per type).
- 2026-12-07 01:14 PST [ATTEND] ONE-CLK arms stopped (OWNER consolidation): leaf t55, svc t6_rs, su92, hgi_v6.
- 2026-12-07 01:16 PST WATCH [ONE-CLK] single-clock-pin variant slw_su_c__cl92142dac on epyc8 ended (kit epyc8:/srv/opentallas-scratch2/claude/ONE-CLK/slw_su_c__cl92142dac/gen/slw_su_c__cl92142dac):
    exit: ot-run: interrupted (signal 15 from pid 1237320 (python3 /home/ubuntu/.local/bin/ot-run --cancel /srv/opentallas-scratch2/claude/ONE-CLK/slw_su_c__cl92142dac/ge
    cts: OT_ONE_CLK single-clock-pin variant: 1 clock port (clk), 125951 pins on its net (8 returned from tap nets), 184 die tap ports left unconnected (no sink, no tree, no route)|OT_TAP_BALANCE done: 2 delay cells; tap mean insertion 1225..1225 ps (spread 0, target 265); empty taps 184 clk_c0 clk_c1 clk_c2 clk_c3 clk_c4 clk_c5 clk_c6 clk_c7 clk_c8 clk_t1 clk_t10 clk_t100 clk_t101 clk_t102 clk_t103 clk_t104 clk_t105 clk_t106 clk_t107 clk_t108 clk_t109 clk_t11 clk_t110 clk_t111 clk_t112 clk_t113 clk_t114 c|
    grt:  (5_1_grt.log )
    drt:  (5_2_route.log )
    fail: 
    stage1:  
- 2026-12-07 01:16 PST WATCH [ONE-CLK] single-clock-pin variant svc_hi_dsdv_svc_rs__t6_rs on epyc9 ended (kit epyc9:/srv/opentallas-scratch2/claude/ONE-CLK/svc_hi_dsdv_svc_rs__t6_rs/gen/svc_hi_dsdv_svc_rs__t6_rs):
    exit: ot-run: interrupted (signal 15 from pid 1459265 (python3 /home/ubuntu/.local/bin/ot-run --cancel /srv/opentallas-scratch2/claude/ONE-CLK/svc_hi_dsdv_svc_rs__t6_
    cts: 
    grt:  (5_1_grt.log )
    drt:  (5_2_route.log )
    fail: 
    stage1:  

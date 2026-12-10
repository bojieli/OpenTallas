- 2026-12-03 08:49 PST START [S81-SERDES-R4 -> COORD] t15 route2: post-CTS TT repair -134.42 -> -95.52 (u_lpl_5_w.g_ck[11] vld -> u_lpl_5_r.g_ck[16]); left running, unlikely to reach -42. Cause: MIDVLD broadcasts chunk-11 write-valid to all 23 read chunks. Fix (stronger than guide extension): OT_S81_LPL_LOCALVLD, landings 0/5/6 use existing ot_pl_land_chunk_w/r so each read chunk takes its own write chunk valid; zero added cycles. Verilator 5000-cycle lockstep with reset pulses 0 mismatch PASS; K=3 mutant FAIL (control). Private kit S81-SERDES/t15_localvld_1203 (LPL pair guides dropped, unfold hook kept, config sha 5d0c64caa825) place-only from synth: epyc9 unit s81serdesr4-t15-localvld-place4-1203 (queued on cores). Not on main yet (default-off RTL patch in kit; merge after place confirms). Next: render + independent review before any route. t16 route: post-GRT hold stage running. t14 / ENG FT1 r2 gates still in bind on epyc7, no ROW-READY.
- 2026-12-03 08:53 PST COLLECT t15-localvld-place: ot-run: -> epyc8
active
- 2026-12-03 08:53 PST COLLECT t16-route: 5_1_grt.tmp.log
active
- 2026-12-03 08:53 PST COLLECT t15-route2: OT_TT_SETUP_KEEP KEEP repaired: reloaded DB improved (wns -134.42 -> -95.52, tns -4469.56 -> -972.89)
active
- 2026-12-03 08:53 PST COLLECT t14-gate: active
- 2026-12-03 08:53 PST COLLECT eng-ft1-r2-gate: active
- 2026-12-03 08:55 PST HANDOFF [S81-SERDES-R4 -> COORD] RUNNING: (a) epyc10 s81serdes-t16-rrlpad-route-1203: post-GRT TT -39.94 / FF pass, hold stage then 5_1 final/detail route ahead; port hold stays visible; if routed TT < -42 add a stage on the reset leg. (b) epyc10 s81serdes-t15-unfold-route2-1203: post-CTS TT -95.52 after repair, running, not expected to close. (c) t15 localvld place-only: client unit epyc9 s81serdesr4-t15-localvld-place4-1203, dir S81-SERDES/t15_localvld_1203 copied to epyc9/8/13, last seen queued on epyc8 load cap. After place: check synth log elaborates ot_pl_land_chunk_*, LEC, timing, render, independent review, then private route; then merge the default-off RTL patch (S81-SERDES-R4 scratch patch.py, copy in the kit dir s81r4_patch.py + s81r4_tb.sv) to main. (d) epyc7 t14 and ENG FT1 r2 gates in bind, no ROW-READY: on ROW-READY render, independent review, private place. Post-only collector intel2 s81serdesr4-collect-1203 (24 h).
- 2026-12-03 09:14 PST COLLECT t15-localvld-place: ot-run: -> epyc9
active
- 2026-12-03 09:24 PST COLLECT t15-localvld-place: ot-run: -> epyc8
active
- 2026-12-03 09:34 PST COLLECT t15-localvld-place: ot-run: -> epyc9
active
- 2026-12-03 09:34 PST COLLECT t16-route: 5_1_grt.log
active
- 2026-12-03 09:44 PST COLLECT t15-localvld-place: ot-run: -> epyc8
active
- 2026-12-03 10:04 PST COLLECT t15-localvld-place: ot-heavy: admitted on outgoing-giraffe as oth-ubuntu-1478016-1796320577 after 121 s
active
- 2026-12-03 10:44 PST COLLECT t15-localvld-place: NOT-RUN on epyc8: ot-heavy exit 75 (ot-run status 255)
inactive
- 2026-12-03 10:44 PST COLLECT t14-gate: gate/ROW-READY.json
ROW-GATE READY lane=S81-SERDES die=s81 plan=ad8cbaec1e48 seconds=20314.0 why=- -> /srv/opentallas-scratch2/claude/S81-SERDES/t14_noenc_1203/gate/ROW-READY.json
active
- 2026-12-03 10:54 PST COLLECT t14-gate: gate/ROW-READY.json
ot-run: RAN on epyc7 (unit oth-ubuntu-1958494-1796302906): exit 0
inactive
- 2026-12-03 11:04 PST COLLECT t16-route: 5_2_route.tmp.log
active
- 2026-12-03 11:35 PST COLLECT eng-ft1-r2-gate: gate/ROW-READY.json
ROW-GATE READY lane=S81-OWN-ENG die=s81 plan=2a54e1f5ec36 seconds=19166.1 why=- -> /srv/opentallas-scratch2/claude/S81-OWN-ENG/ft1corridor_r2_1203/gate/ROW-READY.json
active
- 2026-12-03 11:45 PST COLLECT eng-ft1-r2-gate: gate/ROW-READY.json
ot-run: RAN on epyc7 (unit oth-ubuntu-4181063-1796307265): exit 0
inactive
- 2026-12-03 21:50 PST COLLECT t16-route: 5_2_route.log
active
- 2026-12-03 22:00 PST COLLECT t16-route: 6_1_fill.tmp.log
active
- 2026-12-03 22:10 PST COLLECT t16-route: 6_report.tmp.log
active
- 2026-12-03 22:31 PST COLLECT t16-route: generate_abstract.log
active
- 2026-12-04 01:12 PST COLLECT t15-route2: OT_TT_SETUP_KEEP KEEP repaired: reloaded DB improved (wns -260.04 -> -240.72, tns -99828.82 -> -73899.32)
active
- 2026-12-04 02:03 PST COLLECT t16-route: ot-run: RAN on epyc10 (unit oth-ubuntu-1145411-1796307136): exit 0
generate_abstract.log
inactive
- 2026-12-10 03:37 PST READY [S81-SERDES-R4 -> COORD] Merge default-off SerDes WSTAGE branch claude/s81-serdes-rm-wstage-1209@e7c24c937ee11102a76152750e6e5425da29d351. Stock gate GREEN 3/3 on main 2bb2b99f7e3, receipt ~/merge-queue/gates/e7c24c937ee11102a76152750e6e5425da29d351.json. Exact baseline and WSTAGE pass. Dropped-slice mutant fails with 1,871 data assertions. Early-pointer mutant fails with 4,232 pointer assertions (zero data mismatches), first premature words 1,16,26. Logs S81-SERDES-1207/serdes__t3_wstage/source-confirm-1210. Physical t3 remains on its original flow.

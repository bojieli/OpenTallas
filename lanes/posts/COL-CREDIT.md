## COL-CREDIT 2026-12-06 (state at about 23:50 PST)
- HOLD: s81-columns family hold + col_h10_r2 clac068e56 hold lifted 21:58 (coord 8d27d64114e); s81 place_prefer intel2 first. 202 column rows launched 22:13-22:32; 13 more are TYPE-TEMPLATE members, 1 is lane-activity skip.
- CREDIT: all 12 col_h10_r2 types count (SIGN-RATE 22:40: 521, composed=s81:12). Per-type tiers lanes/TILE-COMPOSED-TIERS.tsv: routed 12, routed+DRC 12, routed+timing 12, all-tile-records-SIGNED 0 (tile merged DRC NOT RUN / FAIL = stage 3; the counter's composed rule does not gate on it).
- Changes: main a7ebc32630a (n/l2/l3 spine LEF shas), 1864f068140 (flow refresh stages grt_pg_replay.tcl); coord: TILE-CONTRACTS + SHORT-SCAN + COUNT-DIRECT rows, archive_gate no longer parks composed types.
- H9 spine classes (all 120 h9_r1/h9_r2 cuts proof rc 0; lanes/evidence/COL-CREDIT/spine_classes_h9r1_h9r2.json): built h9r1 spine class 619adf = 26 types; built h9r2 spine class 5ab3fc = 3 types only. Other classes: h9r1 4a4474 = 27; h9r2 609b65 = 32, 1f0917 = 9, 48a4cd = 6, 11657b = 4.
- Representative spines for those 5 classes: epyc7 COL-CREDIT/allsp.sh (gen tree COL-CREDIT/genwt2), queued for memory since 23:4x; not yet built or routed.
- TO CREDIT an h9 spine after its export: add SPINE_FORMS[module][form] (cut_class, members from the json, lef_sha256) in tools/diecomp/tile_contract.py, run composition_tile_contracts.py, update its test, add a TILE-CONTRACTS row (record sha, contract, LEF, odb, export), run composed_tiers.py (evidence/COL-CREDIT). BFTILE rows BF00 (h9_r1) and h9_r2 record are not in the signed store yet.
- 2026-12-06 23:44 PST [watch] column wave: {'RUNNING': 191, 'FAIL': 1, 'ENQUEUED': 5, 'CANCELLED': 5} running stages [('place', 124), ('gen_lint', 24), ('gen', 17), ('kit_rtl', 14), ('preflight', 5)] top fails [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1)]
- 2026-12-07 00:11 PST [watch] SPINE END epyc7 TILES2/sp2/h9r2/kit/gen | stage rc 0 loved-redfish 08:05:18 | router 0 | export /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2/7072f0410d375385
- 2026-12-07 00:11 PST [watch] column wave: {'RUNNING': 184, 'FAIL': 2, 'ENQUEUED': 10, 'CANCELLED': 6} running stages [('place', 138), ('kit_rtl', 13), ('gen', 12), ('gen_lint', 8), ('preflight', 7)] top fails [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
- 2026-12-07 00:15 PST [watch] SPINE END epyc7 TILES2/sp/h9r1/kit/gen | stage rc 0 loved-redfish 08:12:44 | router 0 | export /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2/197db3da45d496f7
- 2026-12-07 00:25 PST [watch] representative spine: BUILD_FAIL h9r2c609
- 2026-12-07 00:25 PST [watch] representative spine: BUILD_FAIL h9r1c4a4
- 2026-12-07 00:25 PST [watch] representative spine: BUILD_FAIL h9r2c1f0
- 2026-12-07 00:25 PST [watch] representative spine: BUILD_FAIL h9r2c48a
- 2026-12-07 00:25 PST [watch] representative spine: BUILD_FAIL h9r2c116
- 2026-12-07 00:31 PST [watch] SPINE END epyc7 SPINE-HARDCORE/h9r0b1/kit/gen | stage rc 2 loved-redfish 08:26:49 | router none | export bash: /srv/opentallas-scratch2/claude/SPINE-HARDCORE/spine_export.sh: No such file or directory
- 2026-12-07 00:35 PST [watch] representative spine: KIT_READY h9r2c609
- 2026-12-07 00:35 PST [watch] representative spine: SUBMITTED h9r2c609 08:32:52
- 2026-12-07 00:35 PST [watch] representative spine: KIT_READY h9r1c4a4
- 2026-12-07 00:35 PST [watch] representative spine: SUBMITTED h9r1c4a4 08:33:00
- 2026-12-07 00:45 PST [watch] representative spine: KIT_READY h9r2c1f0
- 2026-12-07 00:45 PST [watch] representative spine: SUBMITTED h9r2c1f0 08:43:04
- 2026-12-07 00:45 PST [watch] representative spine: KIT_READY h9r2c48a
- 2026-12-07 00:45 PST [watch] representative spine: SUBMITTED h9r2c48a 08:43:11
- 2026-12-07 00:45 PST [watch] representative spine: KIT_READY h9r2c116
- 2026-12-07 00:45 PST [watch] representative spine: SUBMITTED h9r2c116 08:43:18
- 2026-12-07 00:45 PST [watch] column wave: {'RUNNING': 127, 'FAIL': 51, 'ENQUEUED': 18, 'CANCELLED': 6} running stages [('place', 99), ('gen', 12), ('gen_lint', 8), ('kit_rtl', 4), ('preflight', 4)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 40), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
## COL-CREDIT 2026-12-07 00:57 PST update
- FLAT CANCEL: kit_wave cancel-rows (owner COL-CREDIT, STRUCTURAL, carried) on live col_h9_* (168) + col_h10_r2_* (6) rows of event 33aebeb712: 167 struct stops placed; tile-covered wave units still active: 51 at 00:56 and falling (cancel process still running, log COL-CREDIT/cancel.log). Databases hardlinked to <host>:COL-CREDIT/kept (epyc7 42, epyc8 34, epyc9 29, epyc10 5, intel2 16 or more) with holders. Release = kit_wave.py struct-lift. h10_r0 / h10_r1 flat rows left running (no spine for them; trajectory not measured).
- SPINES: representatives admitted on epyc7: c609 (32 types) oth-1781724, h9r1c4a4 (27) oth-2442170, c1f0 (9) oth-2460241, c48a (6) oth-2468013, c116 (4) oth-2897642. They are PAUSED by ot-fairshare (thread cap; owner-ordered, not overridden). Fairshare keys on module name, so the h9r2 classes rank as duplicate arms (tier 2). Each chain exports inside its job: COL-CREDIT/spines/<tag>/kit/gen.
- H9R1: exported (epyc7 export_gen2/197db3da45d496f7), record a607f55e SIGNED, TT +20.78, PG rerun PASS. 26 col_h9_r1 types now routed + routed+DRC (TILE-COMPOSED-TIERS: 38 types routed 38, DRC 38, timing 12, all-signed 0). Timing/sign-off of the 26 waits on BF00 (one internal FF hold end -1.26 ps). Main 1c30c8a6955 (7 h9 contract forms), 7f52eee5d10 (h9r1 LEF).
- OPEN, NEEDS OWNER: column seam merge never run (S81-DISPATCH); BF00 hold fix; credit of the 5 new spines after export (set lef_sha256 of the form in tools/diecomp/spine_forms_h9.json, composition_tile_contracts.py, TILE-CONTRACTS row, composed_tiers.py).
- 2026-12-07 01:11 PST [watch] flat cancel ended:
cancel-rows: state /home/ubuntu/coord/autopilot/kit_wave_state.json (1910 rows); 231 row(s) of s81/col_h9_* in any status (CANCELLED 62, ENQUEUED 5, FAIL 2, RUNNING 162); die plan sha 33aebeb712b4; old-plans-only False
cancel-rows: 167 live row(s), 167 new struct stop(s)
cancel-rows: state /home/ubuntu/coord/autopilot/kit_wave_state.json (1910 rows); 24 row(s) of s81/col_h10_r2__* in any status (CANCELLED 18, ENQUEUED 2, RUNNING 4); die plan sha 33aebeb712b4; old-plans-only False
cancel-rows: 6 live row(s), 6 new struct stop(s)
CANCELDONE
- 2026-12-07 01:12 PST [watch] column wave: {'RUNNING': 16, 'FAIL': 127, 'ENQUEUED': 5, 'CANCELLED': 54} running stages [('place', 12), ('gen', 3), ('kit_rtl', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 116), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
- 2026-12-07 01:21 PST [watch] column wave: {'RUNNING': 15, 'FAIL': 127, 'ENQUEUED': 6, 'CANCELLED': 54} running stages [('place', 8), (None, 3), ('gen_lint', 2), ('gen', 1), ('kit_rtl', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 116), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
- 2026-12-07 02:11 PST [watch] SPINE END epyc7 SPINE-HARDCORE/h9r0c/kit/gen | stage rc 0 loved-redfish 10:04:36 | router 0 | export /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2/16df255bf65f90eb
- 2026-12-07 02:21 PST [watch] column wave: {'RUNNING': 11, 'ENQUEUED': 11, 'FAIL': 127, 'CANCELLED': 54} running stages [('place', 5), ('gen_lint', 2), ('gen', 2), ('place_probe', 1), ('sync_hub', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 116), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
## COL-CREDIT 2026-12-07 03:0x PST (S81 columns, single owner)
- CAVEAT ON CREDIT: the 12 credited h10_r2 columns (and every tile-composed type) DO NOT YET FIT THEIR OUTLINE and have NO ASSEMBLED ROUTED DATABASE. Tiles total 1.755 mm2 in a 1.770 mm2 region; merge build uses 1451.52 x 2194.56 um (sent to DIE-ASSEMBLY: die about +17.4 mm in y, +306 mm2).
- ONE FLAT EXAMPLE PER FAMILY (COORD): h9_r0 = col_h9_r0_p3 pv1489a898 (already stage-1 ROUTED: router DRC 0, shorts 0, PG pass; struct stop lifted to rebuild it with the current recipe); h10_r0 = col_h10_r0_p4 pvcc166a6d; h10_r1 = col_h10_r1 pvf724da2a (other h10_r0/r1 rows cancelled, carried stop). h10_r1 siblings measured GRT overflow 0/0/0 on the current outline before the cancel. Replicate only after one routes.
- Spine classes (proof rc 0): h9_r0 29 classes (largest 12). h9r0c (3 types) and h9r2 built (3 types) exported and bound (main b265d68535d).
- 2026-12-07 03:21 PST [watch] column wave: {'CANCELLED': 70, 'FAIL': 129, 'ENQUEUED': 3, 'RUNNING': 1} running stages [(None, 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 118), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
- 2026-12-07 03:41 PST [watch] SPINE END epyc7 COL-CREDIT/spines/h9r2c116/kit/gen | stage rc 0 loved-redfish 11:38:56 | router 0 | export /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2/7b169cb9bd8af5d0
- 2026-12-07 03:41 PST [watch] SPINE END epyc7 COL-CREDIT/spines/h9r2c609/kit/gen | stage rc 0 loved-redfish 11:40:18 | router 0 | export /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2/36d950977322c048
## COL-CREDIT 2026-12-07 03:52 PST
- SEAM MERGE (col_h10_r2 cl99efd374 pv9ae398c2): NO RESULT YET. intel2 COL-CREDIT/seam/armg: PDN built, pin access clean, CUGR global route done with 1127 overflow, detail route in 0th iteration since 03:28 (no violation count). 0 opens / 0 shorts / PG pass NOT measured. runmerge.sh runs those checks when the route ends; watch2.sh posts them here. Needed to get this far: outline 1451.52 x 2194.56 um; parent tracks M4/M5/M6/M7 on the tiles' pin phase; own PG straps on the tile grids; 735 covered pin shapes opened in the abstracts (exact/opened_pins.tsv: all clock/reset pins + spine i_misc_in), so a clean result would still carry that limitation. Netlist side: cluster proofs rc 0, 0 undriven tile inputs.
- SPINES: stage-1 routed and bound: c116 (4 types, main 7f04994441d). Routed, awaiting export/record: c609 (32), h9r1c4a4 (27), c1f0 (9); c48a (6) in report. watch2.sh binds them as they finish. h9r0a/b1/b2 resumed from GRT (b1 history stage rc 2).
- FLAT examples running: col_h9_r0_p3 pv1489a898 (place), col_h10_r0_p4 pvcc166a6d (route queue), col_h10_r1 pvf724da2a (route queue).
- 2026-12-07 03:59 PST [watch2] bound spines: ot-push-main: PUSHED main @34fb064f98e6bae52581b735c606bc0e9d8afa61 (on main a0e391d8e83, attempt 1) row h9_r2_b 
- 2026-12-07 04:11 PST [watch] SPINE END epyc7 COL-CREDIT/spines/h9r1c4a4/kit/gen | stage rc 0 loved-redfish 12:03:54 | router 0 | export /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2/9d76b0c77d5c56aa
- 2026-12-07 04:11 PST [watch] SPINE END epyc7 COL-CREDIT/spines/h9r2c1f0/kit/gen | stage rc 0 loved-redfish 12:04:03 | router 0 | export /srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/etile/export_gen2/b9dc8980ec0a8b27
## COL-CREDIT 2026-12-07 04:1x PST (R15)
- PROVISIONAL: the 12 composed h10_r2 columns, and every other tile-composed column tier, are PROVISIONAL: tiles do not fit the outline, no assembled routed column database, owner has not answered the tile-composed column question. TILE-COMPOSED-TIERS.tsv carries status=PROVISIONAL. The headline counter (SIGN-RATE composed=s81:12) is NOT changed by this lane.
- PAUSED, not killed (current-layout spine builds, unusable after a spine re-cut): epyc7 h9r0a (detail route), h9r2c48a (sign-off), h9r1c4a4 stage-2 close; epyc9 CODEX3-SPINE h9r0a and h9r0c recut. Release: rm <host>:/srv/opentallas-scratch2/claude/COL-CREDIT/PAUSE_SPINES.
- KEPT RUNNING: three flat representatives and the seam-merge route.
- 2026-12-07 04:22 PST [watch] column wave: {'CANCELLED': 70, 'FAIL': 129, 'ENQUEUED': 3, 'RUNNING': 1} running stages [('place', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 118), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
## COL-CREDIT 2026-12-07 04:25 PST status (all composed tiers PROVISIONAL)
| item | state (measured) |
|---|---|
| seam merge (reference h10_r2) | intel2, detail route 0th iteration since 03:28, 10:19 CPU-h at 04:23, no violation count; opens/shorts/PG not measured |
| flat h9_r0 col_h9_r0_p3 pv1489a898 | launched, intel2 global placement 04:23 |
| flat h10_r0 col_h10_r0_p4 pvcc166a6d | launched, epyc8 global route extra iteration 4/50 |
| flat h10_r1 col_h10_r1 pvf724da2a | launched, epyc8 detail route 10 %, 3853 violations (iteration shown in log) |
| spines routed + bound | h9r1 a (26) + b (27), h9r2 b (32) + c (9) + e (4) + a (3), h9r0c (3), h10_r2 four |
| spines paused (R15) | h9r2 c48a (6, sign-off), h9r0a (detail route), epyc9 recut h9r0a/h9r0c; h9r1c4a4 stage-2 close |
| spines stopped, not relaunched | h9r0b1, h9r0b2 (GRT overflow rising at iteration 21/40, exit 143) |
| composed tiers (provisional) | 116 types fully bound; routed+DRC 113 (h10_r2 12, h9_r1 53, h9_r2 45, h9_r0 3); timing 12; all-signed 0 |
- 2026-12-07 05:22 PST [watch] column wave: {'CANCELLED': 70, 'FAIL': 129, 'ENQUEUED': 3, 'RUNNING': 1} running stages [('geom', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 118), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
## COL-CREDIT 2026-12-07 05:3x PST
- SEAM MERGE first count: arm g "Completing 10% with 2995 violations" after about 2 h (19:39 CPU-h at 05:27): the first pass alone would take about 20 h.
- DIAGNOSIS (col_grt.odb): only 5182 signal nets; CUGR (fallback, FastRoute loops on this design) lays guides across the tiles on filled layers (guide length over tiles M2-M7 about 1.05 m) and 823 mm of channel wiring on M2; detail route then works through 316k obstruction rects and 130k PG vias.
- FIX ARM h (beside g, g kept): signals M3-M9 and routing blockages M2-M6 over each tile body (2 um edge band open, M7 open for clock taps). intel2 COL-CREDIT/seam/armh.
- FLAT h9_r0 pv1489a898: placement passed; was ROUTE-HELD by col3-pg-omission; released for this one item (coord 775ac96796) after static check: all 84 placed macros incl. both COL3 u_c are in a macro PG grid.
## COL-CREDIT 2026-12-07 06:0x PST
- Two more flat examples launched (COORD yes; one each, no more): private builds, units colcredit-flat-h9r1 (col_h9_r1 pv047ea3b3; its wave retry was refused as same-input, previous failure was the grt_pg_replay hook) and colcredit-flat-h10r2 (col_h10_r2 pv9ae398c2; wave never relaunches a counted type). Wave env, current outline, register spread present in the h10_r2 kit (face_flops.tcl). Logs intel2 COL-CREDIT/{h9r1,h10r2}_run.log. epyc14 not used: no S81 source trees there and ot-run's host list lacks it.
- 2026-12-07 06:22 PST [watch] column wave: {'CANCELLED': 70, 'FAIL': 129, 'ENQUEUED': 4} running stages [] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 118), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 9), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]

## 2026-12-07 06:38 PST column wave FAIL 129 explained
- 118 "unclassified failure @src_manifest": not a break. Units I stopped with cancel-rows (struct stop on all 118) were collected by wave ticks before the cancel rewrote the row. Their logs show src_manifest rc 0, no non-zero stage, last stage place 92 / gen, kit_rtl, preflight 26; "SRC_MANIFEST OK" is only the last recorded checkpoint. Reclassified STRUCTURAL (classify-fail); status stays FAIL with the old reason text.
- 9 INFRA "OOM @place": same race (stop 00:12, collected 00:36), not a host memory problem. Left as is (struct stop, no relaunch).
- 2 FLOW preflight (grt_pg_replay.tcl not staged, 22:54 and 00:03): the real bug fixed earlier in 1864f068140.
- Fix for the race on main 2c561852f84 (collector marks a unit killed by a stop placed during its run CANCELLED/STRUCT-STOP; 2 tests).
- Five flat examples: all passed src_manifest rc 0. The FAIL state row of col_h9_r1 pv047ea3b3 is the old 00:03 wave attempt; its private build has passed placement.

## 2026-12-07 07:19 PST OWNER 12-07: flat columns only
- Stopped spine, tile and seam-merge work on intel2, epyc7, epyc9, epyc10 (databases kept and held). Seam merge ended with no result. h10r2 spines L2/L3 not exported (not an open unit).
- Composed columns provisional, outside the signed total (counter already does this; FLEET: 8 provisional, 4 have their own flat export).
- Flat families with a routed record replicate now: h9_r0 (59 open) and h9_r2 (52 open). Stops lifted, COL3 PG route hold released for them (current kit grids both u_view.u_c; PG pass still required to count), 97 stopped attempts requeued, wave hold narrowed from col_h* to col_h9_r1* and col_h10_r* (8d5c82a4708).
- Examples 07:19: h9_r0 and h9_r1 tapbal GRT; h10_r2 GRT; h10_r0 GRT overflow 58,439 (it 5) -> 457 (it 10) -> 16 (it 30); h10_r1 detail route 48,306 after pass 0, 15,445 at 70% of pass 1; GRT overflow 0.
- Larger-die criterion: met by no example.
- 2026-12-07 07:22 PST [watch] column wave: {'CANCELLED': 33, 'FAIL': 66, 'ENQUEUED': 4, 'RETRY-INFRA': 97, 'RUNNING': 3} running stages [(None, 3)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 58), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 6), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]

## 2026-12-07 07:34 PST planning review items
- The 14 "missing" of 111: 3 were already running; 11 are col_h9_r0_p6 type-template members of col_h9_r0_p6__t1__pv0012ba28 (same layout and bound RTL, OWNER 11-19 build-once rule). The wave gives members no row; representative is running. Member credit comes from the representative at sign-off; the stage-1 tally does not count members.
- h10_r1 copies (11 rows): release script ready, fires when pass 1 ends under 10000 (COL-CREDIT/auto10r1.sh); copies get GRT 15 iterations + allow-congestion. h9 copies already run and are not restarted.
- h10_r2 example reached detail route 07:33.
- 2026-12-07 07:53 PST [auto10r1] h10_r1 pass 1 = 4696 < 10000: copies released

## 2026-12-07 08:00 PST
- h10_r1 pass 1 ended at 4,696 violations (48,306 after pass 0): its 11 copies released 07:5x (af11013fc05), GRT 15 iterations + allow-congestion.
- 9 h9_r0 copies failed kit_snap at 07:34 on a missing bf_front_roots database (restored 07:42 by the restore queue); the two ds85-child lec.json files named by the LL node views are still absent but stage-1 advisory. Requeued.
- 2026-12-07 08:23 PST [watch] column wave: {'CANCELLED': 23, 'FAIL': 66, 'ENQUEUED': 18, 'RUNNING': 96} running stages [('place', 59), ('kit_rtl', 16), (None, 9), ('kit_topology', 3), ('geom', 3)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 58), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 6), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]

## 2026-12-07 08:51 PST route capacity check
- Correction: the "50 queued for routing" were already routing. Wave status ENQUEUED means handed to the route queue. Of 50: 48 route containers running, 1 client waiting for a container, 1 not yet read. No scheduler limit; nothing moved.
- 60 copies still in generation or placement; 19 of them on epyc13, so their routes land there.
- 2026-12-07 09:23 PST [watch] column wave: {'CANCELLED': 23, 'FAIL': 66, 'ENQUEUED': 84, 'RUNNING': 30} running stages [('gen', 12), ('place', 11), ('kit_topology', 5), ('gen_lint', 1), ('preflight', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 58), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 6), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]

## 2026-12-07 09:49 PST stage-1 PG checker missing in column kits (fixed)
- h10_r1 example routed: router DRC 1 (M5 keep-out), short scan 0, but stage-1 record NOT-ROUTED because pg_connectivity.py was not in the kit (62 of 92 running column jobs lacked it).
- Files added to all column kits/job dirs (addpg.sh, repeated every 15 min until tonight); root fix on main e06f62149c0 (toolcheck heals it, 2 tests). h10_r1 PG backfill running on epyc8.

## 2026-12-07 10:03 PST h10_r1 flat routed for stage 1
- col_h10_r1__t1__cl95b37463__pvf724da2a: router DRC 1, short scan 0, PG PASS, odb d18beabeea7ca93a (epyc8, kit stage1_bf_20261207_174645).
- 2026-12-07 10:23 PST [watch] column wave: {'CANCELLED': 23, 'FAIL': 66, 'ENQUEUED': 95, 'RUNNING': 13, 'RETRY-INFRA': 6} running stages [('place', 6), ('preflight_route', 2), ('sync_hub', 2), ('gen', 2), ('resume_old_epyc7', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 58), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 6), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]

## 2026-12-07 11:04 PST h10_r0 example killed by the no-progress watchdog, relaunched
- ot-noprog-watchdog stopped col_h10_r0_p4 pvcc166a6d at 10:45 (class design, "no new non-iteration log line for 6.5 h") while GRT was converging: overflow 11 at iteration 46/50. Only column job killed today.
- Added "col_h" to lanes/NOPROG-KEEP.tsv (e759726e1cb).
- Relaunched from CTS on epyc14 with -allow_congestion -congestion_iterations 15 (old config.mk kept as config.mk.iters50).
- h10_r2 example reached 0 detail-route violations ~10:5x (record not yet checked).
- 2026-12-07 11:24 PST [watch] column wave: {'CANCELLED': 23, 'FAIL': 70, 'ENQUEUED': 108, 'RUNNING': 2} running stages [('place', 1), ('ff_exact_copy', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 58), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 6), (('FLOW', 'KIT_INPUT_MISSING: a kit input exists on no die host; restore it or repoint the die config @kit_snap: KIT_INPUT_MISSING:'), 4)]

## 2026-12-07 12:05 PST MIDDAY flat column report
| family | example | verdict |
| h10_r2 | routed: router DRC 0, shorts 0, PG pass | converges; 7 open copies released 12:1x |
| h10_r1 | routed: router DRC 1, shorts 0, PG pass | converges; 11 copies running |
| h9_r0 | detail route first pass 40%, 36,315 (older build already has a stage-1 record) | converges; copies running |
| h9_r1 | 45,702 after pass 0; pass 1 30%, 31,957 | on track, no verdict until pass 2 ends (criterion: under 22,851) |
| h10_r0 | relaunched 11:0x after watchdog kill; GRT overflow 58,439 at it5 (same as first run: 457 at it10, 88 at it15) | verdict pending; expected to reach detail route this afternoon |
Larger-die criterion: met by none. Stage-1 flat records in tally 12:00: h10_r1 1, h10_r2 4 (+ example queued), h9_r0 1, h9_r2 8. 95 h9_r0/h9_r2 replicas route-submitted.
- 2026-12-07 12:24 PST [watch] column wave: {'CANCELLED': 16, 'FAIL': 66, 'ENQUEUED': 106, 'RUNNING': 15} running stages [(None, 11), ('gen', 3), ('kit_topology', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 58), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 6), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
- 2026-12-07 13:24 PST [watch] column wave: {'CANCELLED': 13, 'FAIL': 64, 'ENQUEUED': 106, 'RUNNING': 20} running stages [('kit_rtl', 16), ('place', 3), ('gen', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 56), (('INFRA', 'OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) '), 6), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]

## 2026-12-07 14:00 PST
- h10_r0 pvcc166a6d: my 15-iteration cap ended it at final overflow 2,158 (abort >= 1,000). No cap on h10_r0 again. Verdict from pv07945c1e (it48/50).
- h10_r1 copies capped at 15: none aborted so far (overflow 21-52 at it5 on seven; pv1a6ec9c2 993 and cld01bb4ae 53 at it15). Kits not yet submitted restored to 50 (uncap.sh loop); any >= 1,000 ending gets rerun at 50.
- h9_r1 copies: release in batches 24 then 35 once pass 1 < 10,000 (auto91.sh); FLEET told about epyc10 memory (132 GB free).
- 2026-12-07 14:03 PST [auto91] h9_r1 pass 1 = 4037 < 10000: first 24 copies released
- 2026-12-07 14:25 PST [watch] column wave: {'CANCELLED': 12, 'FAIL': 41, 'ENQUEUED': 106, 'RUNNING': 44} running stages [('place', 20), ('resume_fp', 18), ('gen_lint', 3), ('gen', 1), ('preflight', 1)] top fails [(('UNCLASSIFIED', 'unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1e'), 39), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]

## 2026-12-07 14:26 PST h9_r1 copies
- All 59 released (24 at ~14:00, 35 now). Free memory then: intel2 455, epyc9 424, epyc13 478, epyc14 432 GB.
- No databases moved: route clients are unpinned and stage their own inputs (7 routes already run away from their generation host), so a route that cannot be admitted on epyc14 goes to a host with memory. 17 of the first 24 only generate on epyc14.
- h9_r1 example passes the criterion: 45,702 after pass 0, 1,928 after pass 2.

## 2026-12-07 15:32 PST h10_r0 meets the larger-die criterion
- Final GRT overflow 1,832 at 50 iterations (pv07945c1e, M2-M8, 13.5 h) and 2,158 at 15 (pvcc166a6d); limit 1,000. Local: vertical cells at x 900-950 y 950-1050, 43 um strip under u_e4_u_e.
- Layer test: same outline, stack14 signals M2-M12, epyc14 COL-CREDIT/s14_h10r0 (goal grt).
- Enlarged example: 216 um inserted at y 990 (column 1442.88 x 1537.92), plan copy intel2 COL-CREDIT/h10r0_tall, re-bind on epyc13. Die effect if adopted 33.03 x 26.63 mm (reticle height 26 mm).
- h10_r0 copies stay held.
- 2026-12-07 16:08 PST [watch] columns: stage-1 flat records {'h10_r1': 1, 'h10_r2': 5, 'h9_r0': 1, 'h9_r2': 8}; {'stopped/held': 9, 'failed': 36, 'route submitted': 98, 'has record': 15, 'building': 45}; failures [(('FLOW', 'admission-tools: ADMISSION_TOOLS FAIL: admission tool transf'), 14), (('INFRA', 'INFRA (COL-CREDIT 12-07): route failed on a resumed/capped b'), 10), (('FLOW', 'routed-not-signed: setup_tt: NOT RUN; hold_ff: NOT RUN; shor'), 9)]
- 2026-12-07 16:11 PST [watch] columns: stage-1 flat records {'h10_r1': 1, 'h10_r2': 5, 'h9_r0': 1, 'h9_r2': 8}; {'stopped/held': 9, 'failed': 27, 'route submitted': 98, 'has record': 15, 'building': 45, 'routed, record pending': 9}; failures [(('FLOW', 'admission-tools: ADMISSION_TOOLS FAIL: admission tool transf'), 14), (('INFRA', 'INFRA (COL-CREDIT 12-07): route failed on a resumed/capped b'), 10), (('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 2)]
- 2026-12-07 16:41 PST [watch] columns: stage-1 flat records {'h10_r1': 1, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 24}; {'stopped/held': 9, 'failed': 3, 'route submitted': 130, 'building': 15, 'has record': 32, 'routed, record pending': 14}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]
- 2026-12-07 17:11 PST [watch] columns: stage-1 flat records {'h10_r1': 1, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 36}; {'stopped/held': 9, 'failed': 3, 'route submitted': 126, 'building': 15, 'has record': 44, 'routed, record pending': 6}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]

## 2026-12-07 17:30 PST
- 17:01 mass stop of sealed route jobs: S81-DISPATCH dedup script (every sealed client shares --dir ot-jobs). 53 column rows requeued, 13 finished ones backfilled.
- M8 die-reservation obstructions: stripped by hook from all column jobs not yet at GRT (strip.py, 5-min loop).
- M9 retries: h10_r1 x2, h9_r0_p4 x2, p6 x1, h10_r0_p1 x4 (COL-CREDIT/m9). pvb095fa2f p1 held: no netlist.
- Widened rebuilds (COL-CREDIT/fix2, driver fix2drive.py -> fix2drive.out): h10_r0_p4 x5 (+216 um under upper ROMs, +108 top, col3 30 um channels), h9_r0_p3 x6 (+108 top, +86 right); all M9.
- GAP-AUDIT 27: 7 running, 6 queued, 14 held (13 template members wait on pv0012ba28 / pv07945c1e / pv0713a75a; 1 no netlist).
- 2026-12-07 17:41 PST [watch] columns: stage-1 flat records {'h10_r1': 1, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 42}; {'stopped/held': 9, 'failed': 4, 'building': 70, 'route submitted': 69, 'has record': 50, 'routed, record pending': 1}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('FLOW', 'route-make-fail: FAIL_route make exit 2: 4_1_cts.log: Error:'), 1)]
- 2026-12-07 18:11 PST [watch] columns: stage-1 flat records {'h10_r1': 1, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 42}; {'stopped/held': 9, 'failed': 4, 'building': 70, 'route submitted': 69, 'has record': 50, 'routed, record pending': 1}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('FLOW', 'route-make-fail: FAIL_route make exit 2: 4_1_cts.log: Error:'), 1)]

## 2026-12-07 18:32 PST
- All 9 M9 retries live (netlist-age guard fixed).
- Widened builds per DIE-S81-KV die cost: h9_r0_p3 height only 1442.88 x 1386.72 (right-edge x growth dropped, never built); h10_r0_p4 1442.88 x 1645.92. Binds COL-CREDIT/fix2 (p4) and fix3 (p3), drivers fix2drive.py / fix3drive.py.
- Stage-1 flat records 65 (h9_r2 56 of 60).
- 2026-12-07 19:05 PST KIT-HOOKS [STACK-TOOLS -> SIGN-S81, S81-COLUMNS/COL-CREDIT, S81-LEAF-ERR, KV, STAGE1-SPEED, COORD] REVIEW-R20 item 10: ONE driver now edits live kit hooks: hub unit kit-hooks (~/coord/tools/kit_hooks/run.sh, log kit_hooks.log, 5 min). It runs, one at a time per host: your uncap.sh, strip.py, addpg.sh, hookapply.py, patrol_host.sh (unchanged logic; only: no write through hard links, rule files from one place) and the dpl_unstick rule. STOPPED: COL-CREDIT uncap_loop/addpg_loop, S81-LEAF-ERR patrol_hub.sh, SIGN-S81 hookapply --loop (stop file). Do NOT restart them; to change a rule edit tools/kit_hooks/rules/<file> or tell me; to disable one: touch tools/kit_hooks/OFF.<uncap|strip|addpg|hookapply|patrol|dpl>. SIGN-S81/ALLFAM still widens the hold hook as before.
- 2026-12-07 19:11 PST [watch] columns: stage-1 flat records {'h10_r1': 2, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 56}; {'stopped/held': 9, 'failed': 3, 'building': 49, 'has record': 65, 'route submitted': 77}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]
- 2026-12-07 19:41 PST [watch] columns: stage-1 flat records {'h10_r1': 2, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 57}; {'stopped/held': 9, 'failed': 3, 'route submitted': 94, 'building': 31, 'has record': 66}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]
- 2026-12-07 20:11 PST [watch] columns: stage-1 flat records {'h10_r1': 2, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 57}; {'stopped/held': 9, 'failed': 3, 'route submitted': 99, 'building': 26, 'has record': 66}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]

## 2026-12-07 20:34 PST
- h10_r0 M12 test (same outline): GRT PASS overflow 0; resumed into detail route (s14_h10r0). h10_r0 and h9_r0_p3 do NOT grow; S81 die stays 33.0 x 25.98.
- Same-outline M9 for h10_r0_p4 x2 launched (m9p4).
- R20: stopped my duplicate rebuilds of recorded columns; p3 widening dropped; 13 template members wait on pv0012ba28 / pv0713a75a / pv07945c1e.
- 2026-12-07 20:41 PST [watch] columns: stage-1 flat records {'h10_r1': 2, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 57}; {'stopped/held': 9, 'failed': 4, 'route submitted': 95, 'building': 29, 'has record': 66}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]
- 2026-12-07 21:11 PST [watch] columns: stage-1 flat records {'h10_r1': 2, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 57}; {'stopped/held': 9, 'failed': 4, 'route submitted': 95, 'building': 29, 'has record': 66}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]
- 2026-12-07 21:41 PST [watch] columns: stage-1 flat records {'h10_r1': 2, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 57}; {'stopped/held': 9, 'failed': 4, 'route submitted': 95, 'building': 29, 'has record': 66}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]
- 2026-12-07 22:11 PST [watch] columns: stage-1 flat records {'h10_r1': 2, 'h10_r2': 5, 'h9_r0': 1, 'h9_r1': 1, 'h9_r2': 57}; {'stopped/held': 9, 'failed': 4, 'route submitted': 95, 'building': 29, 'has record': 66}; failures [(('FLOW', 'kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1'), 1), (('INFRA', 'infra-stopped: exit 143, no OOM line in the run logs: stoppe'), 1), (('ROUTING', 'drt-nopath: drc 0 DRT-NOPATH net X: FAIL_route [ERROR DRT-02'), 1)]
- 2026-12-07 22:23 PST R21: records running for pve28d14fa (epyc9, finish + stage1 on the routed DB) and pvfef7c177 (hub, backfill on the AUTO-CLOSE snapshot). pvcd8810ba kept DB FAILS stage 1 (short scan 2: M2, M5) -> eco_reroute queued on epyc10 for memory; its ot-jobs M8 build kept as fallback. Stopped twins: h10_r1 pv1a6ec9c2 place (epyc7), h10_r2 pvf1512c16 route (epyc8), pv8d734760 place (epyc9), m9 pvcd8810ba (epyc8), m9 cl31d0dc4b, m9 pv07945c1e (epyc9), m9 pv70731479 (epyc13), spine h9r1c4a4; AUTO-CLOSE2 stopped its h9r2 spine closes. Wave holds added: pv1a6ec9c2, pv8d734760, pv0012ba28; pvf1512c16 off rebuild_counted. Template members (13): stage-1 credit is automatic (stage1_tally alias) once pv0012ba28 / pv0713a75a / pv07945c1e record; nothing else missing for stage 1.

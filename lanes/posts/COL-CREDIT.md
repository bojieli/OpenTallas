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

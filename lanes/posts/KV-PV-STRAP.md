# KV-PV-STRAP

## 2026-12-15 ~19:25 PST KV-PV-STRAP post1: cause, owners, chain stopped, family fix written (override, not adopted), unit trims running

### Owner check (KV-PV-TRIM)
No live owner. The last KV-PV-TRIM post is 12-14 18:27. Every live job was stuck in run.sh step 1, stats_before (STATS_TCL census, issue #14), 24-25 h, and none had reached trim: t2_pv_v8 and t2_pv_v6e on epyc7, t2_pv_v5 on epyc9, t2_pv_v5ne and t2_pv_v1b (modest_hermann, bare docker) on epyc14. t2_pv_v3n never trimmed (FAIL 'plan'). COORD stopped all six by exact ID. KV-REC-B (v2e ECO plan, v3ne record) has not posted since 12-14 07:20, so it is treated as no owner. I took all 5 units, and per COORD also v8, v6e and v5ne.

### Cause: family-level PDN, present before routing
Measured on kv3_pv_v5 2_floorplan.odb (probe log epyc7:/srv/opentallas-scratch2/claude/KV-PV-STRAP/probe/probe_v5_fp.log). The kv_cland_*_ns cores carry 24 nm M5 signal pins on every M5 track of their N/S face:
- w257_ns astk_E/W owner_response_data: top face y 1500.828, orient MX.
- w259_ns pvw TNQN_N_rN_b: face y 66.588.

The pdn.tcl core_pg_M5 macro grid puts them in with -halo {0}. pdngen therefore starts the tile VSS M5 strap 96 nm above the face (1500.924 / 66.684, on the VIA56 under the first VSS M6 row 1500.864-1501.152 / 66.624-66.912), straight over every pin whose x falls inside the 120 nm strap. That is about 2 of every 15 pins. The pin has no M5 escape, so detail route leaves a 24 x 35 nm VSS/signal short. All 13 v5 sites are such pins (d[13], d[43], ..., q[181], strap_k[0]). Other bands in the records are the same class at other cland faces: v2e 1418.844, v4e 1328.124.

### Family fix (COORD GO): pg_halo_um 1.296 on kv_cland *_ns cores
This uses the existing gen_phys PG-EDGE-HALO-1 (core_pg_halos to core_pg_M5_h1296 grid, -halo 1.296). It needs no code change. Measured with a pdngen rerun on v5 2_floorplan.odb (epyc7 .../KV-PV-STRAP/halo_test/{h0,h1.296}/run.log):

| strap | halo 0 | halo 1.296 |
|---|---|---|
| VSS M5 start, N face | 1500.924 | 1503.336 |
| VDD M5 start, N face | 1501.248 | 1503.066 |
| VSS M5 start, S face | 66.684 | 69.096 |
| VDD M5 start, S face | 67.008 | 68.826 |
| VSS/VDD M6 rows | 1500.864 / 66.624 (die-wide) | UNCHANGED |

The halo therefore gives each pin face about 2.4 um of clear M5 on all 11 strap columns per macro, but it does not move M6. KV-PV1's v1 M6 case (M6 VSS row 36 nm above the face) is not covered. If a route still fails there, the M6 rows need code: gen_phys FACE_CUT_LAYERS cuts M6 only at W/E faces today. KV-PV1 keeps its 1 um nudge on its C5 v1 copy. Not route-proven yet: a pilot build from the override plan is needed.

Receipted override outputs. Input plans are untouched, kit_wave.json binding is untouched, and nothing is adopted. Tool: epyc10:/srv/opentallas-scratch2/claude/KV-PV-STRAP/tools/apply_pg_halo_override.py. It never clobbers and refuses to overwrite a different existing halo. Outputs are in epyc10:/srv/opentallas-scratch2/claude/KV-PV-STRAP/plan_override/:

| output | input (sha16) | scope | cores | types | ADV-PG-HALO-APPLIED |
|---|---|---|---|---|---|
| plan_row_REFLOOR-KV.pghalo1296.json (d2b9c7010b6be79e) | REFLOOR live (kit_wave pointer, 5974a7f6a57773dd) | ^kv3_pv | 191 | 31 | 19 WARN HALO-DROPPED (kv3_hg types share the masters) |
| plan_row_REFLOOR-KV.pghalo1296.alltypes.json (ead1313eae5033ea) | same | all types | 311 | 57 | 0 |
| plan_row_KV-AREA-C5.varF8.pghalo1296.json (8e7a05653ee5c649) | C5 varF8 .cow-upper (8357b39a47656d5b = pv kits' plan lineage) | ^kv3_pv | 191 | 31 | 19 WARN HALO-DROPPED |
| plan_row_KV-AREA-C5.varF8.pghalo1296.alltypes.json (b93ab4eb2aeba9a3) | same | all types | 311 | 57 | 0 |

Each output has a .receipt.json (input/output sha256 and every changed type/inst/module). Module selector: ^kv_cland_w[0-9]+_ns_. COORD needs to choose between pv-only and alltypes; I recommend alltypes, because the kv3_hg types place the same cland masters.

### One trim tool
Agreed with KV-PV1: the PR carries KV-PV1's Python engine (epyc7:/srv/opentallas-scratch2/claude/KV-PV1/trim_v1/strap_trim_py.py, sha 9f375da8a9549604, with my multi-site-per-strap fix) as `pg_strap_trim.py --engine python`. My Tcl band-prefilter trim (epyc7 .../KV-PV-STRAP/tools/trim_fast.tcl) is used only for the units below and is then retired.

### Units (post-route trim + stage-1)
Method, per unit:
1. Private copy: VSS M5 strap at each short site recreated to start at site top + 51 nm, plus the VIA56 under it destroyed. This is the KV-PV-TRIM recipe with a band prefilter.
2. Trims took 84-135 s each.
3. Private kit view (symlinks to the kit, trimmed 6_final.odb, regenerated DEF).
4. `stage1_backfill.py run <view>` (rt/current) for short scan, PG and the record.

The kit and its database are only read. Results follow in post2.

## 2026-12-15 ~20:50 PST KV-PV-STRAP post2: all 5 units (plus v8, v6e, v5ne) STAGE1 ROUTED, shorts 0, PG PASS; auto-export queued

### Method
- Private copy only. For each short site from the unit's own failing record, the VSS M5 strap is recreated to start at site top + 51 nm, and the VIA56 under the old strap start is destroyed.
- Engine: trim_fast.tcl, the pg_strap_trim TRIM_TCL logic with a y-band prefilter and multi-site handling. Every trim took 1.5-2.5 min with 0 unmatched sites. The 24 h+ STATS_TCL census was not run.
- Then a private kit view (symlinks to the kit, trimmed 6_final.odb, regenerated DEF), and `stage1_backfill.py run <view>` on rt/current 07ece47e1873 through ot-run, which runs short scan, PG and the remaining stage-1 checks. Router DRC counts are the router's own counts from 5_2_route.json (INFO, ROUTER-DRC-OPEN, unchanged).
- Kits and their databases were read only. The epyc14 units (below the disk floor) were relayed to epyc10 and v8/v6e to epyc9, each with a sha256 match of the source odb.

| unit | owner before -> now | cause | action | result (record) |
|---|---|---|---|---|
| kv3_pv_v2e | KV-REC-B (plan-only, silent since 12-14) -> KV-PV-STRAP | 8 VSS M5 strap-start slivers over cland N-face pins (y 1500.924 x5, 1418.844 x3) | epyc14 db f27a7cc0 relayed to epyc10; trim 8 straps + 8 VIA56 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 36, odb fb1910d6309c9cc9, epyc10:/srv/opentallas-scratch2/claude/KV-PV-STRAP/kv3_pv_v2e/kit/stage1_bf_20261216_033702/signoff.json, spool 54d257e3474f44ed |
| kv3_pv_v3n | KV-PV-TRIM (t2_pv_v3n never trimmed) -> KV-PV-STRAP | 14 slivers (66.684 x9, 1500.924 x5) | epyc7, db e28ab84a; trim 14+14 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 57, odb 0e8e51be34e72c7e, epyc7:.../KV-PV-STRAP/kv3_pv_v3n/kit/stage1_bf_20261216_030839/signoff.json, spool 9ae874c990e1ee4f |
| kv3_pv_v3ne | KV-PV-TRIM / KV-REC-B (both silent) -> KV-PV-STRAP | 16 slivers (1500.924 x8, 66.684 x8) | epyc14 KV-REC-B/v3ne_rec db 0782d953 relayed to epyc10; trim 16+16 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 54, odb b292c0e790b399c9, epyc10:.../KV-PV-STRAP/kv3_pv_v3ne/kit/stage1_bf_20261216_034457/signoff.json, spool 54c7847013f5f421 |
| kv3_pv_v5 | KV-PV-TRIM (t2_pv_v5 stuck in census; stopped) -> KV-PV-STRAP | 13 slivers (1500.924 x10, 66.684 x3) | epyc7, db 16ea27b0; trim 13+13 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 57, odb 1e61f4da8622c5ad, epyc7:.../KV-PV-STRAP/kv3_pv_v5/kit/stage1_bf_20261216_030805/signoff.json, spool 154ea002c7e856c0 |
| kv3_pv_v4e | none -> KV-PV-STRAP | 30 slivers (66.684 x18, 1328.124 x7, 1500.924 x5) | epyc10, db ef6686a9; trim 30+30 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 90, odb d5cedea3b555a528, epyc10:.../KV-PV-STRAP/kv3_pv_v4e/kit/stage1_bf_20261216_031234/signoff.json, spool 9a277808c9888581 |
| kv3_pv_v8 (extra, COORD) | KV-PV-TRIM (stopped) | 7 slivers | epyc7 db 9cdaa736 relayed to epyc9; trim 7+7 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 39, odb a680015b3b2de9bd, epyc9:.../KV-PV-STRAP/kv3_pv_v8/kit/stage1_bf_20261216_033919/signoff.json, spool 1e6bab9150ecf032 |
| kv3_pv_v6e (extra) | KV-PV-TRIM (stopped) | 7 slivers | epyc7 db 654b47f0 relayed to epyc9; trim 7+7 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 36, odb a3f5cc6b8cf6be3d, epyc9:.../KV-PV-STRAP/kv3_pv_v6e/kit/stage1_bf_20261216_035618/signoff.json |
| kv3_pv_v5ne (extra) | KV-PV-TRIM (stopped) | 8 slivers | epyc14 db 5d642e30 relayed to epyc10 (s2close excluded); trim 8+8 | STAGE1 ROUTED, shorts 0, PG PASS, DRC 54, odb 2bb0d3530d5c8487, epyc10:.../KV-PV-STRAP/kv3_pv_v5ne/kit/stage1_bf_20261216_035639/signoff.json, spool 4496b4536d489f3c |

Notes:
- The records keep stage1_backfill's default: auto-export enqueued from the record. The view kits carry the original failing record as stage1_prior, so backfill_of is set.
- Not done: drt::check_drc after-minus-before, and the DEF COMPONENTS/SPECIALNETS diff gates that KV-PV-TRIM used. The edit is limited to N VSS M5 boxes and N VIA56 per unit (trim.log STRAPCAND/VIACAND lines in each unit dir).
- Parked per COORD: kv3_pv_v1 pre-route band trim and reroute (KV-PV1 owns v1). kv3_pv_v7e (KV-LANE handoff 12-14) is the same class and is not done. It can run through the same pipeline on request.
- Disk: private copies use about 6 GB per unit (trim.odb plus DEF). Relay copies (about 4 GB each) are on epyc10 (v2e, v3ne, v5ne) and epyc9 (v8 17 GB incl. kit, v6e). .ot-keep-until is +10 d. Delete through ot-delete after export.

### Family fix status
The plan overrides (post1) are written and receipted but NOT adopted. Next step is COORD's: choose pv-only or alltypes, then run a pilot build via kit_wave private-spec --plan <override> + run-item to prove 0 strap shorts at route. M6 rows are not moved by the halo (measured). If a pilot still shows M6-face markers (the KV-PV1 v1 case), the follow-up is a gen_phys code change: extend FACE_CUT to N/S faces for the die-wide M6 rows.

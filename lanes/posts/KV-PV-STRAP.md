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

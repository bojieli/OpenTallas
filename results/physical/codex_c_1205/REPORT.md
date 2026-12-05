# CODEX-C — kv3_hgi direct strip assembly fails the physical interface check

The west and east strips cannot be dropped directly into die-plan candidate f506a741cd03. This is a static geometry result from the routed strip LEFs and a copy-on-write plan. Both kv3_hgi instances have the same failure after accounting for the MY mirror. No complete-type route was attempted.

| External payload per instance | Required type face | Pilot face | Outside planned y window |
|---|---|---|---:|
| tN, 1,559 bits | W | E | 33 / 1,559 |
| ft6, 1,056 bits | W | W | 1,056 / 1,056 |

The plan's port face refers to the source. For the R0 instance, hg_WS_0 ends at x = 3291.84 µm, exactly where hgi_WS_0 begins. For the MY instance, hg_ES_0 begins at x = 8441.28 µm, exactly where hgi_ES_0 ends. Both tN and ft6 originate in that abutting hg. Payload counts exclude epoch and sideband signals. The west ft6 payload centers span y = 1173.672–1376.616 µm against the allowed 71.8096–354.1595 µm. The tN centers span 1175.304–1474.824 µm against 1051.7698–1468.6102 µm. The y-window test gives the strip credit for any rectangle intersecting the window and does not require exact bit alignment. Parent routing could connect noncoincident pins, at a cost that has yet to be measured.

On the inside faces all 1,559 routed east a_bt outputs and all 1,057 routed west b_ft6 outputs cover the matching bit, M4 layer and column-plan y coordinate. On the east face of column D, the routed east pilot has no signal pin at any of the 99 additional a_be / a_ft0 / a_ft2 / a_ft5 sites (32 / 2 / 49 / 16). The sealed R5f bind instantiates six clock landings. The two pilots contain the two large hard landings. These site counts do not establish whole-interface coverage, end-to-end equivalence or merged parent DRC.

## Shortest dependency chain I would test

1. Resolve external feed ownership on the existing KV-DIEPLAN row before routing another strip. Retain the four inner columns' matching bit sites. In tools/die_plan/rows_kv_hgstrip.py, reserve west-side area for tN, eN and ft6 capture at the actual hg boundary, plus an internal registered corridor for captured data headed to column D. Widen the row if required. Generate actual boundary bit sites from the plan, including epochs, clocks, reset and status. Validate the two placed orientations, top-level pin access, clock taps, <=405 µm stage reach and full-shape per-layer track capacity. Reprice added data and control cycles in the die LAT table and tools/uarch_model.py. This is a proposed partition, with no measured rate or area penalty yet.
2. Reuse the KV-DIEPLAN row-gate work. Gate D1 already passed G0 with zero errors. Its PRE still records four findings: four reset references under one LANDREMAP finding, clk_t70 offset coverage, and two START-SETTLE findings. Its R8 refresh fails because pv_v_pads sees two members where it expects one. Measure the successor with tools/die_plan/row_gate.py: G0, zero new PRE failures, strict bind, complete R8/LAT receipt with zero unobserved lanes. Relevant tools are rows_start_settle.py, tap_offset_cover.py, landing_remap.py and physical/die_plan/qwen_kvsys/r8/kv_pv_v_pads.py. Reuse the other lane's passing successor when available.
3. In physical/die_plan/qwen_kvsys/tiles/gen_hgland.py and gen_hgland_w.py, implement the endpoint placement and the remaining soft landings, START and collection logic. Take the actual bound RTL as the oracle. Bench payloads, epochs, reset release, first valid, ready and fault cycle-by-cycle, including differing WEST/EAST START legs. Use the two strip generators' tests and a dropped-stage or swapped-bit mutant. Refresh column kits from gen_hgcol.py and gen_hgcol_even.py wherever the measured interface or timing requires it. Qualify the odd and both even column variants before claiming parent readiness.
4. Harden the full-size strips and columns using physical/die_plan/qwen_kvsys/cores/harden/gen_core_kit_kv.py. Measure routed TT setup and FF hold, including boundary paths at the parent. Compose the two strips with A=ea, B=o, C=ec, D=o and the registered corridor in the kv3_hgi parent. Run full detailed route and export LEF, corner libs, routed database and layout. Require TT setup >= -42 ps, FF hold >= 0 ps, exact router DRC key = 0 in 5_2_route.json, plus a fresh drt::check_drc on 6_final.odb reported beside it. Run tools/die_plan/merged_gds_drc.py with all actual hard views and only the permitted empty ROMs. Require zero new merged markers.

The single riskiest assumption is that a full-width registered path from west capture to D fits beside the columns and meets routed setup and hold with an exact cycle contract. Falsify it on one production-width corridor with actual end pin sites and obstacles before spending a complete-type route. The current row is 1,494.72 µm wide. Dividing this width by 405 µm gives four spans for an edge-to-edge crossing, a geometry bound only. Extract the actual path length and existing pipeline ranks before pricing additional cycles.

## Reproduction

Run check_strip_faces.py with the east routed LEF, hgcol_o/pins_o.json, west routed LEF, kv3_hgcol_ea/pins.json and gate_d1_ports.json in that order. strip_faces.json records the input paths and hashes. gate_d1_ports.json is the port/instance subset of the identified plan on epyc10. The two unit tests cover swapped pins, incompatible routing layers, an empty expected site, a mirrored destination and an out-of-window bus. Strip DRC results and provenance are in strip_drc.json. Equivalence remains pending.

| Strip input | Router DRC | Fresh final ODB markers | TT setup (ps) | FF hold qualified / raw (ps) |
|---|---:|---:|---:|---:|
| east | 0 | 195 | -11.93 | +0.56 / +0.56 |
| west | 0 | 26 | +205.75 | +18.68 / −21.34 |

Timing is from the existing kit sign-off records. West raw hold includes the strap input path deferred to parent STA. The independent checks used OpenROAD read_db followed by drt::check_drc -output_file on each final database. West's existing merged verdict reports zero new markers and 21,383 baseline markers. CODEX-C did not run east or parent merged DRC.

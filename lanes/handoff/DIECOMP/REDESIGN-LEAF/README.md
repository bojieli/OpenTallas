# S81 leaf redesign inputs

The active G2g event is 33aebeb712. Both proposed comparison types, ot_s81sl_leaf__t27 and ot_s81sl_leaf__t42, have zero feed-through slots, the same 27 hard-core instances and 597-bit input and 668-bit output words. The current G2g boundary uses the north face (M7/M5). LC v4 proposes an M4/M6 west face and one clock port. Keep the north-facing G2g form as the control and use the west-face geometry for the compiler-generated abutment experiment.

- [Entire G2g leaf census](g2g_leaf_census.json) accounts for 80 leaf slots, 248,244 feed-through bit-crossings and 1,423,650 feed-through bit-stages. It lists authored lane stage-2 patterns by type. Compare to mapped connectivity before inferring loss of local ownership.
- [G2g inventory](g2g_leaf_inventory.json) records the current types, actual attached LEF and TT Liberty bytes, exact core instance identities, defines and station-bank counts. The attachments still need signed-record identities and multi-view reconciliation before a physical compiler pass consumes them. KV leaf t2 has 184 memory contents and remains distinct.
- [LC v4 plan](lc_v4.json) and [viewed render](lc_v4.png) give the optional floorplan hint. The sketch is 1,442.88 × 1,226.88 µm with a 222.48 µm macro-free court and a modeled maximum 302.4 µm across eight zero-stage links. Extract actual transformed pins and arc budgets before using the hint to split a word.
- [Routing calibration](routing_demand_calibration.json) and [directional bins](routing_demand_bins_25um.tsv) give three controlled comparisons for DIECOMP T4. Each arm identifies and hashes the underlying log and congestion marker report. The log totals and marker sums have distinct columns.

| Control and structural arm | Existing GRT result | Demand model check |
| --- | --- | --- |
| t74 court, paired flow through GRT | 10,000 → 2,412 overflow | Lane-corner hot spot clears. The largest remaining vertical bin stays at (725, 350) µm and changes from 1,350 to 1,124. The 17.28 µm VN-A/VN-B gap served an LPAD data repeater corridor. |
| t60 face strip, paired flow through GRT | 45,514 → 13,798 overflow | The largest vertical bin moves from (0, 800) to (250, 950) µm. Narrowing the VE-M/VE-S channel moves demand inside the block. |
| t75 court, place-DB GRT with clocks excluded | 6,822 → 672 overflow | The largest vertical bin moves from (1,025, 375) to (625, 350) µm. Keep this mode distinct in calibration. |

The inherited [t74 court2 first full GRT pass](court2_first_pass.json) reports 651 overflow after enlarging the VN-A/VN-B gap to about 69 µm. The result remains above the 500 probe threshold.

Reproduce the existing controls and hotspot movement before using the estimator to size a new tile. The inherited t60 strip2 arm stopped in global placement when a moved macro overlapped a planned soft-bank allocation. Regenerate the allocation from mapped lane identities when a core moves, as well as reset seats, clock taps and pin access.

## Contracts to generate and prove

1. Keep the leaf compute tile free of foreign feed-throughs. Generate separate vertical, horizontal, crossing and turn/entry tiles from the same logical dataflow as G2g. Preserve bus word ordering and co-traveling valid bits. Assign transport capacity using calibrated demand. Alternative transport widths and the area estimate need assembled measurements.
2. Derive hard-lane stage ownership from mapped connectivity before allocating geometry. The paid G2f t2 witness recovered every bit of lane 8 at each of three existing stages and all 256 hard-lane ports. Its control showed 2,048 foreign-lane connections across eight lanes. Use these as a regression. The existing OT_S81SL_VP_SRAMREG define already appears on both G2g controls and registers the request side. Separately prove a response stage that keeps read data, valid and tags aligned and exposes its lag to the schedule.
3. Generate the intra-tile clock tree and full-cycle reset relay plan together. An existing propagated t27 report shows −199.5 ps WNS and 35 endpoints below −42 ps, with reset the dominant class. Track latch-to-relay half-cycle paths and LPAD data separately. [Exact G2g t24 placement](g2g_t24_exact_visual.json) shows a distinct 866.16 µm LPAD-to-VP reset path and an 855 µm LPAD landing data path. Require same-ODB view evidence for VN-Y EOL, lane C M5 spacing and macro-port hold.
4. The three archived full SU simulations passed even though the mutant elaborates and inserts u_cst_vni.gd.lv. AutoLoop must record that consumer as UNOBSERVED. The [VNI transport receipt](vni_transport_receipt.json) checks the production station with all 651 data bits and four valid bits. Depths 0 and 1 passed and the late-valid control failed on the first transfer. Drive known VP→VN commands and assert downstream operation and arrival order to close the consumer mutation obligation.
5. Use the unchanged-boundary t27 control and one compiler-generated LC representative before applying the family. Compare mapped station ownership, independently viewed native placement, GRT overflow, propagated TT setup against −42 ps at 833 ps, FF hold, zero DRC and antenna, equivalence and exported views.

The compiler candidate remains provisional pending the LC generator, exact schedule consumer and one-clock/registered-reset contracts. This evidence package changes no kit, route, release or live wave state.

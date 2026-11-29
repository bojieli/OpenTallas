# FABLE-TOOLING: what to build so the recurring classes stop recurring

Written 2026-11-28 about 23:10 PST. Read-only review: nothing launched, posted or committed.

## 0. Verdict

Three findings carry most of the answer.

1. **Most of what we call "reach" is under-buffering.** The 405 um hop rule matches wires buffered for slew. The t12 "-385 ps over 760 um" path was measured before any setup repair ran, at 1.41 ps/um. A delay-driven rebuffer on the same wire model should give about 0.5 ps/um (inferred, not yet measured).
2. **The timing loop cannot move the cells that matter.** In leaf t12, 188,143 of 320,019 instances are fixed, and the movable area is 0.6 % of the die. Timing-driven placement reported the same worst slack (-525.6 ps) at both passes.
3. **OpenROAD in our image has no retiming, no useful skew and no per-net layer range.** These are real gaps. But the highest return is a small set of post-placement passes over OpenDB and OpenSTA that replace plan coordinates, not a retiming engine.

So the order is: run the stock repair we already have and judge only after it; replace seat coordinates with a stage balancer; then reset tree, tap assignment, and two small OpenROAD patches.

PILOT-TOOLPLACE (started 22:43) is already running a stock-tools arm on leaf t12 and t27. Section 5 gives it exact settings and the three other lanes to run beside it.

## 1. Evidence: measured and inferred

### 1.1 Measured tonight

Tool versions (docker `openroad/orfs:asap7lock` on epyc7):

| Item | Value |
|---|---|
| OpenROAD | 26Q3-1510-g6cb3f2b704 |
| yosys | 0.67 |
| Patched images already on epyc7 | `opentallas/orfs:asap7lock-grtT1`, `-grtT2`, `-grtT3`, `-grtoff` |
| OpenROAD source in the image | none (binaries only, under `/OpenROAD-flow-scripts/tools/install`) |

Leaf t12 kit on plan c085, epyc7:
`/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-PROBE/ot_s81sl_leaf__t12_1127180132/gen/ot_s81sl_leaf__t12`

| What | Measured | Source |
|---|---|---|
| Instances | 320,019 total; 188,143 fixed; 103,519 movable | `3_3_place_gp.log` GPL-0006/7/8 |
| Area | fixed 654,706 um2; movable 8,276 um2 (0.608 % movable utilisation) | same log, GPL-0017/18, OT_GPL_SPARSE |
| Hand-seated flops | 4,182 pin registers and 15,697 ft stations placed FIRM | same log, line 34 (OT_FACE_FLOPS) |
| Timing-driven placement | worst slack -525.6 ps at pass 1 and again at pass 2; repair_design added 45.57 % area | GPL-0106, GPL-0107 |
| Placement repair | 40,684 slew violations, 40,733 buffers inserted | `3_4_place_resized.log` RSZ-0034/38 |
| Port buffering blocked | at least 1,001 "RSZ-0085 Input ft0_i[..] can't be buffered due to dont-touch fanout u_hdly_..." lines | `3_3_place_gp.log` (count may be capped by the log) |
| Clock | 142 tap ports, 306 clock nets, one CTS tree per tap; clk_t5 keeps 1,467 sinks over the 1,000 cap | `4_1_cts.log` lines 53-78 |
| Tap delay chain | 11 BUFx4 in series (245 ps) ahead of the clk_t70 tree root; insertion 426 ps | `4_cts_final.rpt` line 1312 on |
| Report stage | CTS report is before any setup or hold repair | `config.mk`: `SKIP_CTS_REPAIR_TIMING = 1` |

Effective t12 settings (`config.mk`): `SKIP_CTS_REPAIR_TIMING = 1`, `SKIP_LAST_GASP = 1`, `SETUP_SLACK_MARGIN = 0`, `HOLD_SLACK_MARGIN = 5`, `ENABLE_RESISTANCE_AWARE = 0` with `MAX_ROUTING_LAYER = M8`, `CTS_ARGS = -sink_clustering_enable -repair_clock_nets -apply_ndr none`, `SLEW_MARGIN = 50`, `CAP_MARGIN = 20`, `PLACE_DENSITY = 0.25`, `OT_MAXWIRE_UM = 100`, `OT_TT_SETUP_REPAIR = both`, RVT libraries only. Kit wire model (`setRC_rcx.tcl`): signal 28.8 ohm/um and 0.140 fF/um; M6 11.9 ohm/um; M7 12.5 ohm/um.

The -385 ps path (`4_cts_final.rpt` lines 1312-1478), xsw2_q to x_qd_q[243]:

- Data path 1,070 ps: clk-to-Q 72 ps, one OA21 (51 ps), 13 repeaters (12 BUFx6f, 1 BUFx16f).
- Six repeater nets carry 20-33 fF each, which is 145-240 um per segment at 0.140 fF/um. Input slews on those are 101-271 ps.
- Two repeater pairs sit back to back on 1.2-1.3 fF nets (place155746 to place155745, place155743 to place155742). Each pair costs about 52-56 ps for no distance.
- Launch and capture clock arrivals differ by 19 ps. Skew is not the cause.

The -635 ps path (same report, lines 1121-1266), lpad_leafdn_i0.q[0] to u_rr rst_n[13] RESETN:

- Recovery check. 13 buffers, 1,400 ps.
- The last stage is a BUFx3 driving 68.8 fF; slew at the endpoint is 1,073.7 ps against a 320 ps limit. The report lists 100 max-slew violations.
- From the S81-INT-R3-T12 post: fanout 62, bbox 2,090 um, every lpad q seat at one plan point (694.6, 950.4).

OpenROAD capability checks (help listing, command namespaces and binary strings):

| Capability | Present? |
|---|---|
| Register retiming command | No. The only retime strings in the binary are ABC's own help text |
| Useful skew | No command, no strings |
| Per-net layer range | No Tcl command. `set_routing_layers` takes only `-signal` and `-clock` |
| `repair_timing -sequence`, `-phases`, `-skip_last_gasp`, `-skip_vt_swap`, `-max_repairs_per_pass` | Yes |
| `rsz::fully_rebuffer`, `rsz::rebuffer_net`, `rsz::repair_setup_pin` | Yes (signatures not read) |
| `global_route -resistance_aware -critical_nets_percentage -res_aware_nets_percentage` | Yes |
| `create_ndr`, `assign_ndr -net` | Yes |
| CTS `-sink_clustering_size`, `-sink_clustering_max_diameter`, `-sink_clustering_levels`, `-balance_levels`, `-obstruction_aware`, `-distance_between_buffers`, `-macro_clustering_size` | Yes |
| `global_placement -timing_driven_net_weight_max`, `-timing_driven_nets_percentage`, `-virtual_cts`, `-routability_use_grt`, `-enable_routing_congestion` | Yes |
| `cluster_flops`, `insert_buffer -location`, `place_inst` | Yes |
| yosys `abc -dff`; ORFS `SYNTH_RETIME_MODULES` with `abc_retime.script` | Yes. ORFS documents it as experimental, not SDC-aware, with no equivalence check |
| ASAP7 LVT and SLVT libraries | In the image. ORFS selects them with `ASAP7_USE_VT`; our kits load RVT only |

### 1.2 Taken from lane posts (not re-measured by me)

- KV: zero-stage legs 771-878 um, ingress -1.06 ns, route demand peak 1.6-6.0, 0 of 83 unsigned types GOOD (REVIEW-NOW-KV 22:15).
- KV landing: 52 of 52 placed landing types fail -42 ps, worst -159 to -1,077 (CLASSES.tsv C-LAND-REACH).
- t27 one tap with 8,988 sinks; kv_leaf t3 4,485 and -917 ps (REVIEW-NOW-S81-LEAF 22:22).
- Clock landings obstructed: S81 101 of 403 types, KV 55 of 93, QC 9 of 130, HEAD 6 of 27 (PROP-CLKLAND 22:22).
- KV pc: repeaters placed over hard macros, then legalised 225-258 um away, on 19 of 24 types (C-REPAIR-BUF-OVER-MACRO).
- The t12 760 um leg is partly structural: one 668-bit first station `u_ist_leafup_o0_0` merges several sources and is seated at the lpad end (S81-INT-R3-T31 22:27). That post also says the "single driver flop" reading was not checked against the placed DB.

### 1.3 Inferred (needs the pilot to confirm)

- **Delay-optimal buffering figure.** From the report's own cell delays (BUFx6f about 22 ps unloaded, about 1.3 kohm drive) and the kit RC, the optimal repeater pitch is about 120 um and the delay about 0.50 ps/um. With routed capacitance 1.4x higher (the factor `tt_setup_repair.tcl` records), about 0.6 ps/um.
- **The xsw2 path should close without a new stage.** 760 um at 0.5-0.6 ps/um is 380-460 ps, plus 72 and 51 and a fan-out stage, against 757 ps available. Expected slack +100 to +200 ps. On M6/M7 the wire term falls by about a third.
- **The 405 um rule encodes slew-driven buffering.** 757 ps at the measured 1.41 ps/um is 537 um. At 0.5-0.6 ps/um the same budget is 1,250-1,500 um. If the pilot confirms this, a large part of C-LEG405 and C-LAND-REACH is a buffering artefact.
- **The reset path does need structure.** 1.5 mm with 62 loads cannot make one cycle with margin even at 0.5 ps/um. It needs relays at the load clusters or one more stage.
- I did not confirm whether `repair_timing -setup` in this build works on recovery endpoints.

## 2. Class to root cause

CLASSES.tsv has 268 rows: 158 DESIGN rows (85 distinct ids, 141 rows open) and 109 PROCESS rows (77 distinct ids). The task's "about 236" matches the open rows. The table covers the DESIGN ids with the largest mapped counts; counts are the table's `mapped_count` summed over dies.

Root-cause tags: SEAT = hand-seated construct; TOOL = missing tool capability; FLOW = flow setting; ARCH = architecture, RTL or floorplan; VIEW = abstract, PG or DRC view.

| Class | Count | Root cause | Evidence | Removed by |
|---|---|---|---|---|
| C-FT-CROSSES-CORE | 401 | SEAT. ft stations and routes fixed on plan lines that cross hard cores | PROP-FTCROSS: fix is another generator flag, default off | T1, T6 |
| C-STREET | 303 | ARCH (floorplan channel width), amplified by SEAT: station columns and leaf attach points pile into one street | PROP-STREET: hd_spn 1,698 bits on 699 tracks, all on one leaf attach | T1 partly; floorplan work stays |
| C-VIEW-OBS-PIN-ABUT | 216 | VIEW | one base view, 216 col types | none of this tooling |
| C-FWDCLK-WRONG-TAP, C-FWDCLK-PHASE-BALANCE | 220 | SEAT + TOOL. Export tap chosen by static distance; branch insertion not balanced against the data launch tap | 53 of 69 KV buses outside the receiver window, 176 ps spread from 3-10 buffer levels | T3 |
| C-LEG405 (+SRC-NOT-AT-LEAF) | 115 | FLOW first (slew-driven buffering, verdict before repair), then SEAT (merged or badly sited first station), then ARCH for true over-length legs | section 1.1 path; T31 post; KV 771-878 um zero-stage | T0, T1, T7 |
| C-RST-RELAY-REACH | 107 | SEAT + TOOL. Relay seats at one plan point; no reset tree synthesis; static check reads 0 where placed data fails | t12 path; "RSTREACH count of 0 is wrong on placed data" | T2 |
| C-LAND-REACH | 59 | SEAT (landing ring FIRM at the face, capture inland) + FLOW (buffering) | KV 52 of 52 fail at place | T0, T1, T6 |
| C-TAP-REACH, C-TAP-LOAD | 94 | SEAT. Tap sites and sink bins come from the plan or an older placement, not this placement | clk_t5 1,467 over cap "no tap with room within 200 um"; t27 8,988 | T3 |
| C-FILL-RULE-STRUCTURAL | 45 | VIEW | | none |
| C-PIN-REG-REACH | 34 | SEAT. Pin registers FIRM at faces, first logic elsewhere | 1,338 signal ports without a flop within 2 buffers (t12) | T1 |
| C-GPL-TD-INFLATION, C-TDREPAIR-REGION-MEAN, C-GPL-POSTTD-TAIL-SPARSE, C-GPLTD-DROPS-LOGIC-CLUSTER | 35 | FLOW + TOOL. Timing-driven repair fires on an unspread placement; the trigger reads the mean overflow over tiny regions; our wrappers stack on `global_placement` | `gpl_td.tcl` header; t12 +45.57 % | T0, P1 patch |
| C-CLKSITE-LANDPIN, C-CLK-LAND-OBS, C-MACRO-TAP-LEGAL | 47 | SEAT. Landing coordinates chosen without the macro map | PROP-CLKLAND census | T3 |
| C-DIECLOCK-PHASE-BIND, C-DIECLOCK-TRUNK-UNPINNED | 27 | ARCH (die clock), HEAD only | | none here |
| C-RELAY-SEAT, -KEYMISS, C-RELAY-NEARCORE | 53 | SEAT. Seats keyed by name or number go stale on re-floor | "row left over from an older solve seats it far from its source" (`rst_reach_construct.py` header) | T1, T2 |
| C-PARENT-SEAM-HOLD, C-PIN-ENTRY-HOLD, C-XTAP-HOLD, C-HOLDCHAIN-NET-NOT-DNT, C-PMA-PORT-HOLD | 41 | FLOW + SEAT. Pre-built hold chains marked don't-touch block port buffering; launch and capture on different tap trees | RSZ-0085 count; 462 cross-tap reg-to-macro pairs on t12 | T0, T3 |
| C-FSTART-HALFCYCLE, C-START-RAWRST-SETUP, C-RST-TAP-REPOINT, C-RESET-SEAM-ORDER, C-RST-WAVEFRONT-UNPINNED, C-START-SETTLE-BOOT-ORDER | 34 | SEAT + ARCH. Reset copies seated for an older floorplan; half-cycle reset launch | KV sys_c FSTART -310, reset 684 sinks | T2, T8 |
| C-REPAIR-BUF-OVER-MACRO | 19 | TOOL. The resizer places repeaters at Steiner points regardless of macros | 19 of 24 KV pc types, 225-258 um displacement | P2 patch |
| C-LOGIC-PILE, C-BANK-PILE, C-ISTATION-ORDER, C-ISTATION-PACKED-DELAY, C-STATION-BIT-SCRAMBLE, C-CS-BANK-UNSEATED, C-FENCE-GEOM-ILLEGAL, C-FIXEDSITE-FIRM-OVERLAP, C-STATION-OUTSIDE-OUTLINE, C-RESERVED-POCKET, C-PERBIT-STATION-MODEL-GAP | about 60 | SEAT. Each is a defect of the seating tables themselves: order, packing, overlap, off-outline | class texts | T1 (the tables go away) |
| C-HIFANOUT-SELECT | 3 | FLOW first, RTL second. The t12 instance is the xsw2 path above | section 1.1 | T0; SELREP define if still short |
| C-OVERSIZE, C-CELLCAP-NATIVE, C-PV1N-SPLIT, C-CONE-DEPTH, C-PC-PHY-INGRESS | about 16 | ARCH or RTL | 589k cells over the 400k cap; ingress -1.06 ns | split or re-pipeline in RTL; T7 for wire-only cones |
| C-PIN-TRACK-PG, C-STRAP-REACH, C-CA-FARSTRAP-UNSEEN, C-VIEW-*, C-POROUS-VIEW-EOL-STALL | about 30 | VIEW | | none |

Tally of the 85 DESIGN ids by primary cause (my reading of each row, so approximate):

| Primary cause | Distinct ids | Share of mapped count |
|---|---|---|
| SEAT (stations, relays, pins, landings) | about 22 | about 700 |
| SEAT, clock taps and landings | about 14 | about 400 |
| SEAT + TOOL, reset | about 8 | about 145 |
| FLOW or TOOL behaviour | about 14 | about 120 |
| ARCH, RTL, floorplan | about 11 | about 340 (303 is C-STREET) |
| VIEW, PG, DRC | about 10 | about 310 |
| Other | about 6 | small |

About 44 of 85 ids come from coordinates chosen outside the timing loop. That is the owner's point, and the table supports it.

## 3. What OpenROAD and ORFS already give us

Each item gives the exact setting. "Expect" lines are inferred unless marked measured.

**3.1 Setup repair before judging.** Every kit runs CTS with `SKIP_CTS_REPAIR_TIMING = 1`, and the GRT repair runs in an FF-only session (`tt_setup_repair.tcl` header: "TT setup is measured, never optimised"). The custom TT step exists but reviews read the pre-repair CTS report.

- Keep the TT step, make it unconditional, and take CTS verdicts only from the DB it writes.
- In that step use: `repair_timing -setup -setup_margin 20 -repair_tns 100 -max_buffer_percent 100 -verbose`. Drop `-skip_last_gasp` (we set `SKIP_LAST_GASP = 1` everywhere). The step currently calls `-setup_margin $mg -repair_tns 100 -skip_last_gasp -max_iterations $n`.
- Run `repair_design -slew_margin 50 -cap_margin 20` first in the same TT session (`OT_TT_SETUP_DESIGN=1` already exists). The reset net with a 1,074 ps slew shows CTS-stage sink re-pointing is never re-repaired.
- `-sequence` exists. ORFS itself calls `-sequence "vt_swap reroute"`. The binary contains moves named buffer, unbuffer, size_up, size_down, swap, clone, split, vt_swap, reroute. Validate the keyword list on a loaded design before fixing a string; I could not without a design.
- For the long-wire set, call the rebuffer entry points directly: `rsz::fully_rebuffer` and `rsz::rebuffer_net` are present. Read their signatures first.
- Expect: LEG405 and HIFANOUT verdicts on wire-dominated paths improve by hundreds of ps; some stop being failures.

**3.2 Layer use for long nets.** No per-net layer range exists (measured). What exists:

- `global_route -resistance_aware -res_aware_nets_percentage P -critical_nets_percentage P`. We set `ENABLE_RESISTANCE_AWARE = 0` on every kit with an M8 grant, because HEAD saw short nets promoted onto fragmented M8 (DRT-0255). Trial a small percentage instead of off: `GLOBAL_ROUTE_ARGS += -resistance_aware -res_aware_nets_percentage 5 -critical_nets_percentage 5`.
- `set_wire_rc -signal -layers {M4 M5 M6 M7}` makes placement-stage estimation match the layers long nets will get. Today the estimate is the all-layer average (28.8 ohm/um) against M6/M7 at 12 ohm/um.
- `create_ndr` and `assign_ndr -net` exist for width and spacing on chosen nets. They do not pick layers.
- Expect: modest. Real per-net promotion needs patch P3.

**3.3 CTS options we do not pass.** We call `clock_tree_synthesis -sink_clustering_enable -repair_clock_nets -apply_ndr none` with defaults for everything else. Available: `-sink_clustering_size`, `-sink_clustering_max_diameter`, `-sink_clustering_levels`, `-balance_levels`, `-obstruction_aware`, `-distance_between_buffers`, `-macro_clustering_size`, `-macro_clustering_max_diameter`, and persistent `set_cts_config`.

- Trial on t27 and kv_leaf t3: `CTS_ARGS = -sink_clustering_enable -sink_clustering_size 20 -sink_clustering_max_diameter 60 -balance_levels -obstruction_aware -repair_clock_nets -apply_ndr none`.
- CTS has no max-sinks-per-root option. A tap with 8,988 sinks is still one tree; these options change its depth and skew, not the load on the tap port. C-TAP-LOAD needs T3.
- `global_placement -virtual_cts` exists and we do not use it; placement currently sees an ideal clock.

**3.4 Global placement modes.** We already use `-timing_driven`, `-routability_driven` and `-keep_resize_below_overflow`. Unused: `-timing_driven_net_weight_max`, `-timing_driven_nets_percentage`, `-timing_driven_net_reweight_overflow` (set by our wrapper only), `-routability_use_grt`, `-enable_routing_congestion`. None of them helps while 99.4 % of the area is fixed (t12, measured). They start to matter after T1 frees the stations.

**3.5 Hold repair.** Stock: `repair_timing -hold -hold_margin M -allow_setup_violations -max_buffer_percent N`, with `HOLD_SLACK_MARGIN` and `HOLD_BUF_CELL`. We run it, but also pre-build `u_hdly_*` hold chains and mark them don't-touch, which is what blocks buffering of at least 1,001 input ports on t12. Express the seam hold demand as `set_input_delay -min` and let the stock repair place the delay cells after CTS. The plan-declared demand path (`hold_repair_pre.tcl`) already does this for some kits.

**3.6 Retiming.** OpenROAD: none. yosys: `abc -dff` with ORFS `SYNTH_RETIME_MODULES = <module list>` (runs `abc -dff -script abc_retime.script`, which is `retime -M 5` three times). It ignores the SDC and the clock period, treats module ports as endpoints, and conflicts with our keep-register and `opt_merge` protections. Use it only on named cones (C-CONE-DEPTH: QC 2, KV 1), each with a bounded sequential equivalence proof. It is not a general answer.

**3.7 Multi-VT.** LVT and SLVT libraries are in the image; `ASAP7_USE_VT = RVT LVT` loads them and `repair_timing` has a vt_swap move. This is a policy question (leakage, and every signed type is RVT), so it needs an owner yes or no. If yes, restrict it to unsigned types.

**How many classes disappear from stock use alone (inferred).** Of 85 DESIGN ids:

- Likely gone or reduced to noise: 6 to 9 (the GPL-TD family, C-HIFANOUT-SELECT, C-HOLDCHAIN-NET-NOT-DNT, C-PIN-ENTRY-HOLD, C-DRV-RESIDUE, C-GRT-EST-OPTIMISTIC).
- Materially smaller but not gone: 10 to 12 (C-LEG405, C-LAND-REACH, C-PIN-REG-REACH, C-XTAP-SETUP, part of the seam-hold set).
- Unaffected: the seat, tap and reset groups (about 44 ids). Stock placement cannot fix them, for a specific reason: a relay on a two-pin chain has the same wirelength anywhere between its endpoints, so the placer drops it next to one end. `relay_mid.tcl` records exactly this (hops of 0.8-1.0 mm). That is the missing capability T1 supplies.

## 4. Roadmap of new capability

Effort is in lane-days for one Fable or Opus lane. "Py/Tcl" means a hook over OpenDB and OpenSTA inside the stock binary. "C++" means a patched image built from a recorded sha, as COORD ruled at 22:43; the grtT1-T3 tags show we already do this.

### T0. Stock-repair arm and post-repair verdicts (candidate h)
- **Sketch:** the settings in 3.1, 3.2 and 3.5 as one recipe; reviews and SMELL read only post-repair DBs; a per-type table of measured ps/um for repeated wires by layer.
- **Effort:** 0.5-1 day. **Risk:** low. Runtime rises; cell count may hit the 400k cap on the largest types.
- **Removes:** the 6-9 ids of section 3, and shrinks C-LEG405 and C-LAND-REACH.
- **Retires:** `SKIP_LAST_GASP = 1`, pre-repair verdicts, the `u_hdly` don't-touch chains.

### T1. Stage balancer: timing-driven relay and station placement (candidate b, and the physical half of a)
- **Sketch:** stages stay in the netlist with the plan's count; only their coordinates move. So there is no netlist change and no LEC or LATCHECK delta.
  1. After global placement, find stage groups: registers whose fan-in and fan-out reach other registers, ports or macro pins through buffers only. `relay_mid.tcl` already has this trace.
  2. Unfix every station and relay. Keep pin registers within a soft window of their pin.
  3. For each group compute the worst incoming and outgoing slack from OpenSTA with placement parasitics. Move the group to the point that equalises them, along a polyline that avoids macros and respects channel capacity. Iterate over chains until the worst leg stops improving. Multi-fan-out groups go to the delay-weighted median.
  4. Legalise each group as a compact cluster in free rows, then `detailed_placement`.
  5. Report legs that still fail with the stage count they need. That report feeds T7.
- **Hook:** `POST_GLOBAL_PLACE_TCL`, Tcl for STA queries plus Python or Tcl over OpenDB. No C++.
- **Effort:** 2 days for the pass, 1 more for macro-aware polylines. **Risk:** medium. Bus bits must stay ordered to avoid C-STATION-BIT-SCRAMBLE reappearing; legal space near macros is thin on KV.
- **Removes:** C-FT-CROSSES-CORE, C-RELAY-SEAT(*), C-RELAY-NEARCORE, C-PIN-REG-REACH, C-LOGIC-PILE, C-BANK-PILE, the C-ISTATION and station-table ids, most of C-LEG405 and C-LAND-REACH. About 20 ids, about 700 mapped.
- **Retires:** `internal_stations[].regs_um`, `relay_sites`, most of `face_flops.tcl` and `relay_mid.tcl`, the seat half of `kit_istations.py`.

### T2. Reset tree synthesiser (candidate d)
- **Sketch:** after placement, cluster each reset domain's sinks by position with a fan-out cap (about 16-32) and a radius cap (about 150 um). Build a tree of relay flops of uniform depth D, so every sink releases in the same cycle. Place each relay at its cluster centroid and intermediate relays at balanced points (T1's solver). Choose D per type as the smallest depth that meets the leg budget, and report it as the type's reset latency. Synchroniser pairs stay at the die boundary only.
- **Correctness:** relays are copies of one signal, so the existing reset-copy LEC handling (`ot_rst_copies.py`) applies. Uniform depth is checked structurally. LATCHECK gets one reset-latency row per type.
- **Hook:** Py/Tcl at `POST_GLOBAL_PLACE`, with netlist edits through OpenDB (`make_instance`, connect). It replaces the bind-time relay count, so D must be fed back to the bind. First version: keep the bound depth and only re-cluster and re-place (no netlist-depth change).
- **Effort:** 2 days for re-cluster and re-place; 2 more for depth change with plan feedback. **Risk:** medium. Reset release order matters on HEAD and S81 START (C-START-SETTLE-BOOT-ORDER); half-cycle FSTART launches need T8 or an RTL change.
- **Removes:** C-RST-RELAY-REACH (107), C-RST-TAP-REPOINT, C-RST-WAVEFRONT-UNPINNED, C-START-RAWRST-SETUP, part of C-FSTART-HALFCYCLE. 5 to 7 ids.
- **Retires:** `rst_reach_construct.py`, reset `relay_sites` rows, LPAD-RR relay_split rows, `tap_reset_split.tcl`, the RSTSPREAD flag.

### T3. Placement-driven tap assignment (candidate c)
- **Sketch:** the plan offers a dense grid of candidate tap ports, each clear of macros by construction. After placement:
  1. Capacitated clustering of clock sinks: at most 1,000-1,500 sinks per tap, radius at most 200-300 um, on legal tap sites only.
  2. Keep launch-capture pairs with small slack on one tap (graph partition on the register adjacency), so cross-tap hold and setup pairs fall.
  3. Forwarded-clock exports take the tap of their data launch flops and get a matched branch.
  4. Unused candidate taps are left unloaded. The die clock plan does not change, which is what keeps this inside one type.
  5. Then stock CTS per tap with the options in 3.3.
- **Hook:** Py/Tcl at `PRE_CTS`, replacing most of `clock_taps.tcl` (1,363 lines). No C++. A true multi-root balanced tree would need C++ in the CTS module; not needed first.
- **Effort:** 3 days. **Risk:** medium-high. The candidate grid costs die clock power and M8/M9 tracks; the die clock lanes must accept unloaded taps; the per-tap delay-chain balancing must be kept.
- **Removes:** C-TAP-LOAD, C-TAP-REACH, C-CLK-LAND-OBS, C-CLKSITE-LANDPIN, C-FWDCLK-WRONG-TAP, C-FWDCLK-PHASE-BALANCE, C-XTAP-HOLD, C-XTAP-SETUP, C-TAP-DENSITY-GROUPED-NOLEVER, C-NEWROOT-TAPOFFSET. About 10 ids, about 400 mapped.
- **Retires:** `tap_derive.py` and tap manifests, sink-bin files, `clk_land_clear.py`, added_taps rows, the tap group, follower and cap-pass options.

### T4. Plan timing estimator in PRE (candidate h)
- **Sketch:** replace the 405 um geometric rule with a delay check on the plan graph: leg delay from the calibrated ps/um table of T0 (by layer and fan-out), plus clk-to-Q, setup and a skew bound, against the period. Same model for reset legs and tap radius.
- **Effort:** 1.5 days after T0's table exists. **Risk:** low.
- **Removes:** the "plan-clean, fails when placed" gap behind C-LEG405, C-RST-RELAY-REACH (static count 0 against placed failures) and uncalibrated ADV-TAP-LOAD on KV. It is a detector, so it removes re-discovery, not defects.
- **Retires:** the LEG405-STAGED and RSTREACH geometric checks.

### P1-P3. OpenROAD patches (C++, one new image tag)
- **P1, placement trigger (0.5-1 day):** the timing-driven trigger reads the mean overflow over all regions (`gpl_td.tcl` header). Make it read the top-level overflow. Removes C-TDREPAIR-REGION-MEAN and most of `gpl_td.tcl`.
- **P2, blockage-aware repeater sites (1.5-2 days):** when the resizer picks a buffer location inside a macro or a hard blockage, snap it to the nearest legal point along the net's route. Removes C-REPAIR-BUF-OVER-MACRO (19 KV types) and part of C-DRV-RESIDUE.
- **P3, per-net layer range (2-3 days, candidate e):** a `set_net_routing_layers -net N -min L -max L` command stored on the net and honoured by global routing, with estimation using the matching layer RC. Then promote nets longer than a threshold to M6/M7. Extends single-cycle reach by roughly a third on those nets (inferred from the R ratio). Removes part of C-LEG405, C-LAND-REACH and the KV zero-stage legs.
- **Risk:** medium. I could not read the source in the image, so the hook points are from memory of the upstream layout and need checking. Upper layers also carry PDN and the die clock; HEAD's M8 failure shows promotion can hurt detailed routing.

### T7. Automatic wire pipelining (candidate a, netlist half)
- **Sketch:** T1 reports legs that fail with the stages they have. This tool turns each into a stage-count change.
  1. For a chain of total buffered delay D and per-leg budget B, the stage count needed is ceil(D / B) - 1.
  2. Stages are added bus-wide at the bind, through the existing station mechanism (`u_ist_<bus>_<j>`, data plus epoch or valid), not as loose flops on single nets.
  3. Legality check on the bound netlist graph: assign each node an integer lag; the change is legal when every edge keeps a non-negative register count and every input-to-output pair of the type shifts by the declared latency delta (Leiserson-Saxe). Feedback loops are refused unless the channel is declared latency-insensitive.
  4. Emit `plan_ops.v1` rows with the latency delta; LATCHECK and peer ABI checks run as today.
- **Correctness:** the lag check proves cycle equivalence up to declared latency. LEC runs with the added stations made transparent, which is the existing flow. Bounded sequential equivalence (yosys induction) on sampled cones as a spot check.
- **Hook:** Python on the bound netlist and plan; OpenROAD only supplies the T1 report.
- **Effort:** 3-4 days. **Risk:** medium-high: latency changes reach the compiler and peer types. Cycle growth is pre-approved by the owner.
- **Removes:** the residual of C-LEG405, C-LAND-REACH and wire-only C-CONE-DEPTH after T0, T1 and P3.
- **Retires:** hand-written stage rows (ft_restage, LPAD-RR, first-station split rows).
- **Not recommended now:** retiming flops through logic inside OpenROAD. Our failing paths are wire-dominated, and moving flops through logic breaks name-based LEC, keep-register rules and reset values. Use 3.6 on the three cone-depth types if needed.

### T8. Useful skew (candidate f)
- **Sketch:** compute per-leaf-cluster clock offsets that maximise worst slack subject to hold (a small LP on the register slack graph), bounded to about +/-100 ps. Realise them with the delay buffers `subtree_balance.tcl` already inserts on subtrees, with a non-zero target.
- **Effort:** 3 days. **Risk:** medium-high: hold cell growth, and the seam contract fixes insertion at ports, so only interior registers can move.
- **Removes:** part of C-FSTART-HALFCYCLE, C-XTAP-SETUP, C-RCK-HALFCYCLE-MACRO, the last 50-150 ps of C-LAND-REACH.

### T9. Recipe ladder and retries (candidate g)
- **Sketch:** a table of failure signature to next recipe (placement mode, density, CTS clustering, resistance-aware percentage, repair margins), resumed from the last good stage DB with the existing resume code.
- **Effort:** 2 days. **Risk:** low.
- **Removes:** mostly PROCESS rows (P-DEATH-UNCLASSIFIED 82, P-ECO-NO-GAIN, part of P-LAUNCH-SETUP-FAIL). Few DESIGN ids.

### Ranking by classes removed per lane-day (inferred)

| Rank | Item | Ids removed or shrunk | Days | Ids per day |
|---|---|---|---|---|
| 1 | T0 stock-repair arm | 6-9 gone, 10-12 smaller | 1 | highest |
| 2 | T1 stage balancer | about 20 | 3 | about 7 |
| 3 | T3 tap assignment | about 10 | 3 | about 3 |
| 4 | T2 reset tree | 5-7 | 2-4 | about 2 |
| 5 | P1 placement trigger patch | 3-4 | 1 | about 3 |
| 6 | T4 plan timing estimator | detector for 3-4 | 1.5 | about 2 |
| 7 | P2 blockage-aware repeaters | 1-2 (19 types) | 2 | about 1 |
| 8 | P3 per-net layer range | shrinks 3 | 3 | about 1 |
| 9 | T7 automatic pipelining | residual of 3 | 4 | under 1 |
| 10 | T8 useful skew, T9 ladder | 3 each | 3, 2 | about 1 |

## 5. What to delete once each tool lands

| When this lands | Delete or stop |
|---|---|
| T0 | Verdicts from pre-repair CTS reports. `SKIP_LAST_GASP = 1`. Don't-touch `u_hdly` chains and the `OT_HB4_PAD_NETS_DNT` guard. The assumption that 405 um is a physical limit |
| T1 | `internal_stations[].regs_um` and `relay_sites` as authored data. The FIRM path of `face_flops.tcl` for stations (keep pin registers). `relay_mid.tcl`. The seating half of `kit_istations.py`. `ft_core_detour.py`. Station-order, bit-order and seat-key repair rows. The ADV seat checks (seatgap, seatline, station_stack, relay stack, firm_fixed_seat, site_collide) |
| T2 | `rst_reach_construct.py`, RSTSPREAD, LPAD-RR relay_split rows, reset `relay_sites`, `tap_reset_split.tcl`, `landing_reset_reseat`, the RSTREACH geometric check |
| T3 | `tap_derive.py`, tap manifests and sink-bin files, `clk_land_clear.py`, added_taps rows, the cap, group, follower and spill options of `clock_taps.tcl`, the tap ADV checks (tap_load, tap_budget, sinkbin_age, sinkbin_stale, stale_export_tap, clk_land_obs) |
| T4 | LEG405-STAGED and LEG405-ZERO geometric checks; the per-bit recalibration code |
| P1 | `gpl_td.tcl` top-overflow wrapper and the wrapper chain on `global_placement` |
| P2 | Per-type displacement workarounds on KV pc |
| P3 | `ft_hop_maxwire.tcl` and `grt_maxwire.tcl` (they exist because there is no per-net layer range) |
| T7 | Hand-written stage rows per family |

Keep: `street_rule.py` (floorplan channel sizing is a real constraint), `row_compose.py` and `row_gate.py` (process, not constructs), pin-register face placement, the abstract and PG view tooling.

## 6. 72-hour plan

Four lanes in parallel. Every pilot is a private kit, goal route, A/B against the current construct on the same plan. Acceptance on every pilot type: route DRC 0, setup >= -42 ps at 833 ps, hold >= 0.

**Lane 1, T0 stock-repair arm (PILOT-TOOLPLACE continues).** Pilots: S81 leaf t12 and t27.
- Hours 0-6: on the existing t12 `4_cts.odb`, run the TT repair with the 3.1 settings and read the two paths of section 1.1. This one run confirms or kills the 0.5 ps/um inference. Post the before and after for xsw2 (now 1,070 ps data) and the reset path.
- Hours 6-24: full Arm B to route on t12 and t27 with hold chains released and stock hold repair. Publish the ps/um table by layer.
- Hours 24-72: build the patched image with P1 and P2; pilot P2 on a KV pc type.
- Decision at hour 6: if xsw2 does not improve by at least 250 ps, the reach rule stands and T7 and P3 move up.

**Lane 2, T1 stage balancer, then T4.** Pilots: S81 leaf t12 (668-bit `u_ist_leafup_o0_0`), KV pv (zero-stage legs 771-878 um), KV hg (ft2/ft3 457-497 um).
- Hours 0-24: the pass as a `POST_GLOBAL_PLACE` hook in report-only mode on the t12 placed DB; compare its balanced positions with the plan seats.
- Hours 24-48: move mode on t12 and KV hg to route.
- Hours 48-72: KV pv; T4 estimator from Lane 1's table.
- Metric besides acceptance: worst zero-logic leg delay, and the count of legs still needing a stage.

**Lane 3, T2 reset tree.** Pilots: S81 leaf t12 (62 loads, 2,090 um, -635 ps), kv_leaf t3 and t4, KV sys_c (684 sinks).
- Hours 0-24: re-cluster and re-place at the bound depth on t12; target recovery >= -42 ps after CTS.
- Hours 24-72: kv_leaf t3/t4 and sys_c; depth feedback to the bind if the bound depth is short.

**Lane 4, T3 tap assignment.** Pilots: S81 leaf t27 (8,988 sinks on one tap), kv_leaf t3 (4,485), QC cb.
- Hours 0-24: clustering in report mode on placed DBs of t27 and kv_leaf t3; output max sinks per tap, cross-tap pair count and tap sites against macros. Agree the candidate tap grid with the die clock owners.
- Hours 24-72: CTS and route on t27 and kv_leaf t3 with the 3.3 options; then QC cb.
- Metric besides acceptance: no tap over 1,500 sinks; cross-tap hold endpoints.
- I did not find which defect "QC cb" stands for in tonight's posts. I assumed the cbx cross-tap hold case; QC-INT-R3 should confirm the type.

Not in the first 72 hours: P3, T7, T8, T9. Start P3 and T7 only after Lane 1's hour-6 result says how much reach is left to buy.

## 7. Limits of this review

- I ran no timing analysis. The t12 numbers are read from existing logs and reports of one kit. KV, QC and HEAD evidence comes from lane posts and CLASSES.tsv, not from their logs.
- The 0.5 ps/um figure and everything that follows from it is a hand estimate from one report's cell delays.
- Class-to-cause tags for the smaller ids are my reading of one table row each.
- OpenROAD C++ hook points are unverified: the image has no source tree.
- Effort figures assume the existing kit hooks (trace code in `relay_mid.tcl`, reset-copy LEC, resume code) are reusable as they look from their headers; I read headers, not bodies.
- The street_rule regression PROP-LEG405 reported at 22:46 (numpy bool in the event JSON on rt f3849bdd509b) is unrelated to this roadmap but blocks any lane using street legalize on rt/current.

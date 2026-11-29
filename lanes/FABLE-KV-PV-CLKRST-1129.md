# FABLE-KV-PV-CLKRST: kv3_pv / kv3_pv_v8 type WNS about -1.0 ns at CTS

Written 2026-11-29. Read-only on plans, kits and flow files. Measurements ran in a private copy on epyc9.

## 0. Verdict

The -970 to -1100 ps is **not** clock skew, not reset recovery and not a deep cone. It is a set of
**zero-logic, single-cycle legs that are 1.6 to 2.6 mm long**, most of them created by the pv cut
(`d29pvcut_all_b5`) without any station.

1. **Worst class (both types): cut-route forward buses with no internal station.**
   `u_bin_i_pvw__u_ctl_cmd -> u_bout_o_pvw__u_ctl_cmd_p` runs from the NW corner (63,1487) to the SE
   corner (1055,213): 2,267 um span, 2,399 um path, 44 buffers, no logic, one cycle. The same form
   carries `o_astk_E_..._p` (384 bits, 1.9 mm). The plan has `internal_stations` rows for every other
   crossing bus of the type, but none for the three `_p` cut buses.
2. **The "reset" part is one raw-reset branch reused across the die.** Nine FSTART face relays in the
   NW corner take their synchronous raw reset from `u_cland_raw_o_5`, which is seated at (398,76) for
   the origin. That is 1.8 mm, fan-out 9, -629 ps. Asynchronous recovery itself is clean
   (+574 ps on kv3_pv, +521 ps on kv3_pv_v8).
3. **Clock is fine after the tap hook.** On the worst path launch is 225.2 ps and capture 213.9 ps
   (skew -11 ps). The -1045 (kv3_pv) and -1100 (kv3_pv_v8) figures come from pre-hook reports that
   still carry -87 and -172 ps of cross-tap imbalance. kv3_pv final CTS is -970.2 ps.
4. **Tools do not close it.** Stock repair: -970 -> -867 ps. M6/M7 wire RC: -970 -> -452 ps.
   M6/M7 plus stock repair: -199 ps, held by one endpoint (run not finished, see 2.1).
   The legs need stations; the tools then give the margin.
5. **By count, most failing endpoints are a different class:** about 1,330 of 1,950 are hop lockup
   latches that the flow parks at the launch flop, so a 320-580 um hop has to fit in a half cycle.
   That is a flow rule, not a plan defect, and M6/M7 RC nearly removes it.

core8n (applies 09:00:30) has the same defects on both types: 3 unstaged `_p` buses and 9 FSTART
consumers without a raw branch each. It does not fix this.

## 1. Evidence

### 1.1 Sources

| Item | Path |
|---|---|
| kv3_pv probe kit (CTS done 08:43 UTC) | epyc8 `/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/PROP-LANDREACH/kv3_pv_1128220956` |
| kv3_pv_v8 probe kit (CTS still running; only `3_place.odb` and an early `4_cts_final.rpt`) | same root, `kv3_pv_v8_1128221015` |
| My private copies and all outputs | epyc9 `/srv/opentallas-scratch2/claude/FABLE-KV-PV-CLKRST/{pv,v8}/fk/out/` |
| Scripts | epyc9 `/srv/opentallas-scratch2/claude/FABLE-KV-PV-CLKRST/{fk_job.sh,pv/fk/*.tcl}` |
| Live plan D | intel1 `/srv/opentallas-scratch2/claude/kv-int-r2/pub/kv_a5t9_g6v6r3_c2100d_1126/physical/die_plan/qwen_kvsys/plan_of_record/plan_a5t9_g6v6r3_c2100d_1126.json` |

Notes on method:

- `cts_*.json` in PROP-LANDREACH holds only the `fclk_in_*` groups, so the main-clock classes below
  were read from the kit reports and from my own STA sessions on `4_cts.odb` (kv3_pv) and
  `3_place.odb` (kv3_pv_v8).
- STA frame: kit TT libraries, `4_cts.sdc`, `setRC_rcx.tcl`, `estimate_parasitics -placement`. My base
  number reproduces the flow report exactly (-970.23 ps, TNS -417,711 ps).
- kv3_pv_v8 numbers from the place DB use ideal clocks. Only its flop-to-flop classes are reliable;
  macro and landing endpoints there are distorted and I do not rank them.
- `ot-run --priority plan` refuses this kind of job ("bind / LATCHECK / G0 scripts only"). I did not
  use the override. The jobs ran through ordinary memory admission on epyc9 (64 GB cap, 8 threads).
- Distances are between instance centres from the ODB. For hard cores that is the core centre, not
  the pin.

### 1.2 kv3_pv, CTS final: every failing class (slack < -42 ps)

Type outline 1080 x 1520.64 um. 1,950 endpoints fail: 1,940 on `clk`, 10 on landing clocks.
All are setup data paths. None is a recovery or removal check.

| # | Class (start -> end) | Endpoints | Worst slack | Launch / capture clk (ps) | Data path | Span / path (um) | Kind |
|---|---|---|---|---|---|---|---|
| 1 | `u_bin_i_pvw__u_ctl_cmd.q` -> `u_bout_o_pvw__u_ctl_cmd_p.q` | 32 | -970.2 | 225.2 / 213.9 (skew -11) | 1,789 ps = clk2q 66 + 44 buffers 1,177 + wire 547; no logic; fan-out 2 | 2,267 / 2,399 | cut-route forward bus, zero stations |
| 2 | `u_cland_origin/s2` -> `u_cland_rstart_tx/q` | 1 | -908.9 | 233.4 / 234.9 | 1,742 ps = 70 + 28 buffers 993 + OA21, AND2 98 + wire 582 | 1,567 / 2,631 (detour 1.68) | START to RSTART relay, one cycle |
| 3 | `u_u_efault_or1.q` -> `u_u_fch.q` | 1 | -775.4 | 238.4 / 235.2 | 1,599 ps = 88 + 28 buffers 939 + NAND2 41 + wire 530 | 1,469 / 2,408 | fault OR chain, unseated plan cells |
| 4 | `u_u_efault.fault` -> `u_u_efault_or1.q` | 1 | -665.9 | 237.1 / 217.6 | 1,465 ps = 71 + 23 buffers 838 + NAND2 30 + wire 527 | 970 / 2,258 (detour 2.33) | same chain |
| 5 | `u_bin_i_astk_E.q`, `u_bin_i_astk_W.q` -> `u_bout_o_astk_E_..._p.q` | 384 | -643.4 | 242.9 / 232.1 | 1,464 ps = 73 + 38 buffers 982 + wire 409; no logic | 1,897 / 1,917 | cut-route forward bus, zero stations |
| 6 | `u_cland_raw_o_5/q` -> 9 x `u_cland_fstart_o_*/q` (sync raw reset) | 9 | -628.8 | 257.8 / 224.8 (skew -33) | 1,427 ps = 83 + 33 buffers 909 + AND2 46 + wire 389; fan-out 9 | 1,816 / 2,076 | raw-reset branch reused, synchronous reset |
| 7 | hop latch `u_fl_pd*_ram_pdram_*` -> `u_pd*_ram_pdram_*_sg*.q` | 182 | -619.7 | latch D at 819.7 (borrowed) / 224.7 | 840 ps = latch 256 + 1 buffer 151 + wire 432; slew 1,433 ps; one 496 um hop | 580 / 580 | half-cycle leg after a lockup latch |
| 8 | hop latch -> `u_pd*_i_vport_E_N_vo_d*_p_*_sg*.q` | 933 | -254.7 | 669.8 / 205.6 | 610 ps = 97 + 7 buffers 307 + wire 206; slew 287-702 | 432 / 819 | same |
| 9 | hop latch -> astk / vport / ctl_cmd pad stages and `u_pvg*_p*`, `u_pv_u_g*_j` pins | about 211 | -97.8 | 652-747 / macro pin -27 to -37 | 220-440 ps | 284-469 | same; macro clock pin is about 240 ps early |
| 10 | `u_pv_u_T0Q*_r0.s_r` -> `.b[*]` (relay select) | 185 | -278.3 | 242.3 / 207.7 (skew -35) | 1,057 ps = 79 + 15 buffers 524 + NAND2, OA21 134 + wire 320; fan-out 16 | 114 / 922 (detour 8.1) | select fan-out tree wanders |
| 11 | `u_y_xd_pv_u_g0_j_ts0*.q` -> `u_pv_u_g0_j` | 1 | -196.1 | 253.4 / 39.1 | 919 ps = 86 + 8 buffers 413 + wire 421; slew 490 | 340 / 1,209 (detour 3.6) | repeaters displaced around the core |
| 12 | landing: `i_astk_E[..]` -> `u_cland_i_astk_E` (9), `ft5_i` -> `u_cland_ft5_i` (1) | 10 | -301.8 | 166.6 / 44.6 | 528 ps, 8 buffers | 198 / 947 (detour 4.8) | landing reach, PROP-LANDREACH scope |

Placed route of class 1 (ODB coordinates of the cells on the path):

- 21 buffers in a row from (63,1487) to (169,1487), about 5 um apart, 14-18 ps each. About 300 ps
  for 105 um.
- Then 100-290 um hops on BUFx6f with 18-42 fF loads and input slews of 85-423 ps, through
  (644,1244), (765,1290), (860,1092), (1048,1054).
- Then a regular 65 um pitch down the east strip at x = 1050 to (1055,213), about 28 ps per hop
  (0.43 ps/um).

Asynchronous group (reset recovery and removal):

| Type | Recovery worst | Removal worst |
|---|---|---|
| kv3_pv (CTS final) | +574.4 ps (`u_rrl_558` -> `u_ist_o_pvw__u_sN_j_fault_d1_4/eq`) | -68.0 ps (`ri_pv_u_g0_j_rst_n` -> first sync flop), -62.3 ps (`u_rrl_524` -> `u_bin_i_fch_pv_V_N_q/eq`, capture tap 103 ps later) |
| kv3_pv_v8 (early CTS report) | +521.1 ps | -178.2 ps (`u_rrl_217` -> `u_bin_i_fch_pv_V_N_q/eq`, capture tap 210 ps later, pre-hook) |

Removal is a hold-side check and belongs to the FF hold repair. No reset fan-out problem exists on the
asynchronous tree.

### 1.3 kv3_pv_v8

| Source | Worst path | Slack | Launch / capture | Reading |
|---|---|---|---|---|
| Kit `4_cts_final.rpt` (08:12, pre-hook content) | `u_bin_i_pvw__u_ctl_cmd/q[31]` -> `u_bout_o_pvw__u_ctl_cmd_p/q[31]` | -1,099.7 | 201.7 / 29.2 (skew -172.5) | data 1,750 ps = 65 + 35 buffers 1,061 + wire 624; (72,1339) -> (1048,149), span 2,166, path 2,461 um |
| My STA on `3_place.odb`, ideal clocks | same | -918.0 | 250 / 250 | same data path |

So about 170 ps of the -1,100 is tap imbalance that the CTS post hook removes (on kv3_pv the same
path went -1,045.6 pre-hook with skew -87 to -970.2 final with skew -11). Expect about -930 ps final.

Reliable flop-to-flop classes from the place DB:

| Class | Endpoints | Worst slack | Span / path (um) |
|---|---|---|---|
| `u_bin_i_pvw__u_ctl_cmd` -> `u_bout_o_pvw__u_ctl_cmd_p` | 32 | -918.0 | 2,166 / 2,461 |
| `u_cland_raw_o_5` -> 9 x `u_cland_fstart_o_*` | 9 | -542.8 | 1,817 / 2,095 |
| `u_bin_i_astk_E`, `u_bin_i_astk_W` -> `u_bout_o_astk_E_..._p` | 256 | -306.5 | 1,792 / 1,804 |
| `u_cland_origin/s2` -> `u_cland_rstart_tx` | 1 | -198.1 | 1,566 / 1,630 |
| `u_rs_ri_pv_u_g0_j_rst_n.b[0].r[1]` -> `u_rs_ri_pv_u_g0_j_rst_n_r3.r[0]` (reset region copy, D pin) | 3 | -116.7 | 748 / 1,125 |
| `u_bin_i_efault_fault_p/q` -> `u_u_efault_or1.q` | 1 | -75.4 | 1,283 / 1,285 |

Same classes as kv3_pv. On v8 the placer put `u_u_efault_or1` next to `u_efault`, so the long leg of
the fault chain is the input side instead.

### 1.4 Structural causes

| Cause asked about | Finding |
|---|---|
| Reset fan-out over the die | Not on the asynchronous tree (recovery +521 to +574). Yes on the landing raw reset: `cland_start_raw = cland_raw_o_5` feeds 9 FSTART relays 1.8 mm away. v8 also has one reset region copy 748 um from its source. |
| Cone too deep | No. The worst six classes have 0 to 2 logic cells. |
| Clock-tap span / cross-tap skew | No after the hook: -35 to +5 ps on every listed flop-to-flop path. Pre-hook reports show -87 and -172 ps. |
| Half-cycle path | Yes, classes 7-9: hop lockup latches parked at the launch flop. About 1,330 endpoints, worst -620 ps. |
| Other | Zero-station legs of 1.6-2.6 mm (classes 1-6): the real WNS. Select fan-out tree with detour 8 (class 10). |

Plan facts behind classes 1, 5 and 6 (live plan D, type `kv3_pv`):

- `internal_stations` has 13 rows (`bus:o_vport_W_N_vo_d1` has 6 stations, the `o_pvw__u_sN_j_*`
  buses 2-5). There is no row for `bus:o_pvw__u_ctl_cmd_p`, `bus:o_astk_E_..._p` or
  `bus:o_astk_W_..._p`. Lanes L2609 and L2607 are "cut route sink ... piece 0 -> 1", 2 cycles.
- The cut packed the seam pins from the south end of the east face in a fixed order: `o_astk_E_p`
  at y 13-122, `o_astk_W_p` 125-152, `o_pvw__u_ctl_cmd_p` 154-204. Their sources enter on the north
  face at x 8-11 (ctl_cmd) and x 419-476 (astk). East-face y 820-1297 is unused.
- The seam slots are oversized: plan bus `o_pvw__u_ctl_cmd_p` is 466 wide, the bound drives 32 data
  bits plus epoch and the wrapper ties 434 bits to 0. `o_astk_E_p` is 1,024 wide for 384 live bits.
- `clock.landing_raw_branches` has per-consumer branches for `fstart:ft3_o`, `ft4_o`,
  `o_pvw__u_TNQN_N_rN_b` (and d1-d3) and `o_vport_W_N_vo_d1`. It has none for `fstart:o_fch_pv_V_N_q`
  and the eight `fstart:o_pvw__u_sN_j_{fault,y_valid}{,_d1,_d2,_d3}`. Those nine fall back to branch
  `o` (consumer `origin`), whose last stage is seated at (399.6,78.2).
- The hop-latch seat is by design: `hop_latch_leaf.tcl` moves every `u_fl_*` latch that is more than
  20 um from its launch flop next to it ("the hop wire is on the latch -> capture leg, inside its T/2
  window"). The kit lists 19,540 such latches in `hop_latch_leaf.tsv`.

Static census over the pv family (same plan): 28 of 31 `kv3_pv*` types have at least one `_p` output
bus with no `internal_stations` row, and at least 15 types have FSTART consumers without a raw branch
(worst `kv3_pv_v6e` 48, `kv3_pv_v2e` 24). That is a count of missing rows, not of failing legs; the leg
lengths still have to be read per type.

## 2. What each tool recovers

### 2.1 Measured on kv3_pv `4_cts.odb`

| Arm | WNS (ps) | TNS (ps) | Endpoints < -42 ps |
|---|---|---|---|
| Base (kit RC 28.8 ohm/um, 0.140 fF/um) | -970.2 | -417,711 | 1,950 |
| Stock repair, base RC (`repair_design -slew_margin 50 -cap_margin 20`, then `repair_timing -setup -setup_margin 20 -repair_tns 100 -max_buffer_percent 100`) | -867.0 | -285,924 | 1,086 |
| M6/M7 RC only (12.2 ohm/um, 0.111 fF/um, as PILOT) | -452.2 | -72,467 | 343 |
| M6/M7 RC + stock repair (interim, still running) | -198.7 | about -40,000 and falling (endpoint TNS at iteration 4,070; -71,070 before repair) | not yet written |
| M6/M7 RC + LVT/SLVT libraries + stock repair (interim, still running) | -198.7 | about -50,400 at iteration 2,591 | not yet written |

The last two arms had not finished when this was written (about 30 and 20 minutes in). In both, the
WNS has sat at -198.672 ps on `u_cland_rstart_tx/q/D` since before iteration 1,733 while the
repair works through the other 682 endpoints. Final lines: `grep -E 'FK_WNS|FK_VT'` in
`/srv/opentallas-scratch2/claude/FABLE-KV-PV-CLKRST/pv/fk/out/4_cts.r2.log` and `4_cts.r3.log` on
epyc9; the per-endpoint lists land beside them as `4_cts.r2.rt.end.rpt` and `4_cts.r3.rt.end.rpt`.

Per class, worst slack (ps):

| Class | Base | Stock repair | M6/M7 RC |
|---|---|---|---|
| 1 ctl_cmd_p (32) | -970 | -861 | -452 |
| 2 origin -> rstart_tx (1) | -909 | -867 | -293 |
| 3 or1 -> fch (1) | -775 | -732 | -233 |
| 4 efault -> or1 (1) | -666 | -598 | -141 |
| 5 astk_E_p (384) | -643 | -574 | -249 (256 left) |
| 6 raw_o_5 -> fstart (9) | -629 | -556 | -238 |
| 7-9 hop latch legs (about 1,330) | -620 | -215 (about 440 left) | -70 (about 35 left) |
| 10 relay select tree (185) | -278 | -302 (203) | passes |

Buffered-wire delay on the long legs (wire plus buffer delay over path length):

| State | ps/um |
|---|---|
| As built, base RC | 0.60-0.73 |
| After stock repair, base RC | 0.58-0.67 |
| M6/M7 RC, same buffers | 0.38-0.51 (buffers are 75-80 % of it; the buffering is now too dense) |

Stock repair removed 1,035 buffers, inserted 50 and up-sized 2,405 cells. It does not re-plan the
long chains, so its gain on classes 1-6 is 40-110 ps.

kv3_pv_v8 place DB: base -918.0 ps (TNS -265,776); M6/M7 RC -345.8 ps (TNS -104,018).

### 2.2 Per tool

| Tool | Recovers | Basis |
|---|---|---|
| Repair (stock) | 100 ps of WNS, 32 % of TNS, 864 endpoints. Mostly the hop-latch nets that were never re-repaired after the latch moved. | measured |
| Layer promotion (TOOL-ORPATCH) | 390-680 ps on classes 1-6, closes class 10, leaves about 35 hop-latch endpoints. WNS still -452. Only an RC estimate: it assumes every long net gets M6/M7 and ignores the 417 + 257 wires sharing the 52 um east strip. | measured as estimate |
| Promotion + repair | See table. One endpoint (`u_cland_rstart_tx`) holds the WNS at -199 ps. | measured |
| Reset tree (TOOL-RESET) | Nothing on recovery (already +521 or better). The raw-reset class (9 endpoints, -629) and the v8 region copy (-117) close with one more relay branch each; that is a plan row, see 3. | inferred |
| Stage balancing (TOOL-STAGEBAL) | Nothing on classes 1, 2, 5, 6: there is no stage to move. It can re-seat `u_u_efault_or1` (free flop). After the rows in section 3 add stations, it should place them. | inferred |
| Tap assignment (TOOL-TAPASSIGN) | At most 35 ps on setup. Worth doing for removal: the two removal failures have the capture tap 60-103 ps late. | measured skews |
| Multi-VT (TOOL-MULTIVT) | No measured gain yet. At equal iteration counts the LVT/SLVT arm tracks the RVT arm (endpoint TNS about -50,400 at iteration 2,591 against about -50,000 at iteration 2,660), and the WNS endpoint is the same. Buffers and flops are 60-70 % of the delay on classes 1-6, so a full swap could be worth 150-280 ps there if LVT/SLVT are 15-25 % faster; that figure is my assumption, not a measurement. | interim run + assumption |
| Wire pipelining (TOOL-WIREPIPE) | This is the tool that fits classes 1-5: it turns leg delay into a station count. With its calibration (0.72 ps/um, 651 ps leg budget) the counts are those in section 3. | inferred from its formula and my path lengths |

Reach per cycle that follows from the measurements, for a zero-logic flop-to-flop leg (833 ps, clk2q
66-88, setup 3-20, skew up to 35, so about 700 ps for wire and buffers): about 1,050 um of path at
0.67 ps/um (repaired, base RC) and about 1,400-1,800 um at 0.38-0.51 ps/um (M6/M7). Classes 1-6 are
1,900-2,630 um of path. No tool setting brings them inside one cycle with margin.

## 3. Structural rework for KV-INT-R3

Channels available in both types (hard cores from the plan): west pair columns x 14.7-394.9, east
pair columns x 648-1028; middle channel x 395-648; east strip x 1028-1080; horizontal channels
y 233-337, y 994-1097 and the north region y > 1287. Seeds below sit in these channels. They are
seeds: TOOL-STAGEBAL may move them.

### Row A. PVCUT-FWD-STAGE: stations on the cut-route forward buses (closes classes 1 and 5)

Add `internal_stations` rows of the existing form (as `bus:o_vport_W_N_vo_d1`), launch = the input
bus's `u_bin_*`, capture = the face bus.

| Type | conn | Bits | Polyline (um) | Stations | regs_um seeds | Leg (um) | Lane |
|---|---|---|---|---|---|---|---|
| kv3_pv | `bus:o_pvw__u_ctl_cmd_p` | 32 + epoch | (63,1487) -> (620,1487) -> (620,1045) -> (1050,1045) -> (1050,213), 2,261 | 2 | (620,1290), (1050,967) | 754 | L2609: 2 -> 4 cycles |
| kv3_pv | `bus:o_astk_E_..._p` | 384 + epoch | (500,1373) -> (620,1373) -> (620,1045) -> (1050,1045) -> (1050,85), 1,838 | 2 | (785,1045), (1050,697) | 613 | L2607: 2 -> 4 cycles |
| kv3_pv_v8 | `bus:o_pvw__u_ctl_cmd_p` | 32 + epoch | (72,1339) -> (620,1339) -> (620,1045) -> (1050,1045) -> (1050,149), about 2,170 | 2 | (620,1160), (1050,870) | 723 | its cut lane: +2 |
| kv3_pv_v8 | `bus:o_astk_E_..._p` | 256 + epoch | (550,1386) -> (620,1386) -> (620,1045) -> (1050,1045) -> (1050,90), about 1,800 | 2 | (790,1045), (1050,690) | 600 | its cut lane: +2 |

- Count basis: n = ceil(0.72 ps/um x L / 651 ps) - 1 (TOOL-WIREPIPE calibration). Expected leg slack
  +100 to +210 ps at the measured 0.60-0.73 ps/um.
- `o_astk_W_..._p` (257 pins at y 125-152) has no endpoint in the failing list on kv3_pv. I did not
  look at why (the astk_W bins that do fail feed `u_bout_o_astk_E_..._p`). Run it through
  `wire_pipe.py solve` with the others rather than assume.
- Preferred way to produce the rows: `wire_pipe.py solve PLAN --types '^kv3_pv' --apply`, then
  `wire_pipe.py check` for the latency groups. ctl_cmd reaches piece 1 two cycles later, so the piece-1
  receiver pads (or the piece-0 pads of the same latency group) have to be repriced by NORMALIZE.
- Cost: 2 x 33 + 2 x 385 flops on kv3_pv (836), 2 x 33 + 2 x 257 on kv3_pv_v8 (580).
- Risk: both buses use the y 994-1097 channel and the 52 um east strip. Check route demand in PRECHECK.

### Row B. PVCUT-SEAM-ORDER: order the cut-seam pins by source position (follow-up, removes the cause)

The cut generator should place each seam bus at the east-face y nearest its source instead of
packing from y = 13. On kv3_pv the band y 820-1297 is free and the three `_p` buses need 418 live
pins, not the 1,749 slots reserved today.

- `o_pvw__u_ctl_cmd_p` at y about 1,280: leg 1,224 um, 1 station instead of 2.
- `o_astk_E_p` at y about 1,200: leg about 810 um, no station (583 ps at 0.72 ps/um).
- It changes the west face of `kv3_pve` and the same pair in every cut family member, so it is a
  generator rule plus a re-bind, not a single row. I did not measure the kv3_pve side. Do Row A first.

### Row C. CLAND-RAW-FSTART: raw-reset branch for the nine NW FSTART relays (closes class 6)

Add to `clock.landing_raw_branches`, same form as `fs_o_pvw__u_TNQN_N_rN_b` (late base, one stage,
same release depth as branch `o`):

| Type | base | Stage `xy_um` | Consumers |
|---|---|---|---|
| kv3_pv | `rst_rl_54` (the base the TNQN branches use; `u_rrl_54` is placed at (32,1431)) | (40,1500) | `fstart:o_fch_pv_V_N_q`, `fstart:o_pvw__u_sN_j_fault`, `_fault_d1`, `_fault_d2`, `_fault_d3`, `fstart:o_pvw__u_sN_j_y_valid`, `_y_valid_d1`, `_y_valid_d2`, `_y_valid_d3` |
| kv3_pv_v8 | `rst_rl_150` (placed at (53,1503)) | (20,1505) | the same nine |

- The consumers are FIRM at (10-25,1512-1513). The new stage is 20-40 um from them.
- One shared branch with fan-out 9 is enough. If the generator only emits one branch per consumer,
  nine rows with the same base and adjacent sites do the same.
- Verify the base index against the release-depth rule the generator applies (branch `o` is
  `rst_rl_49` + 6 stages, the TNQN branches `rst_rl_54` + 1).
- `u_cland_tstart_o` also uses `cland_start_raw`; it sits at (180,325), 467 um from `raw_o_5`, and
  does not fail. Leave it on branch `o`.

### Row D. CLAND-RSTART-REACH: relay stages between the origin and `u_cland_rstart_tx` (closes class 2)

`u_cland_origin` is FIRM at (171-188,6-19) (`landing_reader_start.origin_rect_um`). `u_cland_rstart_tx`
sits at (991,756) by the east-face reset tap. The leg is 1,567 um Manhattan and has OA21 + AND2 in it.

- Needed: 2 relay stages on `cland_start` ahead of `u_cland_rstart_tx.d`, seeds (715,20) and
  (1050,205) along (180,13) -> (1050,20) -> (1050,756); legs about 535 um.
- The writer side already has this form (`landing_writer_start`, 8 stages per bus). I found no
  plan key that stages the RSTART transmit path. This needs a generator addition that mirrors
  `landing_writer_start` for `rstart_tx`, with the downstream count straps repriced for +2 cycles.
- This endpoint is the type WNS once everything else is fixed (it is the stuck -199 ps endpoint in
  the M6/M7 + repair arm), so it must not be left to the tools.

### Row E. EFAULT-OR-RELAY: seat the fault OR and stage its long input (closes classes 3 and 4)

`u_efault` (587,1223), `u_efault_or1` and `u_fch` are single unseated flops; the placer dropped
`or1` at (1032,698) on kv3_pv and at (424,1363) on kv3_pv_v8.

- Seat `u_u_efault_or1` at about (520,1290) (middle channel, clear of the astk landing cores) and
  keep `u_u_fch` at about (323,1459). Then `efault -> or1` is about 135 um and `or1 -> fch` about 365 um.
- Add 2 relay stages on `i_efault_fault_p_q -> or1.b`: bin at (1050,590) on kv3_pv, seeds
  (1050,1025) and (890,1340). On kv3_pv_v8 the bin is at (1050,706); the same two seeds work.
  Lane L2848: 2 -> 4 cycles.
- One bit. TOOL-STAGEBAL can own the seats if the row only adds the two stages.

### Row F (flow, not a plan row). HOPLATCH-CAPTURE-SIDE (classes 7-9, about 1,330 endpoints)

`hop_latch_leaf.tcl` parks each lockup latch within 20 um of its launch flop. The hop then has
T/2 minus the latch delay: 336 ps of window against 440-840 ps of data on 320-580 um hops.

- Change the seat rule: when the latch-to-capture distance exceeds about 150 um, put the latch at the
  capture end and clock it from the capture flop's leaf (for a macro capture, from the nearest tap
  leaf). Hold stays safe by a half cycle either way. The long wire then has a full cycle up to the
  latch closing edge. My estimate is about 820 um of reach instead of about 330 um; not measured.
- Independently, run `repair_design` after the latch move. The latch output nets are measured with
  one 322-496 um hop and slews of 700-1,433 ps because nothing re-buffers them after POST_CTS.
- With M6/M7 RC alone this class drops to about 35 endpoints at -70 ps, so it is second priority.

### Row G. RLYI-SELREP (class 10, 185-203 endpoints, -278 to -302 ps)

`qkd_rlyi_258s` has one `s_r` select flop for 258 muxes. Synthesis buffers it without placement
knowledge and the tree wanders 922 um for a 114 um span.

- Replicate `s_r` per 32-bit slice (8 kept copies) under a define, as `OT_PV_VPORT_SELREP32` does for
  the vport select. The kit's `reg_fanout` gate passes today only because the buffer tree hides the
  fan-out (histogram tops out at 8 loads per register).
- M6/M7 RC also clears this class, so it can wait for the promotion result.

### Order

1. Rows A, C, E as plan rows now (existing plan keys, both types). Probe: place-only then CTS on
   kv3_pv and kv3_pv_v8, read the post-hook report.
2. Row D needs the generator addition; start it in parallel because it sets the final WNS.
3. Row F to the flow lane, Row G and Row B after the first probe.

Expected after A + C + D + E on base RC with stock repair: the WNS moves to the hop-latch and select
classes, -215 to -302 ps (measured for those classes in the stock-repair arm). With promotion as well,
about -70 ps on about 35 hop-latch endpoints. Row F is what takes that to the -42 ps gate. These
are inferences from per-class measurements; no arm with the new stations has been run.

## 4. Not done

- kv3_pv_v8 CTS had not finished, so its post-hook classes are inferred from the place DB and from
  kv3_pv.
- No kv3_pve-side measurement (needed for Row B).
- I did not check sibling types' leg lengths; only the missing-row census in 1.4.
- The M6/M7 arms use one averaged RC for all signal nets, as PILOT did. They are upper bounds on what
  promotion gives.

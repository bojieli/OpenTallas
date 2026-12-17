# KV-EDGE-DESIGN-1217: kv3_pv edge class (lane KV-PV6)

Design only. Nothing launched, no plan event on the record. Written 2026-12-17 ~04:40 UTC. At that time, P11 GRT was in
phase 2 (signal nets, after clock-first) and no signal overflow line had been written. P12 GRT was also running. The
pre-registration in section 3 is therefore locked before any P11/P12 signal GRT number exists.

All AUTO-GEOM numbers below come from rules rt b1d7598e6980 with `--max-layer M9`. The demand model is the gate's own
code (geom_rules.demand_metrics: M2-M9, derate 0.75, cut step 5 um, window 10 um).

Scripts are on epyc7 at /srv/opentallas-scratch2/claude/KV-PV6/edge/. All are read-only and run under ot-run.

| script | sha | what it does |
|---|---|---|
| edge_decomp.py | de39a86d8bb8f8cb | Per-cut edge-strip load, plus per-owner attribution in a chosen window. |
| edge_cells.py | 31d2f83c521b6834 | Cells, pins and local nets in a strip. |
| edge_sim.py | 53aa18795fcde053 | Runs the gate's demand_metrics on edited net boxes. |
| edge_plan_scan.py | d46c19291b71ba9f | Plan-level edge signature per type. |

## 1. P12 vs P11, the clean single-variable test (pad_ram.clear_um 20 vs 40), AUTO-GEOM at 4_cts

| metric | P11 (clear 40, plan 79c6c7d4) | P12 (clear 20, plan 9b6d8225) | registered "P11 lower" |
|---|---|---|---|
| channel_h | 2.476 at [660,670, y1172.5] | 2.586 at [714,724, y1177.5] | yes (-4.3%) |
| channel_v | 1.788 at [2125,2135, y1207.5] | 1.981 at [2125,2135, y1207.5] | yes (-9.7%) |
| col_v | 1.739 at [x2120, y1232.5] | 1.710 at [x2120, y1232.5] | **no (+1.7%)** |
| r2r_count / relay_collapse | 4933 / 360 | 5121 / 297 | (not registered) |

- **Verdict:** 2 of 3 as registered. col_v went the other way by 0.029.
- **All three FAIL in both kits.** clear_um 40 helps a little; it closes nothing.
- **East-edge bins:** they are identical across the pair, as KV-PV-REBUILD predicted. channel_v and col_v sit at the same x/y in both kits.
- **Where the P12-P11 difference comes from:** it is not geometry (section 2).

## 2. Measurement: what occupies the edge bands

### Geometry is the same in every type

The plan scans cover:
- P11 and P12 kit_plan.json for v6.
- The seven M9 kits' kit_plan.json on intel3: v1, v2e, v2ne, v3ne, v4, v4n, v12.
- v3e (c5_v3e_p9r2).

In all of them:
- **Gap width:** the E gap and the W gap are both 90.72 um (plan; 91.1 um as placed, after the track offset).
- **pv-pair rows beside each gap:** y 172.8-362.88 and y 1019.52-1209.6. v4's rows sit 8.64 um lower.

A gap that is identical everywhere cannot explain why only some kits fail at the edge.

### Supply

Vertical tracks per um, derated, M2-M9:

| layer | tracks/um |
|---|---|
| M3 | 20.83 |
| M5 | 15.63 |
| M7 | 11.72 |
| M9 | 9.38 |
| **total** | **57.55** |

- **East strip** (gate bins, from the macro face at 2064.58 to the die edge): 5477 vertical tracks. By layer: M3 1988, M5 1491, M7 1118, M9 895.
- **One 10 um window:** 575.5 tracks.
- **Over kv3_pv_pair** (its obstructions cover M1-M7): vertical is M9 only, 9.38/um; horizontal is M8 only.

The gate's demand model does not split demand by layer. Per-layer demand will come from the 5_1_grt layer lines.

### v6 east strip at cut y1207.5

| | P11 | P12 |
|---|---|---|
| crossings in the whole strip | 2503 | 2615 |
| strip utilisation | 0.46 | 0.48 |
| share from nets entirely inside the strip | 97% | 98% |
| crossings in hot window [2125,2135] | 1029 | 1140 |
| hot window utilisation | **1.788** | **1.981** |

The hot-window values reproduce the gate's numbers exactly. The strip has capacity: the overload is concentration, not supply.

**Hot-window attribution** (crossings, P11 / P12):

| owner | P11 | P12 |
|---|---|---|
| **ft0 stations** u_ft_ft0_o_* | **777** | **770** |
| pdram relay chains u_fl_pd4_ram_pdram_3_*_sg* | 137 | 251 |
| ist_o_pvw T*Q* | 48 | 48 |
| ft0_i port buffers | 28 | 28 |
| vport_E_N | 14 | 16 |
| rest | ~25 | ~27 |

So the P12-P11 delta in this window (+111) comes entirely from the pdram sg chains (+114). The ft0 share is constant.

### ft0 is the mechanism

ft0 is a 1056-bit feedthrough:
- It enters the E face at y 1138.3-1230.8. That window overlaps the top of the pvg2_p0 row at 1209.6.
- Its first internal station is at (2029.8, 1409.9).

From the P11 placement:

| cells | count | x | y |
|---|---|---|---|
| station-0 face flops | 1058 (all) | 2100-2150 | 1100-1250 |
| hop repeaters | 2053 of 6021 | 2100-2150 | 1200-1450 |
| station-1 flops | 1058 | 1950-2050 | 1350-1450 |

So the 0->1 hop of all 1057 bits runs north in one ~10-20 um column beside pvg2_p0. It crosses y1207.5 (the channel_v bin) and y1232.5 (the col_v bin).

Strip-local nets are x-narrow (median width 1.1 um) and ~60 um tall. The strip holds 61,719 cells, which is only 7.8% of its area.

### Other strips and signatures

- **v6 west strip:** the worst window is 0.285 (P11) / 0.282 (P12). There is no west problem in v6.
- **ft0's signature is unique to v6 among the eight types.** The signature is a wide bus entering beside the pv-pair row and running north inside the strip.

| type | wide edge bus | where it sits |
|---|---|---|
| v4, v4n | ft0 enters E at y 1282-1372 | above the row; 83 um run |
| v2e, v2ne | ft0 leaves W at y 1304-1393 | 61 um run; not beside a row |
| v1, v3ne, v12, v3e | none | no wide ft bus on the E or W face |

Smaller items beside the south row:
- v4/v4n: ft3 (56 bits) and ft6/ft8 (15 bits each).
- cland hard cores inside the strips:

| type | hard core | box (um) |
|---|---|---|
| v1 E | cl_i_vport_E_N_vo_d1 | 2091-2139 x 1378-1428 |
| v2e/v2ne W | cl_i_vport_E_N_vo | 17-84 x 1447-1500 |
| v12 W | cl_i_pvw T*Q* | 17-64 x 17-67 |
| v12 W | cl_i_astk_W | 17-64 x 605-654 |

- **KV-PV-REBUILD's v3e west-face hotspot** (vport buses, per their table) is a different mechanism from v6's ft0.
- **Placements of the seven M9 kits:**
  - None has reached 3_place or 4_cts yet.
  - I am running AUTO-GEOM plus edge_decomp on six 3_3_place_gp.odb copies on intel3 now: v1, v2e, v2ne, v4, v4n, v12. v3ne has no 3_3 yet.
  - Results will be appended here as a GP-stage reading, labelled as such.

## 3. Pre-registration (written before any P11/P12 signal GRT number)

### A. P12 vs P11 GRT (the clean test)

1. Both kits finish FINAL >= 1000 (FAIL).
2. P11 total overflow < P12 total overflow.
3. Both kits have a vertical overflow cluster in the east strip box x 2064-2156, y 1150-1300. P12's share there is >= P11's.
4. Neither kit has a GRT hotspot in the west strip (x < 95.4).
5. Both kits have a horizontal overflow cluster at the pdram_3 channel, x 640-740, y 1150-1200.

**Falsifiers:**
- If the east box carries < 5% of total vertical overflow in both kits, the AUTO-GEOM east hotspot is not a routing limiter, and E1/E2 lose priority.
- If 2 fails, clear_um 40 is not better for routing, whatever AUTO-GEOM says.

### B. Edge candidates

**How the predictions are made.** Each number comes from the gate's own demand_metrics, run on P11's or P12's placed net boxes after one edit.

**Controls:**
- **identity:** reproduces 1.788 / 1.739 (P11) and 1.981 / 1.710 (P12) exactly.
- **squeeze:** ft0 narrowed to 5 um. It must rise, and it does: 2.248 / 1.975 (P11) and 2.452 / 2.125 (P12).

**Assumption** stated for each candidate: the placer follows the declared sites.

**Base:** the plan of record, P11's plan 79c6c7d4. The E1 and E2 deltas touch only ft_slots[ft0] and dly_latch_sites, so they apply unchanged to 9b6d8225 if COORD picks clear 20.

#### E1: ft0 station fan (v6 only; die cost 0)

- **Change:** declare ft_slots[ft0].bit_sites_um for stations 1-6, which is the README contract for per-bit sites.
  - Station-1 sites fan across x 1995-2136 at the ~1410 row, with bits nested in face order.
  - Every hop stays <= 405 um: hop 0->1 <= 390, hop 1->2 <= 348.
  - Stations 2-6 follow the existing row, using the repo's ft_bit_sites_gen.py lattice rules.
- **Effect:** the 0->1 hop no longer shares one column.
- **Predicted** (ft0 strip nets spread over the strip, widths kept):

| basis | channel_v | col_v | channel_h |
|---|---|---|---|
| P11 | 1.788 -> **1.286**, still in the E strip but moved to y342.5 (the south row) | 1.739 -> **1.213**, moved to the interior at [x480, y267.5] | 2.476 (no change) |
| P12 | 1.981 -> **1.355**, moved to the interior at [1021,1030, y627.5] | 1.710 -> **1.332**, at [x1020, y692.5] | 2.586 (no change) |

- **Still FAIL.** The east-edge hotspot is gone, but the next limits are not edge limits.

#### E2: E1, plus reseating the 20 east pdram dly latch seats across the strip width (v6 only; die cost 0)

- **The seats today:** x 2124.5-2130.4, y 557-563, all inside the hot column.
- **Predicted:**

| basis | channel_v | col_v |
|---|---|---|
| P11 | **1.076**, interior [476,486, y362.5] | **1.213** |
| P12 | **1.355** (no gain over E1; its limit is already interior) | **1.332** |

- **Still FAIL** on col_v, whose hard bound is 1.0.

#### E3: widen the edge channel (grow v6 east by D, equivalent to moving the pv-pair column inward relative to the edge)

- **Prediction: no improvement.** The demand is x-narrow and inside the strip, so extra width only adds empty windows.
- **Assumption:** the ft0 blob keeps its offset from the face.
- **Simulated:**

| basis | D = 43.2 um: channel_v / col_v | D = 86.4 um: channel_v / col_v |
|---|---|---|
| P11 | 1.856 / 1.812 | 1.228 / 1.931 |
| P12 | 2.006 / 1.977 | 1.355 / 2.139 |

  The swing in channel_v is window alignment; col_v gets worse.
- **Cost:**
  - Row slack is 103.68 um: pv_S_6 sits in a row ending at 18973.44, inside the 19077.12 outline. So D <= 86.4 needs no die growth.
  - It does shift pv_S_6e, hgi_ES_6, hg_ES_6, pc_ES_6 and phy_ES_6 east by D, and phy_ES_6's HBM io rect moves with them.
- **Reticle:** the KV die is 19077.12 x 27043.2 um against 26000 x 33000. The margin is **6922.88 um (x) and 5956.8 um (y)**, unchanged for D <= 103.68.
- **Recommendation:** do not launch E3, except as a falsification arm for the gap hypothesis.

#### Considered, not proposed

- **Abutting the column to the edge:** this removes the face band that ft0's station 0 needs beside the row. Over the macro, vertical routing is M9 only, and 1057 bits would need >= 113 um of M9-only width at 1.0.
- **Changing the pair-column pitch:** it does not touch the ft0 column.
- **Lifting ft0's window above the row:**
  - This is a seam change: v6 plus v6e.
  - The prediction is fragile. With bits kept within 4 um, col_v is 1.213; with a 16 um band, col_v is 4.7.
  - Kept as a fallback only.

### C. Seven M9 kits (edge class)

- **Prediction:** none of v1, v2e, v2ne, v3ne, v4, v4n or v12 will show the v6 mechanism, i.e. a GRT edge hotspot from a wide ft bus running north beside the pv-pair row. The plan signature is absent in all seven.
- **Where any edge hotspot will be instead:** at the cland hard cores listed in section 2, or on vport through-buses.

## 4. Bottom line for COORD's ruling

- **Cause.** The east-edge FAIL in v6 is a bus-shape concentration, not the 90.7 um gap: ft0's 1057-bit station 0->1 hop runs in one column beside pvg2_p0, plus pdram sg chains in the same column.
- **Geometric levers (widen, grow, shift, pitch)** are predicted not to help.
- **Recommended edge lever: E1** (E2 if clear 40 is kept).
  - No die cost; single type; script-derived.
  - Predicted to remove the edge hotspot.
- **E1/E2 are necessary, not sufficient.** AUTO-GEOM stays FAIL on:
  - col_v at interior hotspots: 1.21-1.33;
  - channel_h at the pdram_3 channel: 2.48 / 2.59.
- **Next:**
  - The E1/E2 private plans and their receipts follow as an append, made by script from 79c6c7d4 with no plan event.
  - The GP-stage readings of the six M9 kits will be appended.
  - Then the P11/P12 GRT scoring against 3A, with AUTO-GEOM quoted first.

## 5. APPEND ~04:36 UTC: the M9 kits' placements, GP stage (3_3_place_gp.odb; read after section 3 was posted)

**How this was run.**
- AUTO-GEOM ran on intel3 copies, with the same rules b1d7598e6980, M9, and the outline taken from each kit's config.mk.
- The attribution was then run on epyc7, using edge_decomp with an explicit window and cut (sha changes to add the explicit-cut option).
- Each attributed window reproduces the gate's number exactly.
- **This is GP stage.** CTS-stage values will differ. v3ne has no 3_3 yet.

**ODB shas:**

| kit | ODB sha |
|---|---|
| v1 | 601e64ea34672c3b |
| v2e | f76ea3cefd023b58 |
| v2ne | 64a9d3bf740ea663 |
| v4 | b09b497de6856f77 |
| v4n | 41e1a2e6dafc19a1 |
| v12 | 4b989f9c71aeda64 |

**Results:**

| kit | channel_h | channel_v (at) | col_v (at) | edge? | what fills the max window |
|---|---|---|---|---|---|
| v1 | 1.962 | 1.324 [2125,2135, y362.5] | 1.748 [x2120, y422.5] | **E strip** | slg_W_N_rsp in-stations 322/405; vport_E_N bout/ist 181-250; astk_W/E bout 85-250 |
| v12 | 2.198 | 1.062 [2123,2133, y767.5] | 1.060 [x2120, y767.5] | **E strip** | ist_o_slg_E_N_rsp stations 458 of 611; bin_i_vport_E_N 124 |
| v4n | 1.906 | 1.468 [1670,1680, y1387.5] interior | 1.847 [x2120, y1372.5] | **col_v at the E strip** | ft stations 342 of 390 (ft0 enters E at 1282-1372); cland core cl_i_vport_E_N_vo cuts capacity to 210.9 |
| v4 | 1.799 | 1.140 [1670,1680, y1382.5] interior | 1.478 [x1670, y1387.5] interior | no | cland_ft*_i 558 of 656 |
| v2e | 2.282 | 0.894 [30,40, y852.5] W strip (< 1) | 1.352 [x870] interior | no (W strip < 1) | - |
| v2ne | 2.255 | 0.951 interior | 1.089 interior | no | - |

**Correction to how section 2/3C states the mechanism.** "Beside the pv-pair row" is the wrong qualifier.

- **Edge-A: wide-ft face-hop column.** v6 is beside the row, so it shows in channel_v and col_v. **v4n is above the row**, so it shows in col_v only: 1.847 at GP, from the same ft0 1056-bit hop. Prediction 3C stays as registered. As worded ("beside the pv-pair row") it will likely hold for v4n, but v4n carries the same mechanism, and I am saying so now rather than after the GRT result. E1 is the lever for Edge-A: v6, and v4n if it confirms at CTS.
- **Edge-B: north-south through-bus station columns** (slg/vport/astk stations stacked in one ~10 um column of the E strip): v1 (col_v 1.748) and v12 (1.062). This is the "vport through-bus" case named in 3C. The analogous lever is a per-bit site fan for those internal stations. It is not designed here; it would be one candidate per type, after the M9 GRT results.
- **Not edge** (at GP): v4 (cland_ft landing), v2e, v2ne.

**None of the six reaches col_v <= 1.0 at GP.** channel_h is 1.8-2.3 in every kit, everywhere. The edge class is one of several limits in every type.

## 6. APPEND ~04:42 UTC: E1/E2 private plans, made by script from the plan of record (no plan event)

All files are on epyc7 in /srv/opentallas-scratch2/claude/KV-PV6/edge/cand/. Base: 79c6c7d44ac51b5e (P11's plan, plan_P10_v6_reseat2.json).

### E1: plan_E1_ft0fan.json (cafc0f42310c4ba7), receipt_E1.json (df503cf37b433f3f)

- **Script:** e1_ft0_fan.py. It imports the repo's g3/ft_bit_sites_gen.py (main fd17de9d8a2) for the lattice, face keep and site search.
- **What it changes:** ft_slots[ft0] gets bit_sites_um for stations 1-6 (6342 sites) and bit_site_cell_um; regs_um is dropped, per the README contract. Nothing else changes.
- **Turn columns:** fanned over x 2070-2136, the strip only. A turn west of the macro face would put the horizontal leg of bits entering below y 1209.6 over pvg2_p0, where horizontal routing is M8 only.
- **Checks:**
  - max per-bit hop is 402.7 um, under the 405 reach (tight);
  - all 203 dly latch seats are blocked out (no ft0 site lands on a rider);
  - station-1 x: p10 1988.8, p50 2087.0, p90 2103.7.
  - max site displacement is 125.1 um, along the travel row (bit 1054, stage 1; ideal x 2112.3, placed x 1987.3).
- **Prediction from the plan's own sites:** each hop becomes one box per bit (in pin -> face flop at x 2140 -> station 1 -> station 2), fed to the gate's demand_metrics. It equals the uniform-spread numbers in 3B:

| basis | channel_v | col_v |
|---|---|---|
| P11 | 1.286 at [2125,2135, y342.5] | 1.213 at [x480, y267.5] |
| P12 | 1.355 at [1021,1030, y627.5] | 1.332 at [x1020, y692.5] |

  ft0 is no longer the max anywhere.
- **Caveat, with a bracket.** In P11 the station-1 flops sat at x 1950-2050, yet the hop repeaters hugged the face-flop band at x 2100-2150. E1 cannot move the face flops: station 0 is the face band, and bit sites only cover stations 1+. If repeaters hug the face band again, the pessimistic case is ft0 spread over x 2100-2152 only:

| basis | channel_v | col_v |
|---|---|---|
| P11 | 1.286 | **1.358** at [x2120, y1352.5] |
| P12 | 1.355 | **1.477** at [x2120, y1352.5] |

  The channel_v edge hotspot at y1207.5 is gone in both brackets. **E1's registered col_v range is 1.21-1.36 (P11 basis) and 1.33-1.48 (P12 basis).**

### E2: plan_E2_ft0fan_latchfan.json (fd48978a3fdb9527), receipt_E2.json (c5f86198d2745512)

- **Script:** e2_pdram_latch_fan.py. It works on top of E1.
- **What it changes:** the 20 east pdram_3 latch seats move from x 2124.5-2130.4 to a fan over x 2073.6-2134.4, keeping each row's y. The largest move is 50.9 um (tap radius 340).
- **Owed before any launch, as with the earlier reseats:**
  - the PR #112 latch-on-launch-tap phase check;
  - per-row reach <= 405;
  - the kit-level seat occupancy probe (probe_all_sites.tcl) on 2_floorplan. Tapcells are not in the plan, and 3_13/3_10/3_15/3_16 were reseated off a LOCKED tapcell / FIRM seat before.
- **Prediction:** as in 3B.

### E3 revised (added after the registration in 3B, so marked as an addition, not an edit)

- **What I found.** v6e's ft0 runs east to west along y 1410: regs [2160,1410] ... [112,1410]. It then exits v6e's W face at window 1138.3-1230.8. So the bus goes **down** about 225 um in v6e's west strip to meet the seam window, and **back up** about 225 um in v6's east strip. The seam window is about 225 um off the bus's travel row on both sides.
- **E3' (seam realign):** move the v6|v6e ft0 seam window to the travel row (about 1364-1456). This removes both legs.
- **Cost:**
  - Die width: 0.
  - It touches two types (v6 and v6e) plus the seam pin contract.
  - v6's E face at 1300-1460 is already taken: o_pvw__u_ctl_cmd_p (467 pins) and i_astk_E/W (257 + 257). So the windows would have to be swapped, and the swapped buses' own travel rows need the same check.
- **Status:**
  - No plan written yet. This needs the face/pin tool, not a site edit, and I am saying so rather than hand-writing it.
  - Predicted for v6, if the bits stay ordered within the window: same as E1-optimistic (1.286 / 1.213 on P11).
  - Unmeasured for v6e (no v6e placement read).
- **The registered E3 (widen/grow) stays registered, predicted null.** Ranking for COORD: **E1 first** (v6-only, script-derived, cheapest), **E3' if E1's pessimistic bracket comes true**, and E2 only if clear 40 is kept. The geometric levers are not recommended.

(Timestamp fix, 04:44 UTC: the headers of sections 5 and 6 first said 04:50 and 05:10. Those were estimates, written before the actual post times, ~04:36 and ~04:42. At 04:43 P11 and P12 GRT were both still in phase 2, with no signal overflow line, so the order "registration before result" holds.)

## 7. SCORING of 3A, 06:55 UTC (signal GRT final, both kits; script score_grt.py on each kit's congestion.rpt)

AUTO-GEOM first, as registered: P11 FAIL (channel_h 2.476, channel_v 1.788, col_v 1.739); P12 FAIL (2.586, 1.981, 1.710).

**GRT totals:**

| kit | FINAL overflow | H | V | where the run is now |
|---|---|---|---|---|
| P11 | **77** | 6 | 71 | continued to 5_2 detailed route (40% done, 44,433 violations at 52 min) |
| P12 | **5,470** | 2,979 | 2,491 | stopped at FINAL_OVERFLOW; hotspot [1032,688]-[1075,731] holds 55%; class CHANNEL, widen y, gap 23.7 um |

P11's layers: M3 30, M5 20, M7 11, M9 10.

**Scoring:**

| # | registered prediction | result |
|---|---|---|
| 1 | both FINAL >= 1000 | **FALSIFIED.** P11 is 77, under the 1000 abort line. |
| 2 | P11 < P12 | **HELD.** 77 vs 5,470. |
| 3 | east strip box carries vertical overflow in both | **FALSIFIED.** 0 in both. The full-height east strip holds 4 V in P11 (5.6% of V) and 20 V in P12 (0.8%). |
| 4 | no west-strip hotspot | **HELD.** 0 in both. |
| 5 | pdram_3 channel horizontal cluster in both | **FALSIFIED.** 0 in both. |

**The falsifier of 3A fired.** The east box carries < 5% of vertical overflow in both kits.

**Consequences:**
- The AUTO-GEOM east-edge hotspot, and channel_v/col_v at the levels measured here, did not limit routing in either kit. Every edge prediction in 3B was made in the AUTO-GEOM metric, so their value as routing predictions is unproven at best.
- I recommend NOT launching E1, E2 or E3' for v6. The plans stay private. The design stays filed only in case a later kit routes with an east-strip hotspot.
- The clean test says clear_um 40 (P11) is the routing difference: 77 vs 5,470, same tree, one key. The 59x ratio is far larger than AUTO-GEOM's -4%/-10% suggested. AUTO-GEOM's channel metrics under-predicted the effect of this lever.
- **P11's stage-1 result depends on its detailed route.** That route is now running and is KV-PV-REBUILD's run; I report it when it lands.
- P12's hotspot sits in the interior near pdram (x 1032-1075, y 688-731), not at an edge. After seeing the result, I note that it is close to the interior location my E1 simulation flagged as P12's next limit (x 1021-1030, y 627-692). That proximity was not registered, so it is not evidence.

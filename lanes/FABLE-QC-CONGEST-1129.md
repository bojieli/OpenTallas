# FABLE-QC-CONGEST: QC 77f2 congestion review

Plan 77f2cc98f662. Written 2026-11-29 about 01:20 PST. All utilisation numbers are placement-stage estimates unless marked GRT.

## Headline

**None of the reviewed families needs die growth, and only two (su_c, coll_core) show real routing over-demand.**
Every "over 1.0" figure on su_l1, glue, sle_fw, slw_fw, slw_st_a_v2 and native59 is a 10 um-window peak made by station ranks seated on one line.
The streets those peaks sit in are 4 % to 57 % used on average.

Quick GRT on the placed checkpoints confirms it for the three types I probed (same deck as the AUTO-GEOM GRT probe: kit routing layers, adjustment 0.25, clock nets excluded, before CTS):

| Type | AUTO-GEOM estimate | GRT overflow | Extra iterations | Total track usage |
|---|---|---|---|---|
| slw_su_l1__cla2a78701 | channel_v 1.46, col_v 1.49 | 0 | 4 | 12.9 % |
| sle_fw_v1__clf58b4dfb | col_v 0.85, horizontal band 1.5-1.6 | 0 | 2 | 13.6 % |
| sle_su_l1__cl5ea486db | channel_v 2.22, col_v 2.59 | 58 after 8 iterations (capped run) | 8 | 16.5 % |

- sle_su_l1's 58 overflow is one spot: 55 of it horizontal at x 445-455, y 250-290, the lane4 east edge, where the rsf feed-through rank, the x_su_c_i lane4/5 chain and the p1_i lane4 strips meet.
- The x 610-620 lane that AUTO-GEOM scored 2.59 produced no overflow.
- A second sle_su_l1 run with the full 50 iterations had not reached zero by iteration 26 (about 22 minutes in) and will hit my 40-minute wall. So that one spot converges slowly. It needs the seat fix, not area.

## How I separated real demand from pile-up

AUTO-GEOM `channel_v` / `col_v` report the worst 10 um window on a cut. That number cannot tell a full street from one overloaded lane in an empty street.
I re-ran the same crossing model on each probe's `geom.tsv` and added, per cut:

- total crossings against total free track capacity (the best case if the nets were spread evenly);
- how many crossing nets are narrower than 20 um (bus bits running straight);
- which bus groups cross;
- the 10 um profile across the street.

Track capacity used (same as `geom_rules.py`, 0.75 derate):

| Direction | Layers | Tracks per um |
|---|---|---|
| Vertical | M3 + M5 + M7 | 48.2 |
| Horizontal | M2 + M4 + M6 | 48.2 |
| Horizontal with M8 | M2 + M4 + M6 + M8 | 57.6 |

Band width a bus needs: `width_um = bits / (tracks_per_um x target_util)`.

| Bus bits | Width at 0.6 (V, 48.2/um) | Width at 1.0 |
|---|---|---|
| 516 (cws0, rsf, rsn feed-throughs) | 17.8 um | 10.7 um |
| 571 (x_su_c_i to lane6) | 19.7 um | 11.8 um |
| 696 (x_su_c_i lane4/5 chain) | 24.1 um | 14.4 um |
| 1089 (sle_fw st_eo) | 37.7 um | 22.6 um |
| 1574 (st_a b_hw_ctl_hc0) | 54.4 um | 32.7 um |

## Common root cause: rank strips laid along the hop

The station seats are generated, not placer accidents (`istations.tcl` from `kit_istations.py`, `ft_bit_sites.tcl` from the plan `ft_slots`).
Each rank is seated as a strip 3 to 13 um wide, and consecutive ranks of the same chain sit on the same x (or the same y).
So all bits of the hop share one 5 to 10 um lane, and several chains pick the same lane (the lane-core east edge, or the die east face).

Examples from sle_su_l1 (placed 3_place):

| Rank | Flops | x range (80 %) | y range | Next rank | Hop direction |
|---|---|---|---|---|---|
| ist_x_su_c_i lane6 rank 0 | 571 | 4.5 um wide at x 615 | 351-460 | rank 1 at x 613, y 538-592 | north, same 5 um lane |
| ist_x_su_c_i lane7 rank 0 | 503 | 3.3 um wide at x 615 | 465-535 | rank 1 at x 612, y 761-797 | north, same lane as above |
| ft_rsf_o 0 to 3 | 516 each | 10.5 um wide at x 443 | 44, 411, 779, 1145 | each other | north, one 10 um lane |
| ist_x_su_c_i lane6 rank 2 to 3 | 571 | 32-40 um wide, 5-7 um tall at y 723 | - | x 602 to x 409 | west, one 6 um band |

The fix class is the one QC-R3-STREET already names (channel form, band packer): give each chain its own band across the street, and lay each rank across the hop, not along it.

## Per-family findings

### su_l1 (slw cla2a78701, clcc9d0155; sle cl5ea486db, clc6d66f5b): tooling, plus a small in-outline re-floor

Form: 622.08 x 1399.68, four lane cores at x 17.3-432.0 (415 x 268 each, block M1-M5), one east column x 432-618 holding all soft logic, 17 um west street.

| Type | AUTO-GEOM peak | Worst cut: crossings / free V tracks | Average street use | Share of narrow nets |
|---|---|---|---|---|
| sle_su_l1 | channel_v 2.22, col_v 2.59 | 4238 / 9973 at y 525 | 0.42 | 90 % |
| slw_su_l1 | channel_v 1.46, col_v 1.49 | 3957 / 6889 at y 525 | 0.57 | 89 % |
| slw_su_l1 (other cland row) | - | 3481 / 6215 at y 275 | 0.56 | 80 % |

- sle 10 um profile at y 525: x 430-450 at 0.7-1.1, x 610-620 at 2.6, and x 500-590 at 0.1-0.3. The middle 100 um of the column is nearly empty.
- slw is tighter only where the two east landing macros stand in the column: `cland_x_su_c_i` (78 x 90 at y 188-278) and `cland_x_su_c_p1_i` (64 x 111 at y 418-529) leave 95-109 um of free street.
- Lane-to-lane streets are 43 um tall. The horizontal peak (slw channel_h 1.32 at y 1050-1060, sle 1.23) is the lane7 entry legs all on one y. About 1000-1100 bits enter lane7 through that gap: 0.44 of the gap with M8, 0.53 without.
- Not congestion: sle r2r 659 um on 86 captures (the rsn first hop, cland_rsn to ft_rsn_o_0, 83 bits at 426 um, plus two single bits), relay collapse 19, place wns -116 to -124 ps.

Sizing:

- East column bands at 0.6: sle needs 147 um and has 207 um of free track width (186 um column plus edge strips).
- slw at the two landing-macro rows needs 120-137 um of track width at 0.6 and has 129-143 um, of which 34 um is the two 17 um edge strips. It sits at 0.56-0.57 with no margin. Add margin inside the outline: re-shape the two east landing macros to 50 um wide or less (78 x 90 to about 50 x 140, 64 x 111 to about 50 x 142), or route the three through buses (cws0, rsf, rsn) on M7 over them. Either brings the rows to about 0.46-0.50.
- Lane gaps: 43 um to about 60 um each puts the lane7 entry at 0.32-0.38. slw has the room (south margin 129.6 to 69.1 frees 60 um); sle has uneven gaps (43 / 112 / 69) to re-balance.
- Die growth: 0 um.

### su_l0 (sle cl7a55c676, slw cl1a1c1f8f and variants): same defect, must be in the same row

The mirror form. Both placed 77f2 wave items already fail the same way:

| Type | channel_v / col_v | channel_h |
|---|---|---|
| sle_su_l0__cl7a55c676 | 1.53 at x 180-190, y 307 | 1.65 at y 1039-1049 |
| slw_su_l0__cl1a1c1f8f | 1.71 at x 180-190, y 307 | 1.65 at y 1039-1049 |

### su_c (slw cl19bb38ef, cl92142dac; sle_su_c): real congestion, moderate, fix by re-floor

Form: 1226.88 x 1399.68, nine hard cores. Data is the 11-27 placement on epyc8 (QC-R3-SULANE), not a 11-29 probe.

| Where | Crossings / free tracks | Average use | Peak |
|---|---|---|---|
| Vertical, south core row y 75-275 | 5720-7868 / 10695 | 0.53-0.74 | 1.6 in the 26 um gap at x 294-320 |
| Vertical, mid core row y 575-675 | 4943-6666 / 11948 | 0.41-0.56 | 1.56 |
| Horizontal, south strip y 40-60 over x 325-775 | about 2300 nets in 20 um | - | 2.0-2.3 (AUTO-GEOM channel_h 2.41) |

- The south row has four 251 um cores with gaps of 43, 26, 95, 17 and 43 um: 222 um of free street for up to 7868 crossings. This is a real shortage against the 0.6 target, and general logic nets dominate it, not station chains.
- The south strip is 60 um tall and carries the `lpad_x_su_l0` pads (8136 flops), the `ist_x_su_l1_o` ranks (768 bits each) and the landing logic.

Sizing:

- South strip: 60 um to 90 um or more. Move the south core row up 30-40 um; the street above it (y 276-549) is 273 um tall at 0.13-0.17, so no growth.
- Vertical: 7868 crossings at 0.6 needs 272 um, 50 um more than exists. Cheapest: put the two through feed-throughs (cws1, cws2, 1034 bits) on M7 over the cores (the cores block M1-M6 only), which gives 0.64, and even the gaps to 45 um or more each.
- Fallback if the probe still fails: +50 um in x on su_c. QC-R3-SUL1ST reports the su row abuts the die east edge with 0 um slack, so that means shifting 12 slice columns on every row.

### coll_core: real congestion, mild, fix by moving one SRAM column

Form: 786.24 x 1589.76, two SRAM columns on the west half, fold slices east. Data is the 11-27 placement on intel1 (QC-R3-VISUAL).

- AUTO-GEOM channel_v 1.95, col_v 1.92.
- Worst cuts y 475 and y 575: 6848-7547 crossings against 11418-12141 free tracks (0.60-0.62), or 0.29-0.32 counting M5/M7 over the SRAMs (they block M1-M4 only).
- Peaks 1.2-1.8 in the 20-27 um channel between the SRAM columns (x 232-259) and on the east edge of column 1 (x 440-450). The nets are general logic.

Sizing: shift SRAM column 1 east by about 27 um so the inter-column channel is about 50 um, and keep a 30 um clear spine east of it. Column 1 ends at x 448 and the next macro starts at x 530, so there is room. Die growth 0 um.

### slw_st_a_v2 (clf4365a62, cl9f076a5c): tooling

- AUTO-GEOM channel_v 2.78, col_v 2.33 at x 540-552.
- Average street use is 0.29 or less on every cut.
- The peak is the 1574-bit `ft_b_hw_ctl_hc0` feed-through plus the 1063-bit `bin_b_tw_data_i`, seated in the 7-13 um slot against the east landing-macro column (x 553). 218 um of free street lies west of it (x 335-553).
- Routed evidence: QC-R3-STREET's census reports that the routed st_a siblings with the same model hit ended with 72 marks, all macro pin access. The proxy overstated it.
- Sizing: a 54 um band for the 1574-bit bus. No area.
- Separate, clock: clock_on_macro 4 and 83 empty taps.

### sle_fw (v1 x2, v2) and slw_fw (v1, v2 x2, v3): tooling, relay and tap

Coreless 622.08 x 1831.68.

| Type | Average use, worst cut | Vertical peak | Horizontal peak |
|---|---|---|---|
| sle_fw_v1 clf58b4dfb | 0.27 | 0.78-0.85 | 1.5-1.6 at y 1450-1460, x 125-425 |
| sle_fw_v2 cl69f5e854 | 0.25 | 1.17 at the west face | 1.5-1.6 at y 1420-1430, x 125-425 |
| slw_fw_v2 cl8537f156 | 0.20 | 2.07 at x 290-310 (hub spine) | - |

- The horizontal band is the three 1089-bit `ist_st_eo` ranks, each 5-7 um tall, hopping west along one y. AUTO-GEOM did not flag it: it has no per-row horizontal rule, and its channel rules only fire on cuts that pass macros.
- Tap load: sle_fw_v1 has 23 taps over the 1500 cap (clk_t73 3681, fclk_in_st_ei 4455); sle_fw_v2 has 14 (clk_t44 3920).
- Relay collapse 1105 and 1539; r2r 584-726 um on 1588-1841 captures.
- No area needed.

### glue: fine for congestion; relay tooling

- 777.6 x 1468.8, fill 3 %. Average use 0.03-0.12 on every cut.
- The 1.19 is one 10 um window at the west edge of the `embed_prov` SRAM (x 290-300, y 1117), where the `lpad_d2d_rom__x3.r` strip (1048 flops, 273 um tall) and the 549-bit `ist_rx_payload` chain pass.
- The actual defects are reach and stage seating: r2r 1145 um on 4724 captures, relay collapse 74, place wns -153 ps.

### native59: fine for congestion; relay tooling

777.6 x 518.4. Average use 0.26 or less; peaks 1.0-1.2 at x 250. r2r 765 um on 1515 captures.

### cb (17 types), sle_ctl, tt_ctlm: not judged on congestion

- cb: the 77f2 BAD is plan reach (legs 428-678 um). No 77f2 placement exists yet; REVIEW-NOW-QC's probes started 00:30. Earlier-plan notes show low channel density with piles at pin-row corners and a tap/flop pile in the central channel.
- sle_ctl: three legs up to 550 um. Probe in synthesis.
- tt_ctlm: col_v 0.998, GRT probe running.

## Review of QC-R3-SUL1ST

Its 00:51 census reached the same diagnosis independently: the column has the capacity (it measured 0.45 slw, 0.62 sle average) and the peaks are per-bit chains stacked on one x. Its plan is in-outline with no die growth unless the probe fails. I agree with the direction.

What is right:

- Channel bands across the full east column, feed-throughs in their own bands.
- Re-spacing the lane cores to widen the lane streets (slw south margin 129.6 to 69.1).
- No die growth: the su row has 0 um slack to the die east edge.

What to add or change:

1. **Include su_l0 now.** The census lists su_l0 as "not BAD-rated, change only if the tool finds the defect". The placed 77f2 items already show it (1.53-1.71 vertical, 1.65 horizontal).
2. **State a rank-orientation rule.** Bands alone do not fix a rank laid along its hop. Each rank should span its band's width for a north-south hop, and the gap height for an east-west hop in a lane street.
3. **Size the bands from bits**, using the table above, and check the sum per cut: sle 147 um of 207 um; slw 120-137 um of 129-143 um at the two landing-macro rows.
4. **Handle the slw landing-macro pinch explicitly** (re-shape to 50 um wide or less, or M7 over them). Lane re-spacing does not touch it.
5. **Lane gaps to about 60 um**, not just "wider": at 43 um the lane7 entry is 0.44-0.53.
6. **Do not gate on the 10 um proxy alone.** Gate the replay on average street use per cut plus GRT overflow. slw_su_l1 scored 1.49 and routes with 0 overflow; sle_su_l1's 2.59 lane routes clean and its real spot is elsewhere.
7. **Aim the first band at the lane4 east edge (x 433-455, y 250-290) on sle.** That is the only place GRT overflowed.
8. **Check horizontal bands too.** `geom_rules.py` has `col_v` but no `col_h`, so east-west piles on coreless types are invisible to AUTO-GEOM.

Does it cover the siblings? su_l1 yes (all four types). su_l0 only conditionally: make it unconditional. su_c is not covered and is a different problem (real shortage in the south core row); it needs its own row. glue, cb and the fw family do not need a street re-floor.

## Verdict list

| Family | Verdict | Fix | Die growth |
|---|---|---|---|
| su_l1 (slw x2, sle x2) | relay/station seat: tooling, plus small re-floor | bands + rank orientation; lane gaps to about 60 um; slw landing macros 50 um wide or less | 0 |
| su_l0 (slw, sle) | same as su_l1 | same row | 0 |
| su_c (slw x2, sle) | real congestion, moderate | south strip 60 to 90 um or more; through buses on M7 over cores; gaps 45 um or more | 0; fallback +50 um x |
| coll_core | real congestion, mild | SRAM column 1 east by about 27 um, 30 um spine | 0 |
| slw_st_a_v2 (x2) | relay/station seat: tooling | 54 um band for the 1574-bit bus | 0 |
| sle_fw (v1 x2, v2) | relay and tap: tooling | channel form for st_eo ranks; tap split; stage balance | 0 |
| slw_fw (v1, v2 x2, v3) | relay: tooling | channel form on the x 300 hub spine | 0 |
| glue | fine for congestion; relay tooling | stage seats and reach | 0 |
| native59 | fine for congestion; relay tooling | reach | 0 |
| cb (17) | relay (reach legs); congestion unjudged on 77f2 | relay taps; re-judge on the running probes | 0 |
| sle_ctl | relay (reach legs); unjudged | re-judge on the running probe | 0 |
| tt_ctlm | fine pending GRT | - | 0 |

Tool mapping: band and rank-orientation work is TOOL-WIREPIPE; relay collapse and stage seating is TOOL-STAGEBAL; taps over 1500 sinks (sle_fw, and the clock-on-macro / empty-tap flags on su_l1 and st_a) are TOOL-TAPASSIGN.

## Caveats

- su_c, coll_core and slw_st_a_v2 numbers come from 11-27 placements on 77f2, not from tonight's probes. D r002 touches su_c and st_a.
- The GRT probes are pre-CTS and at gcell level: they do not see clock buffers, hold fixes or pin access. REVIEW-NOW-QC's CTS + GRT continuations of the same probes are still running.
- The crossing model counts one crossing per net per cut and spreads it over the net's bounding box. It is a lower bound on demand; detours add to it.
- `ot-run --priority plan` refuses non-plan jobs ("type builds do not bypass memory admission"). I ran the GRT probes with normal admission instead of setting the override; epyc7 admitted them at once.
- I changed no plan, hold or kit. My only writes are under epyc7, intel1 and epyc8 `/srv/opentallas-scratch2/claude/FABLE-QC-CONGEST/`.

## Files

- Analysis scripts: `/tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f423-4eaf-829b-3bad2a9c2331/scratchpad/report1128/tools/cutprof.py`, `/tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f423-4eaf-829b-3bad2a9c2331/scratchpad/report1128/tools/seat.py`, `/tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f423-4eaf-829b-3bad2a9c2331/scratchpad/report1128/tools/grtprobe.sh`
- Renders copied locally: `/tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f423-4eaf-829b-3bad2a9c2331/scratchpad/report1128/qc/`
- Per-type profiles and seat tables: epyc7, intel1 and epyc8 `/srv/opentallas-scratch2/claude/FABLE-QC-CONGEST/prof_*.txt` and `seat_*.txt`
- GRT probe outputs: epyc7 `/srv/opentallas-scratch2/claude/FABLE-QC-CONGEST/grt_<type>/grt.log` (50-iteration runs) and `/srv/opentallas-scratch2/claude/FABLE-QC-CONGEST/grt8_sle_su_l1__cl5ea486db/` (`grt.log`, `cong.rpt`)
- Probe kits: epyc7 `/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/private/REVIEW-NOW-QC/`

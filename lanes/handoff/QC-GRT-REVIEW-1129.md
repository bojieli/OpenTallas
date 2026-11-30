# QC (qwen_compute) global-routing overflow review

Fable review, 2026-11-29 about 23:00 PST. Read-only: hub posts, kit logs, `congestion.rpt`, station/pin tables and existing review renders. No ODB was opened and nothing was written to the hub, lane dirs or repo.

Raw extracts are in `/tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/src/`, images in `/tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/img/`, the parser in `/tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/tools/cong.py`.

## Verdict per type

| Type | GRT overflow (3D log / 2D rpt) | Cause, measured | Recommendation |
|---|---|---|---|
| slw_hc2 cl6bcaba89 | 85,009 / 67,758+ | The 8 plan fences (util 0.6) added on 77f2. The same type without fences routed with overflow 0. | Do not relaunch. It is already SIGNED from the no-fence kit (eco2 x1, archived 11-29 09:53). Drop its retry key. |
| slw_su_c cl19bb38ef (and cl92142dac, sle_su_c) | 84,178 / 31,565 | 43 um west strip beside hard core `u_va` carries about 2,130 vertical bits against about 1,680 tracks. Two 439-bit input pad chains are parked in that strip. | Re-seat the two pad chains across `u_va` on M7 (0 cycles). Fallback: shift `u_va`+`u_vb` 47 um east. |
| sle_ctl cla4f6f12f | 73,888 / 64,310 | 73% is the `chd_q_1` R8 pad bank pile at x900-1000 y450-500. A second 10.3k spot at x300-400 y300-350 is not covered by the row in flight. | Keep row 4596195ff430, but run its probe to GRT (it stops at CTS). Add a re-site for the second spot. |
| cbn_q00 cld7bf7197 | 6,854 / 6,854 | 515x12 `u_pd12_na_i00` pad collapsed at x75-100 y775-850, all horizontal. | Tool fix e41514cf89b4 is the right fix. The comparison probe is dead; relaunch it. |
| cbn_q11 cl49ae4555 | 1,009,934 / 139,388+ | NEW. Landing rings `bc_i22`/`na_i22` hold 5,426/5,408 flops in a band that fits 2 rows. Sibling cl5cc92dfe has 2,993 flops, band fits 4, overflow 1,299. | Cannot sign. Stop this kit and find why its rings are 1.8x the sibling's. |
| coll_core | 2,255 / 2,255 | 1,215 at x50-100 y500-550 (`cland_shr_r_rx_i` ring), about 400 at x200-250 y1000-1100. | Not the blocker (TT -384, 410k cells are). No routing row needed beyond STREET row4. |
| slw_su_l1 cla2a78701 | 223 / 223 | One bin, x500-550 y250-300 (`u_ft_rsf_o`, `cland_x_su_c_i`). | No action; SUL1ST colfix row 9ee1a0f27826 is READY. |
| cbf_q11, cbf_q01, cbn_q01 cldd6ea846, cbn_q11 cl5cc92dfe | 3,582 / 2,178 / 1,547 / 1,299 (TYPE-STATUS, kits running) | Not analysed here. | Watch. cbf_q00 cl1b5a6458 routed DRC 0 from GRT overflow 677, so about 700 is routable; 2-4k is not proven. |

Calibration used throughout, from the GRT resource tables (derated, PG included): about 38.9 vertical tracks per um of width (M3 15.7, M5 13.5, M7 9.7) and about 47.5 horizontal tracks per um (M2 14.3, M4 15.5, M6 9.1, M8 8.6). All these types sit at 11-20% whole-die routing usage, so every overflow here is a local pinch, not a global shortage. Outline growth is not needed for any of them.

`congestion.rpt` stops at 20,000 gcells. The hc2 and cbn_q11 maps are therefore partial; their per-layer totals from the log are complete.

## slw_hc2 cl6bcaba89

**Measured (77f2 wave kit, epyc2 `.../qc_2100_combined_77f2_1126/items/slw_hc2__cl6bcaba89/gen/slw_hc2__cl6bcaba89`).**
Die 613.44 x 717.12 um, no macros, 483,599 instances, 15% utilization. Overflow by layer: M3 32,928, M5 14,096, M2 13,700, M4 9,546, M7 9,513, M6 3,093, M8 2,133.

| | 77f2 kit (8 fences) | R6V4 kit 11-25 (no fences), same die, same PLACE_DENSITY 0.5 |
|---|---|---|
| GRT demand | 9,848,867 (16.60%) | 5,346,145 (9.01%) |
| GRT overflow | 85,009 | 0 |
| Outcome | DRT pass 1 at 492,977 violations, cancelled | routed, DRC 0, TT -27.92, only fail hold_ff -1.49 ps |

**Driver.** `place_regions_data.tcl` has 8 hard fences `hc2_xl2_0..7`, util 0.6, on a 105-115 um pitch. Each fence is about 85 um square, so the streets between them are 20-30 um. GPL could not hold 0.5 inside them and raised density to 0.64-0.68; the smell review measured 0.787 local density. Hard fences evict every non-member cell, so the `u_xh2` write-data repeaters and buffers land in the streets. The density render shows the streets at 1.0. The overflow is in exactly those streets:

- horizontal street y150-175, x225-525: vertical use 21,665 vs capacity 15,419 in the worst 25 um bin (140%);
- vertical streets x200-225, x275-325, x400-425: horizontal overflow 300-3,300 per bin.

Top nets: generic buffer nets 51k, `u_xl2_#.g_fill_two_edges.pd` 6.4k, `u_xl2_#.wd` 3.6k, `u_xh2.lw_d_r` 3.4k.

The fences came from QC-HC2-REFLOOR (11-25) to stop leaf scatter (125 x 245 um per leaf). They did help timing: placed setup worst -4.5 ps against -27.9 routed on the no-fence kit.

**It is already signed.** TOOL-ECO `eco2` pilot x1 on the no-fence kit: `signoff.json` verdict SIGNED (minimal profile, 11-29 05:44), `ARCHIVED.json` verify OK, 3,833 files copied to `/archive/opentallas-signed-1106/intel1/.../TOOL-ECO/pilots/slw_hc2_cl6bcaba89_c/eco2/x1`. The type is absent from TYPE-STATUS, which lists unsigned types only. That is why it has no fix row.

**Options.**

| Option | Cost | Expected |
|---|---|---|
| A. Leave it signed, drop retry key `slw_hc2__cl6bcaba89@1:fix=8bee7f17203e` (kit_wave ce14a08913f) | 0 | No new run. A relaunch on 77f2 reproduces 85k: MULTIVT does not touch the fences. |
| B. Re-sign on 77f2 with fences at util 0.35-0.40 and pitch 140 um (streets 35-45 um). Fits: 3 x 4 fences need 420 x 560 um of a 613 x 717 die. | plan row + about 12 h kit | Street cross-section doubles and less is evicted. Leaf-to-leaf hops grow 33%, about 10 ps per hop. |
| C. Re-sign on 77f2 with fences removed or made GPL-only soft regions | plan row + kit | Measured form: overflow 0, TT -27.9 (inside the -42 gate). |

**Recommendation.** A now. If a current-plan re-sign is ever required, C first (it is the measured form), B only if C misses timing.

**Class sibling.** sle_hc0 cl38badc56 carries 9 fences with gaps of 7.0-10.5 um (QC-INT-R2-REV4), narrower than these. Its review already named "GRT congestion in 8 compact 88-um blocks" as a risk. A static rule in ADV-FENCE-GEOM would catch both: hard-fence street under 35 um, or fence util over 0.45, is a FAIL.

**Cheap verification.** Confirm the AGIdock INDEX row for the eco2 x1 record (I saw the archive receipt, not the index). For B or C, a place-only probe plus the street density read is enough to reject a bad pitch before GRT.

**Risk.** The signed DB is the old-plan form. If 77f2 changed this type's ports or latency, the re-sign is needed and A only defers it.

Images: `img/hc2_density.png` (fences and red streets), `img/hc2_paths.png`, `img/hc2_floorplan.png`.

## slw_su_c cl19bb38ef

**Measured (epyc9 `.../private/REVIEW-NOW-QC/slw_su_c__cl19bb38ef_1129003757/gen/slw_su_c__cl19bb38ef`).**
Die 1226.88 x 1399.68 um, 9 hard cores, 671,894 instances before GRT repair and 726,958 after, 36% utilization. Overflow by layer: M3 30,243, M7 24,521, M5 15,777, M6 8,079, M8 3,181, M4 2,108, M2 269. So 84% is on vertical layers.

2D map: 30,600 of 31,565 is in x0-150, y50-300. Elsewhere under 1,000 (x450-550 y550-650: 750; south-east corner: about 130).

**Geometry of the pinch.**

- `u_va` (qfd_dv_s8x_vmr, 250.56 x 216) sits at x43.2-293.8, y60.1-276.1. Its LEF blocks M1-M6 only; M7 and M8 are free above it.
- The west strip between the die edge and `u_va` is 43.2 um wide: about 1,680 vertical tracks.
- M7 over `u_va` at x43-115 adds about 700; M7 over `u_va` at x115-294 has about 1,740 and shows no overflow.

**What crosses the strip (from `io.tcl`, `istations.tcl`, `ft_stations.txt`).**

| Bus | Bits | Path |
|---|---|---|
| `u_lpad_x_su_l1_i` pad chain | 439 | stages r[0..4] seated at x21.6, y301 / 243 / 184 / 126 / 67, then east along y32 |
| `u_lpad_x_su_l1_p1_i` pad chain | 439 | stages r[0..6] at x21.6, y543 down to y70 in 79 um steps, then y32 |
| `x_su_l1_o` last hop | about 735 of 767 | from stations at x65-190 y299-349 down to west-face pins at y123-283, which face `u_va` |
| `cws1` feed-through | 517 | north pins x4-93 to south pins x22-115 (M7), last hop (69, 388) to (69, 9) |

Total about 2,130 vertical bits. The three strip-bound buses alone are 1,613 against 1,680 tracks (96%). Measured in the overflowed gcells: vertical use 38,001 vs capacity 33,983 at x0-50 y150-200 (112%). Top nets agree: `u_ft_cws1_o` 6.5k, `u_ist_x_su_l1_p1_o` 5.5k, `u_bout_x_su_l1_o` 3.1k, `u_lpad_x_su_l1_i.r` 1.6k, `u_lpad_x_su_l1_p1_i.r` 1.1k.

The east side has the mirror buses (`x_su_l0_*`) and the same 43 um strip, with no overflow. The difference is `cws1` plus where the pad chains were seated.

**Options.**

| Option | Change | Strip load after | Cost and risk |
|---|---|---|---|
| 1. Re-seat both pad chains over `u_va` | Move the chains east along y290-300 to x120-290, one 260 um hop across `u_va` on M7, land in the south strip. Station sites only. | 735 / 1,680 = 44% (plus part of `cws1`); over-core M7 878 / 1,740 = 50% | 0 cycles, hop under 405 um. Needs the plan layer field for over-core M7 hops (item 1.16, owner SUL1ST, built but not pushed). |
| 2. Shift `u_va` and `u_vb` 47 um east | Strip 43 to 90 um. The `u_vb`-`u_vc` gap goes 95 to 48 um. No core is re-shaped. | 1,613 / 3,500 = 46% | All seats that reference the two cores re-derive. `cws2` keeps 48 um of gap plus M7 over `u_vc`. |
| 3. Outline +50 um in x (earlier Fable fallback) | Strip 43 to 93 um | same as 2 | Moves north/south pin x for the neighbours; a die abutment change. Not needed. |
| 4. Widen the south strip 60 to 90 um (earlier Fable row) | | no change at the pinch | The measured overflow is not in the south strip (under 150 there). Drop it. |

**Recommendation.** Option 1, stacked on SUL1ST r4 row 1eaec28c9acb. If the probe leaves more than about 1,000, add option 2.

**Expected.** West-corner 2D overflow from 30.6k to under 1k, total 3D from 84k to a few thousand. This does not fix TT -473 or the 618k cell count; those are the r4 re-seat and the ring seats.

**Ring seats (QC-R3-OVERSIZE-R2).** `seat_v4.log` shows 11 input landing rings seated as hard cores, including `x_su_l1_i` and `x_su_l1_p1_i`. They cut cells; they do not remove any of the four buses above from the strip. One specific risk: the `x_su_l1_i` ring box sits on the west face at y293-384, directly above the strip mouth at y276-300, where `x_su_l1_o` and both pad chains enter. A fixed box there narrows the entry. The base-versus-ring GRT probes must read the west-corner overflow, not only the cell count.

**Cheap verification.** Before any kit: a static cut check from the plan tables (bits crossing y=276 at x<43.2 against 38.9 tracks per um). It reads 96% today and should read under 60% with the row. Then one place+GRT probe; the read is the x0-100 y60-280 bins.

Images: `img/suc_congestion.png` (HOT marks at the south-west), `img/suc_layout.png`.

## sle_ctl cla4f6f12f

**Measured (epyc7 `.../private/REVIEW-NOW-QC/sle_ctl__cla4f6f12f_1129003219/gen/sle_ctl__cla4f6f12f`).**
669,560 instances before repair, 721,035 after; 17.5% routing usage. Overflow by layer: M3 19,387, M2 14,908, M7 11,074, M4 10,782, M5 8,730, M6 6,062, M8 2,945.

| Region | 2D overflow | Use vs capacity in overflowed gcells | Drivers |
|---|---|---|---|
| x900-1000, y450-550 | 49,721 (77%) | H 78,332 / 65,393 (120%), V 99,694 / 81,322 (123%) in the worst bin | `u_r8b_strap_r8pad_u_rp_chd_q_1` 42.8k |
| x300-400, y300-350 | 10,316 (16%) | V 13,564 / 9,396 (144%) | `u_ist_b_hw_hc1_o` 7.7k, `b_tw_data_i_q` 2.4k |
| x850-900, y300 | 929 | | `u_rp_chd_q` |

**Row in flight.** QC-R3-SLECTL row `row_slectl_chdq.py` sha 4596195ff430: the bank, `_f.q` and `_f.r4` re-seated bit-sliced at the `u_ctl` north-east corner (862-972, 538-592), soft region util 0.22, 0 cycles. Gate c3 passed. Its probe (plan a1bb1e38fda2, epyc13) was placing at 21:27.

**Gaps.**

1. The probe goal is CTS. It will not measure GRT, and the bank is 77% of the overflow. The row was sized for timing (313 failing endpoints), not for routing.
2. The second hot spot is untouched. Two station groups (`b_hw_hc1_o` internal stations and the `b_tw_data_i` landing register) share one site at 144% vertical use. This is the co-site pattern already owned by QC-R3-STREET as C-FT-STATION-COSITE.
3. The new region is 110 x 54 um. The bank is 5 register rows by about 525 bits with a read mux whose select lines span the full width. Util 0.22 is low, but the horizontal select and mux wiring across 110 um is what overflowed before (H 120%). Not proven either way.

**Options.**

| Option | Expected | Cost |
|---|---|---|
| Continue the same probe to GRT | First measured answer on the bank | about 1 h GRT on a kit that already exists |
| Add a re-site row for `b_hw_hc1_o` stations and `b_tw_data_i` q (split to two sites 40 um apart) | removes about 10k | 0 cycles, station sites only |
| If the bank still overflows: widen its region to 160 x 54 um or split the bank in two halves by bit range | H demand per um drops by a third or more | 0 cycles; hop to `u_ctl` pins must stay under 405 um (394.8 today, so widening must go west along the core edge) |

**Recommendation.** Extend the probe to GRT now and add the second-spot re-site to the same row before it enters a form.

**Risk.** The 122 cross-tap endpoints on bits 518/519 (-148 ps) are a clock-tap item and stay open whatever the routing does.

Images: `img/slectl_layout.png`, `img/slectl_density.png`, `img/slectl_paths.png`.

## cbn_q00 cld7bf7197 (pad pile)

**Measured (epyc9 `.../private/REVIEW-NOW-QC/cbn_q00__cld7bf7197_1129003645/gen/cbn_q00__cld7bf7197`).**
Die area 2,179,160 um2, 69% utilization, 12.2% routing usage. Overflow 6,854, of which 6,797 horizontal. 6,585 of it is in one 25 um column, x75-100, y750-875: horizontal use 10,893 vs capacity 8,506 (128%) in the worst bin. Drivers: generic logic 3.0k, `pd12_na_i00_#` 0.6k, `pq_u_t_0_0_n_a` and `lk_u_t_0_0_n_a` 0.4k. This matches the STREET finding: the 515 x 12 `u_pd12_na_i00` pad was left to GPL and collapsed onto the `u_t00` `n_a` pin window.

**Fix.** Tool, not plan: `pad_chain_site.tcl` now recognizes segmented pads (main e41514cf89b4), enabled by `OT_PAD_CHAIN_SITE=auto` on cbn_q00 cld7bf7197, cbn_q00 cldbcda913 and cbn_q01 cldd6ea846. LANDFACE (street widening) was dropped by its owner, correctly: the 128% is flops, not a narrow street.

**Probe status: not running.** On epyc8, spec `QC-INT-R3/qwen_compute_cbn_q00__cld7bf7197_1130062625` died at gen at 22:40 PST: `FileNotFoundError .../QC-R3-STREET/probe_plan/zz_qc_street_base_r002d_1129.json` (the file is not on epyc8). Spec `..._1130062503` was cancelled at 22:33. I found no later launch. There are no pad-chain versus LANDFACE numbers to compare yet.

**Expected.** With the pad sited as 12 rows along the window, the pile should fall below the cbf_q00 level (677, which routed DRC 0).

**Cheap verification.** The owner's own recipe: resume the REVIEW-NOW-QC kit at place with goal grt on an rt that contains e41514cf89b4, on a host that has the plan file. Read the x75-100 y750-875 bins and the log line with the chain count (it printed "chains 0 of 0" before the fix).

**Risk.** GRT overflow is not what holds this type: TT estimate after GRT is -308 ps. CBREACH row 00e128ca8638 re-sites the same landing registers; fold one of the two, not both.

Image: `img/cbn_congestion.png`.

## Other QC overflow types

**cbn_q11 cl49ae4555 (new, worst on the die).** Sealed wave job on epyc10 `.../ot-jobs/cbn_q11__cl49ae4555-route-civil-redfish-1773635-1796012381/work`, die 1235.52 x 2540.16. GRT finished its 10 iterations at 1,009,934 total overflow (M3 291,931, M2 172,001, M4 158,744). Hot region x0-150, y0-200: horizontal use 49,113 vs capacity 29,572 (166%), vertical 33,835 vs 18,965 (178%). Drivers `u_cland_bc_i22` 52.7k and `u_cland_na_i22` 51.1k of the 139k reported. The place log says why: `ring:bc_i22` 5,426 flops and `ring:na_i22` 5,408 flops, "asked 3 rows, band fits 2, 43 columns". The sibling cbn_q11 cl5cc92dfe has 2,993 and 2,983 flops in bands that fit 4 rows, and overflows by 1,299. This kit cannot sign and falls under the cancel-unsignable rule. Its `flow_tag` reads `flow-20261108-ef-qc`; check whether the ring size is a real class difference or a stale kit input before any plan work.

**coll_core.** 2,255 total. 1,215 in x50-100 y500-550 from the `cland_shr_r_rx_i` ring and its input bank (vertical 8,025 / 6,952); about 400 at x200-250 y1000-1100 near the SRAM column that STREET row4 moves. Routing is not the blocker here.

**slw_su_l1 cla2a78701.** 223, of which 179 in one bin. Leave to the READY colfix row.

**sle_su_l1 cl5ea486db.** Not an overflow row any more: detailed route stopped at 24,743 violations. Same colfix row.

## What I could not verify

- The AGIdock INDEX row for slw_hc2 cl6bcaba89. I read the kit's SIGNED `signoff.json` and the archive receipt only.
- Whether 77f2 changed slw_hc2's interface against the signed old-plan DB.
- Placed cell counts inside the su_c west strip. The 2,130-bit load comes from pin and station tables, not from the routed DB or route guides.
- The coordinates of the hardened ring boxes in `rowplan_suc12.json`; the strip-mouth risk is inferred from the pin range of `x_su_l1_i`.
- Any result of the sle_ctl v2 probe (still placing) or of a cbn_q00 pad-chain probe (none alive).
- The hc2 and cbn_q11 maps beyond the first 20,000 overflowed gcells.
- cbf_q11, cbf_q01, cbn_q01 and cbn_q11 cl5cc92dfe: overflow numbers are from TYPE-STATUS only; their kits were mid-run.
- QC-R3-STREET and QC-INT-R3 were read by search, not end to end.

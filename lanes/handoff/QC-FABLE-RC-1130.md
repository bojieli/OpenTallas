# FABLE-RC-QC: sign-off blockers on the QC die (qwen_compute), 2026-11-30 00:57 PST

Read-only review. Scope: the 42 QC types that TYPE-STATUS (00:41 PST) lists as not signed off on plan r002h2 (a7d4afc1fb3e, applied 23:21). Numbers are from each kit's own final-stage logs, read tonight, unless a hub post is named. Only problems that block a named type are listed, ordered by types blocked. What tonight's `grt/QC.md`, `drt/REVIEW.md` and the PATHCENSUS table already say is not repeated; each item says what is new.

Not swept: kits on intel1, intel2, epyc2 and epyc13 that are not named below (the directory search timed out there).

## Summary

| # | Problem | Types blocked | Owner | Fix in flight |
|---|---|---|---|---|
| 1 | Station and relay seats released before placement (tool default on rt 0d5e8e1643ef) | 13 measured, about 29 relaunched rows exposed | TOOL-DEFAULTS / SHARED-GATES | default-off commit 9d2e8af085 on main, rt not promoted |
| 2 | nk hard-core input interface: lockup latch half cycle and early core tap | 17 cb types (8 in the ready row, 9 not) | PATHCENSUS-QC-HEAD / QC-INT-R3 | row C-NK-LOCKUP-HALF-CYCLE-1 ready, needs rt with 5c5d5c154c1 |
| 3 | cb landing pad and ring piles in the strip beside a hard core | 5 (cbn_q00 x3, cbf_q00_s2, cbn_q11 cl49ae4555), 1 more at risk | QC-INT-R3, QC-R3-CBQ11 | pad siting proven on 1; ring band row in probe |
| 4 | fw family: long single-cycle hops | 3 (slw_fw_v1, slw_fw_v3, sle_fw_v1 cl9d029624) | QC-R3-FW (lane silent) | fw row v2 ready, not in r002h2 |
| 5 | su_c: oversize plus west strip | 3 | QC-R3-OVERSIZE-R2, QC-R3-SUCPAD | two rows gated, GRT effect unmeasured |
| 6 | su_l1: rsn reset path and station column | 3 | QC-R3-SUL1ST ended; QC-ALLFIX | colfix row ready, "not a closer" |
| 7 | Single types: sle_ctl, coll_core, tt_ctlm, native59, coll_ucie, slw_st_a_v1 pvf82a6c28 | 6 | see section 7 | mixed |

No measured blocker on 10 types (section 8). cbf_q00 cl1b5a6458 is counted under item 2 only because it sits 1.4 ps inside the gate.

## 1. Seats released before placement (new tonight)

**What it is.** With `OT_TOOLPLACE=1`, `OT_TOOLPLACE_UNSEAT` releases the generator's station, relay and landing-station seats before global placement. Only face and landing rows stay fixed. rt/current is still 0d5e8e1643ef, which has the release on. Every r002h2 wave kit generated since 23:21 carries it.

**Measured on live kits (rt 0d5e8e1643ef unless noted).**

| Type | Seats released | Result |
|---|---|---|
| slw_fw_v1 clf51c11d8 cl592e3d37 (rt 2e8f) | 53,062 | post-place stop -2456 ps: `u_ft_rsf_o_7` to port `rsf_o`, one hop of 1115.6 um |
| slw_su_l1 clcc9d0155 (current plan) | 27,181 | post-place -453.6 (rt accd) and -111.1 (rt 0d5e); 2,949 of 6,043 pin registers over 60 um from their port, worst 477.6 um |
| slw_su_l1 cla2a78701 (rt db60) | 27,102 | post-place stop -438.1: `u_cland_rsn_i` to `u_ft_rsn_o_0`, path 1158 um for a 716 um span |
| slw_su_c cl19bb38ef (OVERSIZE-R2 base probe) | 60,410 | post-place stop -522.2; pad chains sited 0 of 1,586 |
| sle_ctl cla4f6f12f (SLECTL v2 probe, rt de668) | 108,065 | 5,062 bits over 580 um, 53 groups need a station (owner post 23:27) |
| cbf_q01_s2, cbx_q10 cl89936551, cbn_q00 cld7bf7197 | 37k to 42k | TOOL-DEFAULTS on/off pair, 00:46: -641 to -281, -1629 to -396, -1099 to -280 ps |
| cbf_q00 cl870de686 (rt 668d) | not read | post-place stop -1930.3: `u_run_in` to `u_srl_124`, 39 stages, path 2631 um |
| cbf_q00_s2, coll_core, cbx_q10 cl94a12200_h | 41,925 / 51,699 / 25,152 | still placing |
| sle_st_a_v1 cl18eece69, sle_st_a_v2 x2, slw_st_a_v1 x2 | 18k to 23k | post-place unchanged (-176 to -186, same as the no-release kits); 5.2k to 5.8k of 10.9k pin registers over 60 um, worst 970 to 1139 um |
| sle_fw_v2 cl69f5e854, slw_fe_v1 cl08d14f0d | 27,113 / 44,619 | post-place +46.4 and -49.5 (the 77f2 kit read +4.0) |

**Two side effects that matter for other items.**
- Pad-chain siting is disabled by the release: 0 of 514 chains sited on cbf_q00_s2, cbf_q01_s2 and cbn_q00 with it on, 514 of 514 with it off.
- Seat rows do not bind in a kit that releases seats. The probes of SUCPAD, OVERSIZE-R2, SLECTL v2, GLUE-R2 and FEV2 all ran with the release, so their readings do not measure the rows.

**Fix in flight.** Main 9d2e8af085 makes the release opt-in. Candidate f4b01c2413f9 was not promoted (DEFAULT-FLIP red); 44d35b4bc6fa has been qualifying since 00:41, promotion expected about 01:20. TOOL-DEFAULTS offered to cancel and relaunch the affected rows. TOOLPLACE-BOUNDED is comparing a bounded release (405 um) on S81 only.

**Proposed structural fix.**
1. After promotion, relaunch every QC row generated on rt 0d5e8e1643ef or earlier release-carrying rts (668d, c610, accd, db60, de668 and the 2e8f kits that show the release line). Their kits also carried the stale clock-landing sidecar until 00:04.
2. Add a kit preflight failure when the plan carries seats of a kind the kit env releases. That stops a row probe from reporting on an unbound row.
3. Re-run the five row probes above with the release off before any of those rows is folded.

**Residual after the fix.** None of the three cb types closes with the release off; what remains is item 2.

## 2. nk hard-core input interface (17 cb types)

**What it is.** PATHCENSUS (23:18, 00:36): lockup latch `u_lk_nk_*` opens on the falling edge, so Q arrives at 740 to 800 ps against a core pin required at 495 to 690 ps. Its row removes the latch on 8 types.

**New tonight, live wave kits on 77f2 after setup repair (TT):**

| Type | Stage | Setup | TNS | In the row |
|---|---|---|---|---|
| cbn_q11 cl5cc92dfe | GRT | -297.6 | -307,008 | yes |
| cbf_q11 | GRT | -227.7 | -23,480 | yes |
| cbn_q01 clab6e67f2 | CTS | -183.9 | -13,256 | no (no CTS read) |
| cbn_q01 cldd6ea846 | GRT | -164.8 | -6,630 | yes |
| cbf_q01 | GRT | -150.6 | -7,961 | no (read cancelled) |
| cbn_q01 cld9ff4c40 | GRT | -120.5 | -2,389 | no |
| cbf_q00_s2 | CTS | -87.8 | -403 | yes |
| cbx_q10 cl89936551_h / cl94a12200_h | place | -420.0 / -319.2 (TNS -310,519 on the first) | | no |
| cbf_q00 cl1b5a6458 | routed | -17.3, GRT gate -40.6 | | yes |

Setup repair does not move these: it added 18k to 28k cells per kit at CTS and 23 to 34 at GRT, and WNS stayed put.

**Types not covered by the row (9).** cbn_q00 cl622f65d2 and cldbcda913 (hold fails without the latch, -57 to -248, read on 11-17 / 11-20 kits), cbf_q01, cbn_q01 cld9ff4c40 and clab6e67f2, cbx_q10 cl89936551_h and cl94a12200_h, cbf_q01_s2, cbf_q00 cl870de686.

**Residual on types that are in the row.** PATHCENSUS's own before/after: cbn_q11 cl5cc92dfe -245 to -85 and cl49ae4555 -226 to -49 on `tap[0]`, both still below -42. cbx_q10 cl89936551 has 25 core pins at FF hold -14 to 0. cbn_q00 cld7bf7197 stays at -153 on its hop-latch paths.

**New observation on the _h pair.** The worst path `u_st.tap_d[0]` to `u_t30` spans 11.3 um but runs 558 um through 10 stages (472 um on the sibling). The kit has no seat release (rt 764dddfcc6a8). That shape is a pad or buffer detour, not distance; the kit models the 10 macro clocks as ideal at this stage, so the size of the miss is an estimate.

**Owner.** PATHCENSUS-QC-HEAD for the row, QC-INT-R3 to apply. QC-CB-SPREAD-R2, the listed owner of 14 of these types, is silent. The `tap[0]` residual, the two old-kit cbn_q00 types and the _h detour are UNOWNED.

**Proposed structural fix.**
1. Apply the row only on an rt that has 5c5d5c154c1. With an older bind the latches stay but the hold pads are zeroed (owner correction 00:43).
2. Read the 9 uncovered types with `lk_whatif.py` on current-plan CTS databases and extend the row. Do not carry the old-kit hold verdict on cl622f65d2 and cldbcda913 forward unread.
3. For `tap[0]` and the `u_pc_nk n_b` bits (525 um in a 185 to 300 ps window): clock the last pipe register of those bits from the core's own clock landing tap, so launch and capture share the early insertion. Zero cycles. The alternative, one more pipe stage, costs a cycle on a count-aligned lane.
4. On the _h pair, dump the 10 stages of the `tap_d` path. If they are hold pads, zero them the way the row does.

## 3. cb landing pad and ring piles

**New tonight.**
- **cbf_q00_s2**: GRT overflow 148,151 on the wave kit (epyc10, rt 764dddfcc6a8, max 45/35). The 2D report (first 20,000 gcells, 67,427) puts 17,129 horizontal in x50-100 y750-900 and about 7,900 in x50-150 y1000-1200. Same place and shape as the cbn_q00 pad pile. TYPE-STATUS shows this type only as CTS setup -74.9.
- **cbn_q00 cld7bf7197**: pad-chain siting proven by QC-INT-R3 (23:57): overflow 987 (was 45,231 and 6,854), TT -25.5 at GRT. It works only with the seat release off (item 1).
- **cbn_q11 cl49ae4555** (1,009,934): QC-R3-CBQ11 found the ring size is real (DEPTH 8 on 70 crossings). Its 4-rect band probe placed at 00:47 with local density 0.815 to 0.662; GRT is running.
- **The 1k to 3k overflow on the other cb kits is mostly not congestion.** cbf_q01 (1,942): 1,901 of it sits in gcells with zero horizontal capacity, one net per gcell, on `u_cland_bc_i02`, `u_cland_nb_i12`, `u_cland_origin`. cbf_q11 (3,292): about 1,280 is the same kind on `u_cland_bc_i22` / `u_cland_na_i22`. These are ring nets ending on pins inside blocked gcells. cbf_q00 cl1b5a6458 routed to DRC 0 from 677 of the same kind.
- **cbf_q11 has one real pinch**: x0-100 y100-200, vertical use 26,588 against capacity 25,198 (105%), 1,390 over, driven by `u_cland_bc_i22`. It is the strip west of `u_t22`, the same strip as cbn_q11.

**Types blocked.** cbn_q00 cld7bf7197, cl622f65d2, cldbcda913; cbf_q00_s2; cbn_q11 cl49ae4555. At risk: cbf_q11.

**Owner.** QC-INT-R3 (pad siting), QC-R3-CBQ11 (ring band). cbf_q00_s2 and the cbf_q11 strip are UNOWNED.

**Proposed structural fix.**
1. Make `OT_PAD_CHAIN_SITE=auto` the QC die default (STREET's standing recommendation) and add a kit check that fails when a type has pad chains and 0 are sited.
2. Give cbf_q11's `bc_i22` band the same extra row that CBQ11 is proving on cbn_q11; the strip geometry is shared.
3. Exclude zero-capacity gcells that hold a ring pin from the overflow figure in TYPE-STATUS, so cbf_q01, cbn_q01 and cbn_q11 cl5cc92dfe stop reading as overflow types.

## 4. fw family (3 types)

- **slw_fw_v1 clf51c11d8 cl592e3d37**: -2456 ps post-place, output station 1115.6 um from its port. Caused by item 1 on this kit. The kit before it failed gen_lint (SEAT-MISS 1068, fixed on main 598a67cfc410), so there is no reading with seats fixed. Owner in TYPE-STATUS: unknown, so UNOWNED.
- **sle_fw_v1 cl9d029624**: routed -53.6, one endpoint, `u_bin_flt_stm_i` to `u_ist_sc_eo`, 1258 um direct. New: the near-miss ECO on that database cannot fix it (VT swap and resize no change, buffering worse at -65.6). The replacement kit with the fw row (epyc13, rt 59deba30ed38) reads GRT TT +63.9, overflow 0, and is in route.
- **slw_fw_v3**: routed -69.4 and internal hold -4.3. ECO is loading (no result). Two wave kits are in place and GRT.

**Fix in flight.** fw row v2 a31468b082bd (band on st_eo/st_wo, `OT_ARF_RDOWN` on 9 types) is gate-ready on r002g. It is not in r002h2. It must travel with arf RTL 9b8ed54a5505 and the proof json.

**Proposed structural fix.** Fold fw row v2 into the next form. For the cl9d029624 path, the 1258 um hop needs a station on `flt_stm` in the plan, not an ECO; check that the row's band places one within 405 um.

## 5. su_c (3 types: slw_su_c cl19bb38ef, cl92142dac, sle_su_c)

Unchanged from tonight's GRT review: 618k cells, overflow 84,178 in the 43 um strip west of `u_va`, TT -473.5.

**New tonight.**
- SUCPAD row 0d99e377a87f is gate-ready on r002h2: static strip cut 95.7% to 43.6%. Its own figures leave cl92142dac at 74% and sle_su_c at 61%, from `x_su_l1_p1_o` relay sites up the west margin, which the row does not move.
- OVERSIZE-R2 ring row: std cells 361,115 to 245,492 with 11 hard rings. Gated on r002g, not r002h2.
- Neither has a valid GRT reading. The OVERSIZE-R2 base probe on r002h2 released 60,410 seats and stopped post-place at -522.2 (`cland_reader_start_x_su_l1_p1_i` to its landing, path 771 um for a 567 um span). The SUCPAD probe runs on the same rt.

**Proposed structural fix.** Re-run both probes with the release off. Add the `x_su_l1_p1_o` relay sites to the SUCPAD row for cl92142dac and sle_su_c (74% and 61% are not a margin). Re-seat the ring row on r002h2 with the SUCPAD row applied first, and read x0-100 y60-280.

## 6. su_l1 (3 types)

- **sle_su_l1 cl5ea486db**: new: detailed route never converged. 26 iterations, floor 3,113 to 3,405, then 24,743; stopped by the no-progress rule at 20:16. GRT overflow 3,923. Owner QC-ALLFIX, no fix seen.
- **slw_su_l1 cla2a78701**: GRT overflow 223, GRT TT -82.7 after repair (TNS -2,875). The setup miss is new against the overflow-only row in TYPE-STATUS.
- **slw_su_l1 clcc9d0155**: -111.1 at place on the current plan, with item 1.
- Common path on all three: `u_cland_rsn_i` to `u_ft_rsn_o_*`, 388 um direct, 1025 to 1191 um routed, 10 to 18 buffers.

**Fix in flight.** Colfix row 9ee1a0f27826 is ready but its owner calls it "partial gain, not a closer" (column fill 4.07 to 2.78 and 1.91). The lane has ended. It does not touch the rsn path.

**Proposed structural fix.** Add a station on `rsn` between the landing ring and the first feed-through register (the hop is 388 um direct but routes 2.6 to 3 times longer around the cores), or move the `rsn_o` feed-through lane to the ring's side of the core. Then fold the colfix row and run sle_su_l1 to route as the test.

## 7. Single types

| Type | Measured | Fix in flight, owner | Proposed |
|---|---|---|---|
| sle_ctl cla4f6f12f | CTS -138.9, GRT overflow 73,888 (77f2). v2 probe: post-place -255.0, TNS -163,548, 409,877 cells, with 108,065 seats released | row 4596195ff430; QC-R3-SLECTL | re-run the v2 probe with seats fixed and to GRT; the bank row has never been measured bound |
| coll_core | GRT TT -415.1 after repair (repair made it worse from -383.9), overflow 2,255, 410k cells | r002h2 wave kit placing with 51,699 seats released; QC-SLECTL-RRL + QC-ALLFIX | relaunch after item 1; STREET row4 cc56b48d299d is still not in a form |
| tt_ctlm | routed -98.4, 13 distance endpoints (`u_pm/rd_out` to flops, 406 um direct, 683 routed). r002h2 kit (outline 778 to 553 um wide): CTS setup -233.0, TNS -85,381 (kit corner) | wave kit in setup repair on epyc9; QC-ALLFIX | the narrower outline has not improved CTS; seat the `rd_out` capture flops at the memory pins, one row per bank |
| native59 | routed -86.4, 249 logic-depth endpoints (`u_svc.fs` to `kernel_request_tag`). New kit at CTS: -90.9 to -38.1 after repair (5,267 cells) | QC-R3-N59 probe at pre-GRT hold repair; ECO on the old database at round 1 | -38.1 at CTS leaves 4 ps; the service decode needs a register split, not repair |
| coll_ucie | detailed route 3 violations (11-26 kit); held because the licensed Gen5 PHY is absent | none; QC-INT-R3 | not a layout problem; stays held |
| slw_st_a_v1 clfc5867a6 pvf82a6c28 | internal hold -1.9 | ECO: hold repaired in its own session with 3,092 buffers, re-routing 5,838 nets, setup -9.4 kept; QC-STA-HOLD | none needed if the re-route ends at DRC 0 |

## 8. No measured blocker (10 types)

- **st_a, 7 types** (sle_st_a_v1 x2, sle_st_a_v2 x2, slw_st_a_v1 clb036e152 and pvdf8e5ca4, slw_st_a_v2 cl9f076a5c). TYPE-STATUS says "failed after grt, RSZ-0060". That line is the hold-guard buffer cap, caught and continued. Kits read GRT TT -7.4 to -11.7 on one endpoint, FF hold +38 to +40, overflow 0, and are in detailed route (iteration 1 to 2, 13.5k to 15.4k violations, falling). Their newer r002h2 relaunches carry item 1.
- **sle_fw_v1 clf58b4dfb, sle_fw_v2 cl69f5e854**: GRT TT +68.6 and +15.5, overflow 0, in route. The +15.5 is inside the measured GRT-to-routed spread (-57 to +48).
- **slw_fe_v1 clfe325744 cl08d14f0d**: CTS +81.9, in GRT.

## What I could not verify

- The seat-release count on kits on intel1, intel2, epyc2 and most of epyc13.
- Whether 44d35b4bc6fa promoted after 00:57.
- The 10 stages of the cbx_q10 _h `tap_d` path (place report not opened).
- The zero-capacity reading on cbn_q01 and cbn_q11 cl5cc92dfe (parsed cbf_q01 and cbf_q11 only; the cbn_q01 parse returned nothing).
- cbf_q00_s2 beyond the first 20,000 overflowed gcells; its GRT was still in repair.
- The corner of the tt_ctlm CTS figure.

Working files: `/tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/rc1130/qc/` (sweep.out, k2.out, TS2.tsv, posts/).

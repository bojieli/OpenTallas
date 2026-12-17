## 2026-12-17 04:15 UTC (12-16 20:15 PST) PHASE 1 FINDINGS [S81-SVC-OWNER (Sonnet) -> COORD]

Read-only. Nothing stopped, paused, launched (apart from two read-only AUTO-GEOM dumps under ot-run, below), merged or edited. Labels: EXTRACTED = read from a file or process, ESTIMATE = my inference. Sources: BLOCKERS.tsv and GAP-AUDIT/GAP-UNITS.tsv (19:20 PST), GAP-AUDIT/raw probes, posts S81-SVC-DSDV-LANE, S81-SVC-HI-STACK, S81-SVC-HI-RELAUNCH, PLACE-S81-SVC, GRT12-FAMILY-TABLE-1217 (Rev 2 + Addendum 2), NOPROG-FIX-1115, REVIEW-R79-1217, S81-DSDV-OUTLINE; live `docker ps` on epyc7/8/9/10/13/14/intel3 at ~03:55 UTC; kit logs and config.mk read directly.

### 0. Headline

1. 19 units: 8 have live jobs (14 containers), 11 have none (9 DEAD after a GRT overflow stop, 2 kit dirs gone). No unit has a routed example. No live job has a GRT final table yet. Every overflow number for a dead unit is a CAPPED-REPORT sum (10,000/direction) unless marked 2D.
2. One failure class explains most wasted time and is unowned as a fix: the DPL legalizer hang (`3_5_place_dp` silent on "DPL-1101 Legalizing using diamond search"). Live now: svc_lo rs__t3 (17.1 h silent) and the epyc7 job of rs__t7 (16.7 h silent). Earlier reproductions: hi rs__t1 (18 h, stopped by exact unit by S81-SVC-HI-RELAUNCH), hi pvso_entry__t1 (6.2 h on epyc8 and epyc10). The intel3 job of hi rs__t1 (lane DPL-HANG) is a fourth repro attempt, now in the same DPL-1101 line.
3. The dsdv C finding does repeat for svc, measured (section 4): 48,750 of 212,873 captures (22.9 %) exceed 405 um on svc_lo rs__t5 and 37,552 of 79,379 (47.3 %) on svc_hi rs__t5_att. But it is not an u_xg-like single router: it is spread over many register pairs. And r2r is advisory; I have NO evidence that it limits GRT overflow, which is the actual stage-1 blocker.
4. Seven of the 14 jobs run an M8 kit (rule: M9 default, never M8, M10-M11 only as a COORD row). Listed in section 2.

### 1. Census (one row per unit)

Final-table overflow: NONE measured yet for any live unit (the first GRT-0096 table in each log is the pre-iteration 0 % table; extra iterations still running). Dead rows give the capped NEXT_ITERATION sum (EXTRACTED GAP-UNITS / GRT12 table). "Last touched" = lane named in the kit path or tally (GAP `lanes_from_paths`); the registered owners a4379739a43c9dda5 (DSDV-LANE) and a77b9d000e862aca7 (HI-STACK) are not live; DSDV-LANE last posted 12-16 00:44, HI-STACK 12-16 18:11 PST.

| unit | state | host / jobs (container) | stage, log age | layer | overflow (kind) / class | last touched |
|---|---|---|---|---|---|---|
| svc_hi_dsdv_svc_pvso_entry__t1 | RUNNING 2 jobs | intel3 3319573 (arm L), 3313904 (arm G) | floorplan (pdn), 0 h; cpu 0.2 h | L: M11 (config.mk, exception), G: M9 | none yet. Reference arm (row spread gap 43.2, M9, epyc10): 2D 1,446,553 at it.4 -> 1,111,169 at it.6 (H 739,039 V 372,130) (HI-RELAUNCH 14:58); capped 53,912 at it.10 (HI-STACK ref) | S81-SVC-HI-STACK 12-16 18:11 |
| svc_hi_dsdv_svc_pvso_entry__t1_rs | DEAD cts | none | -- | M9 | 262,028 capped, DIE-WIDE / grow-outline; "placement diverged 1.38x, row spread refused, 147 macros above rows" | S81-SVC-HPWL-ARMS (armA2), HI-RELAUNCH |
| svc_hi_dsdv_svc_pvso_entry__t2 | DEAD cts | none | -- | M9 | 38,171 capped, OVER-MACRO / widen-channel | S81-NOMOVER (1215225527) |
| svc_hi_dsdv_svc_pvso_entry__t2_rs | DEAD, kit gone, no wave row | none | -- | -- | last known 75,550 capped (DSDV-LANE 12-14); 58,099 (pvso2rs_ex), 49,681 (wave attempt_6): H~=V, "global over-subscription" in a 501 um strip | S81-SVC-DSDV-LANE (dens_pvso_t2rs, epyc7, 12-14) |
| svc_hi_dsdv_svc_rs__t1 | RUNNING 1 job | intel3 2190284 (DPL-HANG-1216) | place, in `3_5_place_dp` (DPL-1101 line, log 0.1 h at probe; cpu 0.6 h) | M8 (config.mk) | none | DPL-HANG a6357700d36557b83 |
| svc_hi_dsdv_svc_rs__t3 | DEAD cts | none | -- | M9 (evidence 0/5 in GRT12 table: not confirmed by GRT-0021) | 21,998 capped, NOT-CONGESTED, H 17,599 / V 4,399, hotspot [387,1075,430,1118] | S81-RESEAT-REAL2 |
| svc_hi_dsdv_svc_rs__t4_att | DEAD cts | none | -- | M9 (5/5) | 44,784 capped, LOCAL-DENSITY, hotspot [0,1075,43,1118] on die edge x=0 | S81-SVC-EXEC |
| svc_hi_dsdv_svc_rs__t5 | DEAD, kit gone, no wave row | none | -- | -- | last 94,413 capped | S81-SVC-DSDV-LANE (dens_rs_t5, 12-14) |
| svc_hi_dsdv_svc_rs__t5_att | DEAD cts | none | -- | M9 | FINAL_OVERFLOW 226,766 capped, DIE-WIDE / grow-outline; macros 53 % of die, H 88.9 % (M4 63,595 M6 52,596 M8 79,176, M9 7,143) | S81-SVC-HI-RELAUNCH (t5att_s13) |
| svc_hi_dsdv_svc_rs__t6 | DEAD cts | none | -- | M9 | 46,257 capped, NOT-CONGESTED | S81-RESEAT-REAL2 |
| svc_hi_dsdv_svc_rs__t6_rs | DEAD cts | none | -- | M9 | 80,633 capped; 2D 577,292 (GRT-9130 it.9; table total/capped ratio shows saturation); OVER-MACRO; COORD ruled NO-GO | S81-SVC-HPWL-ARMS |
| svc_lo_dsdv_svc_rs__t1 | RUNNING 2 jobs | epyc10 2994929 (dens_gpl9_lo1); epyc13 3950116 (HPWL-ARMS t1_VID1_armA) | epyc10: global place, ~49 h, 69.5 cpu-h; epyc13: GRT extra iteration 9/10, log 1.9 h old | epyc10 M8 (PLACE_DENSITY 0.35); epyc13 M9 (GRT-0021 M9) | none; armA preflight ROUTECUT predicts H 144,361 V 274,155 (51 cuts, estimate) | S81-SVC-DSDV-LANE / S81-SVC-HPWL-ARMS |
| svc_lo_dsdv_svc_rs__t2 | RUNNING 1 job | epyc7 157973 (S81-NOMOVER) | global place, 0.0 h, 23.7 cpu-h; gpl_overflow best 0.2951 last 0.5733, stagnant 15.5 h | M9 (stack13_kit.json) | none | S81-NOMOVER |
| svc_lo_dsdv_svc_rs__t3 | RUNNING 1 job | epyc7 3148405 (S81-SVC-STACK13 rs__t3_s13place) | `3_5_place_dp`, log 17.1 h old (last line DPL-1101) | M9 | none | S81-SVC-STACK13 (STACK13 post says empty file; owner unknown/dead) |
| svc_lo_dsdv_svc_rs__t4 | DEAD cts | none | -- | M9 | 33,032 capped, NOT-CONGESTED (CT_LOT4_WIDE) | PLACE-S81-SVC / S81-LANE |
| svc_lo_dsdv_svc_rs__t5 | RUNNING 2 jobs | epyc13 3496990 (HPWL-ARMS t5_armA), epyc14 3174372 (t5_armD) | GRT extra it. 8/10 (0.2 h) and 7/10 (0.25 h) | both M9 (GRT-0021) | none; preflight ROUTECUT: armA H 15,647 V 6,150 (21 cuts); armD H 98,790 V 121,570 (32 cuts) | S81-SVC-HPWL-ARMS |
| svc_lo_dsdv_svc_rs__t6 | DEAD cts | none | -- | M9 | 50,509 capped, LOCAL-DENSITY, V 26,829 | S81-SVC-EXEC |
| svc_lo_dsdv_svc_rs__t7 | RUNNING 2 jobs | epyc10 2825911 (rowt7_cp); epyc7 3416314 (STACK13 t7_s13place) | epyc10: global place ~48 h, 70.6 cpu-h, gpl best 0.2268 last 0.4129, stagnant 38 h; epyc7: `3_5_place_dp`, log 16.7 h old | epyc10 M8; epyc7 M9 | none | S81-SVC-DSDV-LANE, S81-SVC-STACK13 |
| svc_lo_dsdv_svc_rs_w__t1 | RUNNING 3 jobs | epyc7 811913 (armD), epyc7 3064117 (armE), epyc9 2711907 (armC) | GRT extra it. 9/10 (armD, armE), it. 5+ (armC); logs 1.3 h / 0.2 h / 1.4 h old | ALL THREE M8 | 2D at it.8 (armD = armE, identical to the digit): 2,643,464 (H 459,188 V 2,184,276); armC 2D 9,038,566 at it.5 | S81-SVC-HPWL-ARMS |

AUTO-GEOM verdict / cong_class: cong_class is in the dead rows above (NEXT_ITERATION). I found no cached svc auto_geom.json; I measured two (section 4). Both FAIL (advisory).

### 2. Stuck or pointless jobs (evidence; nothing stopped)

Exact container names. "Pointless" = the unit has a better-situated sibling job or the job is in a class that has not converged.

| job (host) | class | evidence | note |
|---|---|---|---|
| dpkit-svc_lo_dsdv_svc_rs__t3-3148405 (epyc7) | DPL hang | NOPROG-FIX: "no new meaningful log line for 16.1 h; last DPL-1101 Legalizing using diamond search"; process in detail_place.tcl, 59,861 cpu-s; last log write 1797418713 (17.1 h before 1797480139) | the only job of this unit; M9 |
| dpkit-svc_lo_dsdv_svc_rs__t7-3416314 (epyc7) | DPL hang | same line, log write 1797419903 (16.7 h), 58,888 cpu-s | the STACK13 M9 job of rs__t7 |
| dpkit-svc_lo_dsdv_svc_rs__t1-2994929 (epyc10) | global-place diverge, superseded | NOPROG "SLOW gpl_overflow best 0.217 last 0.4656 rows 8057; stagnant 40.0 h"; 69.5 cpu-h; M8 kit | unit also has an M9 job in GRT (epyc13 3950116) |
| dpkit-svc_lo_dsdv_svc_rs__t7-2825911 (epyc10) | global-place diverge, superseded | "best 0.2268 last 0.4129; stagnant 38.0 h"; 70.6 cpu-h; M8 kit | unit also has the M9 job above (itself hung) |
| dpkit-svc_lo_dsdv_svc_rs__t2-157973 (epyc7) | global-place diverge | "best 0.2951 last 0.5733 rows 1932 window-gain 19.3 %; stagnant 15.5 h" (R79 "stagnant 15 h" confirmed) | M9; log still writes, so it is not silent, but the overflow is rising |
| dpkit-svc_lo_dsdv_svc_rs_w__t1-811913 (armD) and -3064117 (armE) (epyc7) | duplicates | route logs: all eight GRT-9130 lines identical to the digit (it.1 2D 6,346,186 ... it.8 2,643,464); same die 1512x2946.24, same M8 | one result measured twice; both M8; 2D 2.6 M is ~130x the 20,000 abort line (ESTIMATE: stops at it.10) |
| dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 (armC, epyc9) | diverge, M8 | 2D 12.6 M at it.1 to 9.0 M at it.5 (H 2.08 M V 6.96 M) | third job of rs_w__t1 |
| dpkit-svc_hi_dsdv_svc_rs__t1-2190284 (intel3) | known-hang repro | `detailed_placement -use_diamond_legalizer -max_displacement "400 400"` then "Diamond search max displacement: +/- 7407 sites horizontally, +/- 1481 rows" and DPL-1101; util 71.1 %, fixed 1,715,880 of 2,583,473 um2; M8 kit | diagnostic of lane DPL-HANG (empty post); last 3 identical runs hung 18 h (HI-RELAUNCH). Not mine to touch |
| dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3319573 / -3313904 (intel3) | not stuck, predicted not to clear | both in floorplan pdn; HI-STACK pre-registration: P(total < 20k) < 10 % each; reference arm total 2D 1.1 M at it.6 | R79 W2 stands; arm L is M11 (exception row not seen by me: COORD to confirm it exists) |

Not duplicates (deliberate arms of different placements): svc_lo rs__t5 armA (epyc13 3496990) vs armD (epyc14 3174372); preflight predicts armD far worse (121,570 V vs 6,150 V), so armD is the likelier to be pointless, but it is in iteration 7/10 and cheap to let finish. svc_lo rs__t1 arms (epyc10 vs epyc13) are different stages of the same unit.

CPU-hours spent in the diverge class right now (EXTRACTED NOPROG/probe): rs__t1 epyc10 69.5, rs__t7 epyc10 70.6, rs__t2 23.7, plus DPL-hung t3 16.7 and t7 16.5: about 197 cpu-h in jobs with no forward motion. Owner rule respected: I stop nothing; the exact units are listed for COORD.

### 3. pvso_entry__t2_rs and the NEVER-STARTED set

- `svc_hi_dsdv_svc_pvso_entry__t2_rs`: BLOCKERS DEAD-KIT-DIR-GONE-NO-SCHEDULER-ROW. The probe K line shows `.../private/S81-NOMOVER/svc_hi_dsdv_svc_pvso_entry__t2_rs_1215225527/gen/...` = GONE; its sibling `..._pvso_entry__t2_1215225527` still exists and reached 4_cts (3_place 1797441526, 4_cts 1797445049). History on record: DSDV-LANE density arm dens_pvso_t2rs on epyc7 (DIE 501.12 x 2911.68, PLACE_DENSITY 0.35, 12-14), capped 75,550 / 58,099 / 49,681, H~=V "global over-subscription: RS content + 136 ingress SRAM in a 501 um strip; opening the sx_hrow channels made it worse". I did not find who deleted the kit (not stated in any post I read; unverified). Same for `svc_hi_dsdv_svc_rs__t5` (kit gone, 406.08 wide strip). Both have attempts 0 in GAP and "no-wave-row".
- NEVER-STARTED: BLOCKERS has one row, 4 units, "no process, no queue client, no kit dir; scheduler no-wave-row": `ot_hdc_v41x_attn_tr_x#60.48x259.2/file-9533b764b5f1`, `...file-e50be749f750`, `...file-e63b55546e4b`, `...file-f26bdfaf7e18` (tally owner S81-SVC, owner lane S81-LANE a092420680d3e203c, which is not live; first seen 12-08). These are hdc_v41x attn_tr_x sub-files, not svc_* units, and appear in the S81-SVC tally bucket; I have not investigated what they are beyond the row (phase 2 candidate: they need a launch or a stated reason).

### 4. Structural cause: r2r > 405 um, measured on svc placed databases

Method (EXTRACTED): the AUTO-GEOM tool of S81-DSDV-PREFLOOR (tools/geom_check.sh, geom_rules.py, GRT off, `--all-kits --outline-self`) read-only on a placed `3_5_place_dp.odb`, run under ot-run (24 GB, 4 threads), plus `r2rbreak.py` (imports geom_rules, `r2r_metrics(capture_pairs=...)`). Scratch: epyc13 /srv/opentallas-scratch2/claude/S81-SVC-OWNER/geom_t5, epyc10 .../geom_t5att (~200 MB each; deletable). Pre-registration honesty: before running I recorded privately "svc_lo t5 r2r_count 500-8,000"; the result (48,750) missed it 6x.

| | svc_lo rs__t5 (HPWL-ARMS t5_armA, M9, 1512 x 2946.24) | svc_hi rs__t5_att (HI-RELAUNCH t5att_s13, M9, 1105.92 x 2877.12) | dsdv C t4 (PR #152 evidence) |
|---|---|---|---|
| captures > 405 / all | 48,750 / 212,873 (22.9 %) | 37,552 / 79,379 (47.3 %) | 19,869 / n/a |
| r2r max / median of the long ones / p90 | 4,284.7 / 1,096 / 2,258 um | 2,637.6 / 1,146 / 1,828 um | 1,696 / n/a |
| long captures over 810 / over 1,215 um | 31,602 / 22,018 | 24,432 / 17,021 | -- |
| relay_collapse (AUTO-GEOM) | 713 (chains 11,908) | 1,088 | 4,184 |
| other FAILs | pin_reg_p90 94.4, pin_reg_max 395.8 (attn_i1[...]), std_band 0.943, channel_h 2.65, channel_v 4.05, col_v 3.85, clock_reach 356.7, clock_tap_sinks 4,506 | aspect 2.60, pin_unreg 5,759, channel_h 1.96, channel_v 2.91, col_v 2.91, clock_tap_sinks 4,610 | fill, empty, channels |

Needed relay stages if every long capture were relayed to ceil(span/405)-1 (the PR #152 rule): t5 histogram {1: 17,146, 2: 9,584, 3: 7,395, 4: 4,856, 5: 8,371, 6: 1,193, 7+: 203} = about 128,500 flops (ESTIMATE of bits x stages); t5_att {1: 13,119, 2: 7,411, 3: 12,239, 4: 2,745, 5: 1,571, 6: 466} = about 86,300 flops. At ASAP7 DFF area ~0.3 um2 (ESTIMATE) this is about 0.03-0.04 mm2, ~1 % of a 4.4 mm2 die: the area cost is small, the RTL and latency cost is the cost.

Concentration: every endpoint is under `u_bound` (flat hierarchy), so there is no u_xg-like single module. The dominant pair is the attention engine source registers `u_bound.g_u_rsv_*_u_u_att_u_eng_src_fb..._q` to `..._u_att_pvq`: 8,188 of 48,750 (16.8 %) in t5 and 6,113 of 37,552 (16.3 %) in t5_att. The top 15 launch-capture groups cover 28,003 (57 %) in t5. Others: boundary in/out (`u_bin_attn_i* -> u_lpad_attn_i*` 1,746 / 2,959; `u_u_rsv_*_u_sx -> u_bout_attn_o*` 2,073; `u_u_ctrl_* -> u_bout_dfi_o*` 1,368) and the hcore engine chains (`g_srx_u_ld -> g_xsi_u_l` 3,254 / 2,401).

Answer to the question: YES, the svc family has the same kind of cause (over-405 um register-to-register paths that need relay stages), larger than dsdv t4 in count and span, but distributed (top group 17 %), so one ring-router relay arm will not clear it; and (EXTRACTED) it is placement-dependent: these are two particular placements. I cannot say it drives GRT overflow: relays shorten the per-stage reach (a timing / AUTO-GEOM legality fix) but do not remove the wire demand between the same macros (ESTIMATE). The stage-1 blocker is GRT overflow, so relays alone should not be sold as the route fix.

### 5. Up to three structural arms (nothing launched; need COORD ruling)

All three change plan/RTL/macro, not just the outline. Each needs a private plan/RTL candidate by script + receipt + plan_gate_pre control + scoped strict bind, M9 three flags, independent review before any merge.

**Arm A: relay stages on the att-engine pvq/source group and the u_bound chains (RTL).** Add K = ceil(span/405)-1 register stages on the groups in section 4 (first target `att_eng src_*_q -> att_pvq`, then bin/lpad/bout and sx). Prediction (ESTIMATE): r2r_count falls by about the targeted share (17 % for the first group, up to ~57 % for the top 15); r2r max stays > 405 where pin-face stations collapse (relay_collapse 713 / 1,088); GRT overflow change unknown, I predict < 10 % because no wire demand is removed; latency up by K cycles per group (advisory; lower-rate/multicycle accepted by owner 12-03). Cost: RTL change in the svc generator (file not located in phase 1) plus equivalence (PENDING, owner 12-09); area ~1 %; one example, 6-17 h to a GRT number. Low priority for the Dec 31 stage-1 goal unless a placed-scan gate is wanted.

**Arm B: open the hcore for over-the-macro routing (macro re-harden).** EXTRACTED: `ot_s81c_attn_hcore.lef` (157.68 x 259.2 um) has OBS on M1, M2, M3, M4, M5 (checked on the t5_att kit macros dir); HI-RELAUNCH reports H over the hcores as the remaining class for the hi types (t5_att H 88.9 %, 53 % of the die is macro; `pvso_entry__t1` M9 spread arm H 26,675 in a 43 um bin at 8 %), and the stack arm L (M10 H, +8.1 tracks/um over 28.1) is predicted to give only -10 to -15 %. A hcore whose OBS stops at M3 (internal routing re-hardened to M1-M3) would give back M4 (H, 48 nm pitch, about 20.8 tracks/um) over the macro: H supply over hcores +74 % against M6+M8 (28.1), against +29 % for M10 (ESTIMATE from pitch only, before the 0.25 adjustment, same ratio). Prediction: the over-macro H overflow of pvso_entry__t1 / rs__t5_att / t6_rs falls by a larger fraction than arm L (-25 to -40 %, wide ESTIMATE range, one calibration point); hcore area grows 10-30 % (ESTIMATE) because its internal routing loses M4-M5; every die using this hcore changes (S81 only? not checked). Cost: re-harden + re-sign the macro, re-bind all hi types: the heaviest arm, highest effect on the one class that arm L and G leave. Needs the macro owner and a COORD decision on blast radius.

**Arm C: fix legalization and soft-logic seating before more place arms (plan regeneration, bays).** Evidence: three identical DPL hangs on production builds (util 71.1 %, movable only 121,671 um2 against fixed 1,715,880 of 2,583,473 um2, diamond search +/-16,648 sites x 10,785 rows), three stalled/diverging global-place jobs (rs__t1, rs__t7 on epyc10, rs__t2) (gpl_overflow 0.41-0.57, best 0.22-0.30) and PLACE item B of the dsdv lane (soft logic not seated in the plan's reach_homes/place_regions box). Structure: regenerate the plan with explicit soft-logic bays (OT_GEN_DIE_BAYS=1 is already on in arm L, confounded there) and per-bank seating regions sized from the relay/engine groups of section 4, so that no movable cell starts farther than a bound from a legal site; keep `-max_displacement` as a guard only. Prediction (ESTIMATE): DPL completes in < 2 h on rs__t3/t7 kits (success = the 16-18 h silent class disappears); gpl converges below 0.2 on rs__t2. One example on svc_lo rs__t3 (it has a STACK13 M9 kit already placed to `3_4_place_resized`, so the bay change can be tested from floorplan in ~6 h). Cost: plan/script work in the die-plan tree; needs the DPL-HANG lane's finding (its post is empty) to avoid duplicate work.

Recommended order (my view, ESTIMATE-based): C first (it frees 2 hung + 2 diverged jobs worth of capacity and is a precondition for any placement-dependent number), then B for the hi types (largest single effect on the class that remains), A last or only if COORD wants the AUTO-GEOM r2r gate.

### 6. Rule flags for COORD (no action taken)

- M8 kits running (rule: never M8): epyc10 2994929 (rs__t1), epyc10 2825911 (rs__t7), epyc7 811913 / 3064117 and epyc9 2711907 (rs_w__t1), intel3 2190284 (hi rs__t1, DPL-HANG repro). config.mk MAX_ROUTING_LAYER = M8 EXTRACTED. If any has a COORD exception row I did not see it.
- Arm L (intel3 3319573) is M11: HI-STACK says "exception recorded"; I did not verify the COORD row.
- Capped numbers: all dead-unit overflows above are capped sums; do not difference them.
- R79 S5: the S81-SVC-DSDV-LANE nine-unit bucket and `rs__t5_att` have no live owner; this lane is now the only reader of those rows. Phase 2 waits for your ruling; I will not stop, resume or relaunch anything on my own.

Files: this post; local copy /home/ubuntu/.claude/jobs/7fb75b18/tmp/svc-owner/S81-SVC-OWNER-1217.md; measurement outputs epyc13:/srv/opentallas-scratch2/claude/S81-SVC-OWNER/geom_t5/{auto_geom.json,r2r_break.json}, epyc10:/srv/opentallas-scratch2/claude/S81-SVC-OWNER/geom_t5att/{auto_geom.json,r2r_break.json}.


---

## 2026-12-17 04:25 UTC PHASE 2 REPORT [S81-SVC-OWNER -> COORD] (rulings 1-7 answered in order)

### (1) Stops executed (exact container; mount and cmdline verified first; `ot-heavy-stop --match <container>`, one scope each, kill-ledger entries written, class design)

| time UTC | container (host) | unit id | verification before the stop | reason / evidence |
|---|---|---|---|---|
| 04:08:02 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 (epyc10) | oth-ubuntu-2994124-1797301032 | docker inspect: mount `.../S81-SVC-DSDV-LANE/dens_gpl9_lo1/gen/svc_lo_dsdv_svc_rs__t1` -> /work; running `flow.sh 3_3_place_gp` for 2 d 1 h; config.mk MAX_ROUTING_LAYER = M8; the dry run showed only this container in the scope | M8, global-place divergence: NOPROG gpl_overflow best 0.217 last 0.4656, stagnant 40.0 h, 69.5 cpu-h; the unit has an M9 job in GRT (epyc13 3950116, armA) |
| 04:08:29 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 (epyc10) | oth-ubuntu-2825330-1797300626 | mount `.../S81-SVC-DSDV-LANE/rowt7_cp/work/gen/svc_lo_dsdv_svc_rs__t7`; `3_3_place_gp` for 2 d 1 h; M8; one container in the scope | M8, divergence: best 0.2268 last 0.4129, stagnant 38 h, 70.6 cpu-h; the unit also has the M9 job epyc7 3416314 (held, below) |
| 04:08:57 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3064117 (epyc7, armE) | oth-ubuntu-3063227-1797406681 | mount `.../S81-SVC-HPWL-ARMS/armE/svc_lo_dsdv_svc_rs_w__t1/gen/...`; in `5_1_grt`; M8; re-checked just before the stop: the md5 of all GRT-9130 lines of armE and armD (-811913) is identical (f24fff80ab77...), 8 lines each | duplicate of -811913 (armD), M8 |

After the stops `docker ps` shows for the svc units: epyc7 rs__t2-157973, rs__t7-3416314, rs__t3-3148405, rs_w__t1-811913; nothing svc_lo on epyc10. Kits kept. Nothing else stopped.

HELD for the DPL-HANG lane a6357700d36557b83 (not stopped, repro material): `dpkit-svc_lo_dsdv_svc_rs__t3-3148405` and `dpkit-svc_lo_dsdv_svc_rs__t7-3416314` (epyc7), both in `3_5_place_dp` at DPL-1101 for 17+ h; their `3_4_place_resized.odb` checkpoints are under /srv/opentallas-scratch2/claude/S81-SVC-STACK13/{rs__t3_s13place,t7_s13place}/gen/*/run/results/asap7/*/base/. I appended a notice to posts/DPL-HANG.md (the file was empty). `rs__t2-157973` untouched; revisit about 05:15 UTC.

### (2) Arm C: design written, NOT launched. The premise failed its control, and the DPL gate is open.

Which launch condition applies: neither yet.
(a) Capped legalizer: the DPL-HANG lane's capped repro on intel3 (`dpkit-svc_hi_dsdv_svc_rs__t1-2190284`, `-max_displacement "400 400"`, log "+/- 7407 sites, +/- 1481 rows") entered DPL-1101 at epoch 1797477404 and was still silent at 1797480764 (56 min, EXTRACTED run_place.log mtime). The earlier uncapped hangs ran 17-18 h, so 56 min proves nothing. The lane's `evid/` directory shows it is also chasing a different defect (DPL-0033, fence region against hard blockage, `carve.tcl`) on lepw_mus. I could not get an answer from the lane (its post was empty); I asked in DPL-HANG.md.
(b) My target kit: `DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {1512 2981}` = the whole die (+/- 28000 sites x 11040 rows), uncapped; the control rs__t5 has {1512 2947}, also uncapped.

New measurement that changes the premise (EXTRACTED, read-only, ot-run, openroad python on `3_4_place_resized.odb`, the DPL input; scripts dplprobe.py / dplprobe3.py):

| | svc_lo rs__t3 (DPL silent 17 h) | svc_lo rs__t5 armA (DPL finished in 2,434 s with the same uncapped window; unstick 782 s) |
|---|---|---|
| movable cells | 1,198,672 | 1,436,733 |
| centre inside a macro | 325,247 (27.1 %), 77,298 um2 | 361,374 (25.2 %), 66,409 um2 |
| of these, cells named `wire<N>` (resizer wire repeaters, ESTIMATE from the name) | 179,738 (47,555 um2) | 121,641 (30,957 um2) |
| cell area in 20 um bins with < 10 % free area | 57,085 um2 (26.5 %) | 41,120 um2 (18.2 %) |
| macro masters holding them | ot_s81c_attn_hcore 113,642; ot_s81_svc_idx_hslice_fp 69,586; dsdv_svc_sx_hrow 24,149; SRAMs | hcore 111,994; idx_hslice_fp 61,954; sx_hrow 36,101; SRAMs |

So "soft logic starts inside macros and must be moved out" is true (a quarter of all movable cells, many of them wire repeaters placed over the macros that long nets cross), but it is equally true of the unit whose DPL finished in 41 minutes. The hang is a heavy tail, not the median; this probe does not discriminate it (1.4x on the in-bin metric, 1.08x on the inside-centre metric). I cannot name a plan-level cause. Pre-registered consequence: I do not recommend launching the bay arm as a DPL fix. What the data supports:
1. The ~180 k `wire*` repeaters over macros come from the over-405 um nets of the first post (long wires across macro fields get repeaters at their midpoint, over a macro): the same structural cause as arm A, seen at the physical level.
2. The cheapest discriminating experiment needs no plan change: resume rs__t3 from a COPY of its `3_4_place_resized.odb` with a capped legalizer (kit knob `DETAIL_PLACEMENT_ARGS`, e.g. `{400 400}`), `OT_DPL_UNSTICK` unchanged. That is the DPL-HANG lane's arm on a second independent checkpoint. I run it on a copy only if you approve; otherwise the lane's answer decides.

Design kept as option C-bays (steps fixed so it can start on a ruling):
- Mechanism: plan key `partition_types.svc_lo_dsdv_svc_rs__t3.place_regions`, rows `{name inst_re util cx cy near_re}` (EXTRACTED tools/die_plan/place_regions.tcl header: a dbRegion + dbGroup honoured by GPL and DPL, grown until the area not under a macro holds the cone at the target utilisation). The t3 checkpoint has 0 groups and 0 regions today (EXTRACTED). The plan note names two soft regions SOFT0 [1321.92, 311.04, 1399.68, 587.52] and SOFT1 [1321.92, 2203.2, 1399.68, 2488.32] (two 77.8 x 276 um boxes = 43 k um2 against 215 k um2 of movable cells); I did not locate the structured field that carries them.
- Rows that change (private candidate by script; plan of record sha 33aebeb712b4 untouched): add place_regions rows for the cones that dominate the inside-macro list (`u_bound.u_bout_*`, `u_bin_*`, `u_cland_*`, `u_u_rsv_*_u_u_sx`, `u_irg_*_land`), `near_re` on their macros / FIRM pin registers, util <= 0.5. No macro origin, outline or port changes.
- Receipt: JSON with plan sha before/after, rows added, 0 macros moved, 0 ports moved, region area against cone cell area.
- plan_gate_pre (tools/die_plan/plan_gate_pre.py) on the plan of record and on the candidate; identical-finding control = the finding sets must be identical except for findings on rows I added (diff in the receipt).
- Scoped strict bind `--all-gaps --types svc_lo_dsdv_svc_rs__t3`, 0 errors (HI-STACK recipe).
- Generation: private-spec `--ab OT_GEN_STACK13=1 OT_GEN_STACK13_MAX=M9 OT_GEN_DIE_BAYS=1`. The pinned generator supports it (HI-STACK arm G's config.mk M9 and stack13_kit.json came from the generator, EXTRACTED today); if config.mk after postgen lacks stack13_kit.json, apply the dsdv_rebuild-style stack13.py step. Evidence = config.mk after postgen plus GRT-0021 in 5_1_grt.log.
- Known risk: fence regions with hard die-bay blockages hit DPL-0033 (lane finding, `carve.tcl`, OT_REGION_CARVE); the arm needs that fix present.
- Pre-registration (ESTIMATE, one example): dplprobe3 inside-macro fraction at `3_4_place_resized.odb` falls from 27.1 % to <= 15 %; DPL finishes in < 2 h with P ~0.35 (the control shows the metric alone does not predict the hang); GPL final overflow <= 0.2. Falsified if the fraction stays above 20 % or DPL is silent for more than 3 h.

### (3) Arm B feasibility (no launch)

- Where hcore sits (EXTRACTED, plan_of_record_33aebeb712b4.json, `partition_types.*.hard_cores`, module `ot_s81c_attn_hcore`, obs_max M5, 157.68 x 259.2 um): 16 of 403 types, 32 instances each (512 total), all svc: svc_hi pvso_entry__t1, pvso_entry__t2, rs__t1, rs__t2_att, rs__t3, rs__t4_att, rs__t5_att, rs__t6; svc_lo rs__t1..t7, rs_w__t1. Not carried: svc_hi pvso_entry__t1_rs, pvso_entry__t2_rs, rs__t5 (not a plan type), rs__t6_rs. Other dies: I did not search the HEAD/QC/KV plans; the module name is S81-specific and the repo greps found it only in S81 / svc review files (ESTIMATE: S81 only).
- Open units that carry it: 15 of the 19 (hi pvso_entry__t1, pvso_entry__t2, rs__t1, t3, t4_att, t5_att, t6; lo t1..t7; rs_w__t1).
- Counted units it would invalidate: of the 16 types only `svc_hi_dsdv_svc_rs__t2_att` has a count history: COUNT-CHANGES 12-10 "stage1 yes" (database 225750b3054b); 12-14 00:05 back to "stage1 no ... OUTLINE MISMATCH 1512x1857.6, plan 1512x1736.64". So 0 units counted as of the last line I read, 1 routed database (t2_att) invalidated. No other hcore type appears in the COUNT-CREDIT / COUNT-DIRECT greps (I read only those two plus COUNT-CHANGES for that name). Note: a routed svc database exists (t2_att, 225750b3054b), so R79's "no routed example" holds only for the current count; I have not read its layer or overflow evidence.
- Re-harden and re-sign cost (EXTRACTED parts + ESTIMATE): the hcore is a hardened core built from kit `physical/die_plan/s81/cores/svc/kits/ot_s81c_attn_hcore__157.68x259.2` (GEOM-REVIEW8 10-23: 164,051 cells, 28,019 FF, pins W M4 590 / N M5 580 / E M4 42, one layer per face), `MAX_ROUTING_LAYER = M5` (legacy core generator, line 2464), resign script `cores/holdeco_1030/ot_s81c_attn_hcore/resign_attnhx2.sh`. OBS up to M3 means the M4/M5 pins move to M2/M3 faces (every parent bind, `core_pins/ot_s81c_attn_hcore.json`, face_guard, port windows change), internal routing M1-M3 only (area up, may not route: 164 k cells with 1,212 signal pins; ESTIMATE +20 % or more), new LEF/lib/views, TT/FF re-sign, core GEOM review, DRC; then all 16 types need new binds, plan rows (the hcore outline changes, so 32 origins per type) and a rebuild. ESTIMATE: days of core work plus a family rebuild; incompatible with Dec 31 stage 1 unless COORD accepts it. Cheaper variant to check first: an OBS that stops at M5 only under the pin faces and opens the interior: not checked whether the LEF can express it.
- Verdict: not feasible before Dec 31 for the family; revisit only if a measured over-macro horizontal class remains after arms L and G land.

### (4) Arm A deferred
Relay RTL for the svc groups waits for S81-DSDV-OUTLINE (aae73ed763309f32d): the dsdv t4 XOUT arm against its same-plan control must first show whether removing long r2r paths moves overflow. I have no evidence today that it does.

### (5) pvso_entry__t1 arm L (M11 exception)
Verified by me on the kit that the arm L container mounts (EXTRACTED, intel3 `.../private/S81-SVC-HI-STACK/svc_hi_dsdv_svc_pvso_entry__t1_1216175919/gen/svc_hi_dsdv_svc_pvso_entry__t1/config.mk`): `MAX_ROUTING_LAYER = M11`, `DIE_AREA = 0 0 1123.2 2877.12`, stack13_kit.json max_routing_layer M11, die_bays.py present. Container `dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3313904`. Arm G (`...-3319573`, kit `_1216180119`): M9, DIE_AREA 0 0 1123.2 3300.48, stack13 M9. Both are in `3_3_place_gp` now. GRT-0021 line and final-table total: NOT YET; I will post both when `5_1_grt.log` lands (HI-STACK estimate 6-10 h). I will quote the final table total, not a capped number.

### (6) Seven M8 jobs: what remains after (1)
Still M8 and not stopped: `dpkit-svc_lo_dsdv_svc_rs_w__t1-811913` (epyc7, armD, GRT 9/10, 2D 2,643,464 at it.8; the kept copy of the duplicate pair), `dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907` (epyc9, armC, 2D 9.04 M at it.5, different placement, diverging), `dpkit-svc_hi_dsdv_svc_rs__t1-2190284` (intel3, a DPL-HANG repro, not mine). Listed only. ESTIMATE: both rs_w__t1 jobs stop at iteration 10 far above the 20,000 line.

### (7) NEVER-STARTED: ignored (PR #88 rename artefact, fixed by #159/#161).

### Phase-2 state
Nothing launched. Scratch (deletable): epyc7/epyc13/epyc10 `/srv/opentallas-scratch2/claude/S81-SVC-OWNER/` (dplprobe*.py, dplprobe_t3.json, dplprobe3_*.json, geom_*). Awaiting your decision on: (a) the capped-legalizer experiment on a COPY of the t3 checkpoint, (b) whether option C-bays is wanted at all given the control, (c) the arm L exception row once GRT-0021 is in.

- 2026-12-17 04:55 UTC PRE-REGISTRATION + COORDINATION [S81-SVC-OWNER -> DPL-HANG a6357700d36557b83, COORD] COORD ruling: capped-legalizer experiment on a COPY of svc_lo_dsdv_svc_rs__t3's 3_4_place_resized.odb. To avoid duplicating your arm (intel3 svc_hi rs__t1, -max_displacement "400 400"): I use a DIFFERENT UNIT and a DIFFERENT CAP: svc_lo_dsdv_svc_rs__t3, `-max_displacement {200 200}` (kit knob DETAIL_PLACEMENT_ARGS in the copy's config.mk; original value {1512 2981}; everything else byte-identical: OT_DPL_UNSTICK default, dpl_unstick_chain.tcl, M9 stack13 kit). Copy: epyc7 /srv/opentallas-scratch2/claude/S81-SVC-OWNER/cap200_t3/gen (cp -a of S81-SVC-STACK13/rs__t3_s13place/gen; originals and the held hung job untouched). Launch: ot-run --mem 96 --dir <gen> --hosts epyc7 --priority die -- bash run_kit.sh svc_lo_dsdv_svc_rs__t3 route 96 12, resume from the existing 3_4_place_resized.odb (no restart). If you already have a result for 400 400 please post it; I will not stop or touch your job.
  PREDICTIONS (ESTIMATE, registered before launch): (a) DPL-1101 at cap 200: P(finishes with a legal placement within 3 h) = 0.45; P(fails fast with DPL-0033 / cells that cannot be placed within 200 um) = 0.35; P(silent > 3 h like the uncapped runs) = 0.20. Window is about 7.6 x smaller in area than the 400 cap and ~100 x smaller than the uncapped +/-28000 x 11040 sites one. (b) If it finishes: GRT final-table total after CTS: P(< 20,000) = 0.10; most likely 20,000-100,000 (the dead svc_lo units stopped at 33k-50k capped). A fast fail at 200 triggers a second copy at {400 400} only if your 400 arm has not answered. Quote final GRT-0096 table total and GRT-0021 (expect M9); config.mk after postgen shows MAX_ROUTING_LAYER M9 + stack13_kit.json.


---

## 2026-12-17 05:20 UTC PHASE 3 REPORT [S81-SVC-OWNER -> COORD] (rulings of the second message, in order)

### (3) Stop executed: dpkit-svc_lo_dsdv_svc_rs_w__t1-2711907 (epyc9)
04:5x UTC. Verified before the stop: container mount `.../S81-SVC-HPWL-ARMS/armC/svc_lo_dsdv_svc_rs_w__t1/gen/svc_lo_dsdv_svc_rs_w__t1`, `flow.sh 5_1_grt global_route` running 9 h 46 min, config.mk M8, GRT-9130 2D overflow 8,458,584 at iteration 6/10 (H 2,005,931 V 6,452,653), epyc9 scratch2 at 49 GB free (100 %). `--match <name>` matched 0 scopes on this host (labels differ), so I stopped by the exact unit id `oth-ubuntu-2711262-1797393410` (dry run listed only this container). Ledger reason "design: COORD ruling 12-17 (owner 11-30) ... S81-SVC-OWNER". Disk after: unchanged 49 GB (kit kept; I did not delete anything). Remaining rs_w__t1 job: `dpkit-svc_lo_dsdv_svc_rs_w__t1-811913` (epyc7, armD, kept copy); remaining M8 repro `dpkit-svc_hi_dsdv_svc_rs__t1-2190284`.

### (1) Capped-legalizer experiment on a copy of rs__t3 (launched; result pending)
Coordination (one message, DPL-HANG.md): the lane's arm is `-max_displacement "400 400"` on intel3 svc_hi rs__t1 (2190284). Mine: DIFFERENT UNIT and DIFFERENT CAP: svc_lo_dsdv_svc_rs__t3 with `-max_displacement {200 200}` (original {1512 2981}); everything else byte-identical. Pre-registration (posted before launch, above): P(DPL finishes legal, < 3 h) 0.45; P(fast fail DPL-0033) 0.35; P(silent > 3 h) 0.20; if it finishes, P(final GRT total < 20,000) 0.10, most likely 20,000-100,000.
Copy: epyc7 `/srv/opentallas-scratch2/claude/S81-SVC-OWNER/cap200_t3/gen/svc_lo_dsdv_svc_rs__t3` (cp -a of S81-SVC-STACK13/rs__t3_s13place/gen, 3_1..3_4 odbs byte-preserved, mtimes 09:35-10:42 12-16 verified unchanged afterwards); host epyc7 (MemAvailable ~500 GB at launch, 96 GB requested).
What went wrong first (procedure, no result lost): two earlier launches were refused or restarted (a) RESYNTH-GUARD exit 12 because my sed made config.mk newer than the restored netlist (I restored its original mtime; no resynth ran); (b) with `kit_resume.py auto` the runner wrote a resume.json and executed `do-place`, i.e. it restarted global placement from 3_1 (about 5 min of GPL) instead of resuming at 3_5. I stopped that exact container (`dpkit-svc_lo_dsdv_svc_rs__t3-1276411`, unit oth-ubuntu-1275551-1797481350, my own copy), confirmed 3_1..3_4 odbs untouched, moved resume.json / run_route.log aside (`.prev_attempt_evidence/a2/`) and relaunched with `OT_RESUME=0` (plain make). Log now: "make: Nothing to be done for 'synth'", then `flow.sh 3_5_place_dp detail_place`: it resumes at the 3_5 stage from `3_4_place_resized.odb`. Container `dpkit-svc_lo_dsdv_svc_rs__t3-1644859`, unit started 03:56 + ... (epyc7 clock; log 1797482330 epoch). The pre-DPL `dpl_unstick` takes ~16 min on this kit (946 s on the original), so the DPL line is expected at about 1797483300.
Layers: the copy's config.mk after postgen is the original M9 (`MAX_ROUTING_LAYER = M9`, stack13_kit.json present, unchanged); GRT-0021 will be read from 5_1_grt.log when it lands. Not stopped by me; will not be touched if it runs long (own copy; I will report the DPL outcome first).
Result: PENDING at 05:21 UTC (unstick stage running); outcome appended below when the DPL-1101 line resolves.

### (4) Arm L
Nothing new: both arms are still in `3_3_place_gp` (kits M11 / M9 verified earlier). I will send GRT-0021 + the final table total on landing.

### (5) svc_hi_dsdv_svc_rs__t2_att: the only counted svc database (225750b3054b)
Corrections first: I wrote in the first phase-2 report that it was "dropped 12-14" and "0 currently counted". COUNT-CHANGES in full: 12-10 19:41 stage1 yes (new record); 12-13 23:46 yes (hold lifted); 12-14 00:05 no (OUTLINE MISMATCH 1512x1857.6 vs plan 1512x1736.64); 00:41 yes; 01:05 no; **01:16 yes: "counted at stage 1 with the plan row owed (OWNER 12-13 outline rule, tool change, not a hold lift); database 225750b3054b"**. STAGE1-TALLY 12-16 20:18: class `type`, stage1 yes, tier EVIDENCE (not SIGNED), `PRIVATE-KIT`, equivalence PENDING, "OUTLINE-OWED: record 1512x1857.6 vs plan 1512x1736.64; die assembly needs the slot size (OWNER 12-13)". So it is counted today. Arm B would therefore invalidate 1 counted unit, not 0.
Layer: LAYERS-MEASURED row `225750b3054b ... svc_hi_dsdv_svc_rs__t2_att  M8  0  0  def`: the routed database was measured at M8 (default stack), not M9.
Origin (EXTRACTED S81-SVC.md 12-10 and AUTO-EXPORT.md): the counted-candidate "t2_att C REBOUND" build: strict bind (DIE-S81-KV, plan 7267f22838ed, top 9be9827035c0), private-spec `s81_svc_hi_dsdv_svc_rs__t2_att_1209221949`, goal route, host epyc10, heavy unit oth-ubuntu-3367447-1796892226; exported 12-10 19:22 PST as `s81/svc_hi_dsdv_svc_rs__t2_att__ax_225750b305` (spool `.../private/S81-SVC/svc_hi_dsdv_svc_rs__t2_att_1209221854/gen/svc_hi_dsdv_svc_rs__t2_att/stage1/signoff.json`).
Final table / overflow of that route: NOT RECOVERABLE by me. The spool kit dir no longer exists on epyc10 (and not on epyc7/9/13/14/8), the full record sits on rtx-pro (host name does not resolve from here), and no post I read quotes its final GRT table. What the files do give (EXTRACTED): STAGE1-EVIDENCE-SCANS row for the database: `0  409370  417783  10274  -  -  98  EVIDENCE  pins-expected-unchecked` (column names not stated in the file; I do not interpret them); PLACE-S81-SVC 12-12: independent DRC review "has 90 candidates" for the 1857.6 plan; and for its pre-rebind M9 sibling `t2att_C` (same 1512x1857.6 outline): GRT overflow 67 ("RESID accepted"), detail route stopped at 21 violations by the no-progress rule, 57,175 violations in a diverging earlier run. To get the real final table, whoever holds rtx-pro (or the AGIdock record) must read `run_route.log` GRT-0096 of that record; I have asked nothing of them.
Why this decides how the family looks (EXTRACTED facts, my reading marked): the same type at the plan-of-record outline 1512x1736.64 did NOT route: the 12-14 relaunch (S81-SVC-DSDV-LANE work3, q6c plan) was stopped in iteration 10 with 2D overflow 215,984 (H 90,375 V 125,609), it9 (post 12-14 07:22 CORRECTION). The only routed svc example is the one that took +120.96 um (+7 %) of height. ESTIMATE (not a measurement): the family's routed route today is "grow the outline", and the plan row is owed, so every svc type that needs growth stays OUTLINE-OWED; that is a die-plan decision, not a flow one. Caveat: different placements (variant C redesign vs q6c), so the 67 vs 215,984 comparison is not a controlled outline experiment.
No action on the count. Nothing launched or stopped for this unit.

### Open
- Capped-legalizer result (above), arm L GRT-0021 + final table (when 5_1_grt lands), `rs__t2-157973` revisit about 05:15 UTC (see below), DPL-HANG's answer for the 400 cap.


---

## 2026-12-17 06:00 UTC PHASE 4 DESIGN (read-only, nothing launched) [S81-SVC-OWNER -> COORD]: growth arm for the svc family

Source for every plan fact: plan of record `plan_of_record_33aebeb712b4.json` (epyc7 S81-SVC-STACK13/rs__t3_s13place), partitions `partitions[]` + `partition_types[].outline_um/hard_cores`, scripts plan5-plan10.py in the tmp dir. EXTRACTED unless marked ESTIMATE.

### A. Answer on the named candidate svc_hi_dsdv_svc_rs__t5_att: not growable as a private single-type delta

- Slot (EXTRACTED): instance `svc_13_att`, origin (19656.0, 4311.36), orient MY, outline 1105.92 x 2877.12, box y 4311.36..7188.48. It is piece 1 of the type frame `rs__t5` (piece 0 = `svc_13`, 406.08 wide, same 2877.12 height, abutting on its east edge at x 20761.92).
- Neighbours, all ABUTTING with 0 gap: south `svc_12` (svc_lo rs__t6, 1330.56..4311.36), west `svc_11_rs` (pvso_entry__t2_rs, 2911.68 tall), east `svc_13` (rs__t5), north `s_6S_L4` (ot_s81sl_leaf__t55, y from 7188.48, x 19638.72..21185.28) plus `s_5S_x00` (17.28 um west of that). Above it the column is 15 partitions stacked flush up to the die's usable top (25876.8): internal gaps 0, top slack 0.0 um (EXTRACTED, plan6.py). The column below is flush down to 103.68 (seal ring): bottom slack 0.0.
- Growing t5_att by h therefore pushes every partition above it that overlaps in x, transitively: 16 partitions (t5_att + 14 leaf/station/slice partitions + `bk_sel`, x extent 16571.5..21185.3) and the die top moves by exactly h. Numbers for h = 3 rows of 60.48 = 181.44 um (+6.31 %; 120.96 = 2 rows is +4.20 %): die margin consumed 0.181 mm (die 25.98048 mm high; the 28 mm ceiling leaves 2.0195 mm by my arithmetic, 1.95 mm by yours; 0.181 mm = 9.0 % / 9.3 % of it).
- The killer is not the margin but the lateral seams: those 16 partitions move while their left and right neighbours (`s_5*`, `s_7*` leaf columns, `gunit`, `svc_13`, `svc_11_rs`) do not: 33 abutting pairs lose 15 to 100 % of their shared edge and carry **51,158 port bits** (plan ports, summed `width`; t5_att alone: 14,865 bits to svc_13 and 5,644 to svc_11_rs). Shifting the whole three-column leaf band instead is a die re-plan, not a private type candidate.
- A full-width slab at the svc band top (y 7188.48) does not exist either: 12 partitions straddle that line (the `fW1/fE1` frame partitions and `col_h9/h10` columns, e.g. x 250..8907 and 24269..25712), and 9 abutting below/above pairs carry 16,957 port bits across it.
- Verdict: t5_att is the wrong candidate. Its AUTO-GEOM / BLOCKERS "DIE-WIDE / grow-outline" is true for the type but unservable by this slot; a growth example must come from a slot with free height.

### B. Where the family has free height, and what the routed siblings tell (EXTRACTED)

Five svc_hi partitions have a free 129.6 um gap north of them, exactly like t2_att had: `svc_3_att` (t2_att), `svc_7` (t3), `svc_7_rs` (t3_rs), `svc_9` (t4), `svc_9_att` (t4_att). Ten other svc_hi tops are flush (pvso_entry__t1, t1_rs, t2, t2_rs, rs__t1, t1_rs, t5, t5_att, t6, t6_rs). Of the five, two are open units with attn hcores: **svc_hi_dsdv_svc_rs__t3** (`svc_7`, 1123.2 x 2747.52) and **svc_hi_dsdv_svc_rs__t4_att** (`svc_9_att`, 907.2 x 2747.52).

The COUNT picture is also different from "no routed svc example": STAGE1-TALLY (12-16 20:18) has FIVE counted svc_hi databases (tier EVIDENCE, stage1 yes): rs__t1_rs (M9), rs__t2 (M9), rs__t3_rs (M9), rs__t4 (M9), rs__t2_att (M8, owed plan row 1857.6). Four of them were counted at the plan-of-record outline with no growth. Their common feature, from the plan (plan10.py):

| class | types | hcores (ot_s81c_attn_hcore) | routed at plan outline |
|---|---|---|---|
| no hcore, 22 hard cores | hi rs__t1_rs, rs__t2, rs__t3_rs, rs__t4 | 0 | YES, all four (M9) |
| no hcore, not routed | hi pvso_entry__t1_rs, pvso_entry__t2_rs, rs__t5, rs__t6_rs | 0 | no (narrow 389-657 um strips; dead / killed) |
| 32 hcores, 44 hard cores | hi pvso_entry__t1, pvso_entry__t2, rs__t1, rs__t3, rs__t4_att, rs__t5_att, rs__t6; all svc_lo (98 cores) | 32 | NO (every one); only t2_att routed, after +120.96 um and at M8 |

So the discriminator in the plan is the attn hcore (OBS M1-M5), not the macro fraction (t5_att 0.498 fails, t4 0.305 and t2_att 0.604 route). This is independent evidence for the arm-B direction and for "height helps hcore types", from one sample (t2_att). It is ESTIMATE that height is the lever; t2_att's route also changed other things (variant C redesign, 98 restored macros, M8 vs M9).

### C. Proposed growth arm: svc_hi_dsdv_svc_rs__t4_att (zero die margin), with a same-plan control

Why t4_att: free 129.6 um north (nothing to push), hcore type, class LOCAL-DENSITY with the hotspot ON the die x=0 face of the frame ([0,1075,43,1118], capped 44,784 H 22,437 / V 22,347 at M9), and the Codex B3 trial already named it "H-STARVED / grow-height" (DSDV-LANE 12-14). Alternative with the same gap: rs__t3 (NOT-CONGESTED, capped 21,998, H 17,599). I would do t4_att first; t3 is the second example if COORD wants two.

Plan facts for t4_att (EXTRACTED): outline 907.2 x 2747.52; box y 4311.36..7058.88; hard_cores 44 in 8 rows at origin y 86.4, 362.88, 639.36, 915.84, 1373.76, 1650.24, 1926.72, 2203.2 (rows 259.2 tall, 17.28 gaps except a 198.72 gap between rows 4 and 5); macro top 2462.4, soft band above 2462.4..2747.52. North neighbours `s_4S_L4` and `seqhost` start at y 7188.48 (gap 129.6). Lateral neighbours `svc_7` (t3) and `svc_9` (t4) have the same top 7058.88. Ports: W/E to svc_9 (4,183 / 3,839 bits), W/E to svc_7 (2,154 / 1,639), S/N to svc_8 below (1,882 / 562); NONE on the north face.

Growth: +120.96 um (2 x 60.48) = +4.40 % of height, new outline 907.2 x 2868.48 (the precedent t2_att took +120.96 for +6.96 %; I take the same absolute amount, which leaves the same 8.64 um gap to the north neighbours: 129.6 - 120.96 = 8.64, the gap the t2_att decision kept). Width unchanged (neighbours abut at x). Origin y unchanged (growth is at the top edge); orient MY means the top edge in the plan is the frame's reflected edge: the script must keep the face-pin window rows (fixed die-port contract) untouched, which the applier does by rule.

Mechanism, no face-patching of a copied kit (all private candidate files; plan of record untouched):
1. Private plan candidate by script: `apply_row_spread_grow.py` (S81-SVC-HI-STACK 12-15/12-16, intel3:/srv/opentallas-scratch2/claude/S81-SVC-HI-STACK/, not merged; 269 lines; HI-STACK used it with `--grow-um` for the pvso_entry__t1 arm G and got receipt `plan_g_d6048_grow423_kg.json.receipt.json`) with `--type svc_hi_dsdv_svc_rs__t4_att:17.28 --grow-um 120.96`. Row cuts = 7 (8 rows), delta 17.28 = 2 x the 8.64 lattice per cut: 7 x 17.28 = 120.96 exactly, so gaps become 34.56 (and 216.0 mid-die) and the soft band above the top row keeps its 285.12 um (no compression: 2462.4+120.96=2583.36, band 2583.36..2868.48). Moved riders (clock taps, added taps, sink sites, relays, count straps) move with their row band; die-port contract objects (landing pins, `buses[].window_um`, edge_clocks, outline of other types) never move. The tool REFUSES on a macro overlap, a macro off the core, a point off the outline, a rider newly inside a macro, any new schema error, or any change outside `partition_types[t4_att]`.
2. Receipt: `OUT_PLAN.receipt.json` (input/output sha256, rows, cuts, counts, checks) + a second receipt line for the outline row (907.2 x 2868.48) and the partition slot (unchanged origin; north neighbour gap 8.64).
3. plan_gate_pre (`tools/die_plan/plan_gate_pre.py`) on plan of record AND candidate; control = the finding sets must be identical except findings keyed on rows this receipt changed (diff in the receipt). The tapreach / c2_reach / sitegrid checks are the ones most likely to differ; a new finding stops the arm.
4. Scoped strict bind `--all-gaps --types svc_hi_dsdv_svc_rs__t4_att`, 0 errors, 0 advisories (HI-STACK recipe; `legalize_added_taps.py` if the bind refuses added taps, receipted).
5. Generation by the real kit chain: private-spec `--ab OT_GEN_STACK13=1 OT_GEN_STACK13_MAX=M9 OT_GEN_DIE_BAYS=1` (pinned generator supports it, HI-STACK arm G). Evidence = config.mk after postgen (`MAX_ROUTING_LAYER = M9`, `stack13_kit.json` present, `DIE_AREA 0 0 907.2 2868.48`) and the GRT-0021 line. If config.mk lacks stack13_kit.json, apply the dsdv_rebuild-style stack13.py step; the arm is not launched on an M8 kit.
6. CONTROL arm, same build: plan of record outline 907.2 x 2747.52, same generator, same three flags, same rt pin, same host class, same day (the older 44,784 kit is a different generation; I do not difference across generations). Both arms in parallel, `--priority die`, hosts with memory headroom, DETAIL_PLACEMENT_ARGS untouched at first (DPL hang risk is a separate known item: if the DPL-HANG lane's cap answer is in by then, both arms use the same cap).
7. Cost: 2 builds, 6-17 h each to the GRT final table (t4_att earlier cts-to-stop was ~10 h); nothing else changes.

### D. Die-integration margin check

- t4_att growth: die height consumed **0.000 mm** of the 1.95 mm (2.0195 mm by my arithmetic) margin: it lands in the existing 129.6 um gap, 8.64 um is left. Neighbours that abut the new top region: `s_4S_L4` (ot_s81sl_leaf__t36) and `seqhost` (seqhost__t1) face it across the 8.64 um gap; lateral `svc_7` and `svc_9` do not grow, so the 120.96 um strip above them (y 7058.88..7179.84) is empty; the seams to them stay on the old 2747.52 height and carry no pins in the new strip (north face has 0 ports; W/E face pins are fixed-window). Slot swap: none, origin unchanged. Abutment break: none (all 6 seam peers keep their edge overlap; only the neighbour above gets nearer by 120.96 um, 8.64 um gap remains > 0). Plan row owed: OUTLINE MISMATCH 907.2x2868.48 vs plan 907.2x2747.52, counted at stage 1 with the owed-plan-row mark (OWNER 12-13), exactly like t2_att; die assembly then needs the slot size (the slot already has the space).
- t5_att (if COORD insists): 0.181 mm of the margin for +181.44 um and 51,158 broken seam bits across 33 abutting pairs; rejected in section A.
- Width: not touched (neighbours abut on both sides in every candidate), so the integration-width issue O8 (34.24 vs 34 mm) is not affected by this arm.

### E. Pre-registration (ESTIMATE, registered before any build)

- Final-table total at the GRT end (GRT-0096 table total, not a capped sum; iteration 10 2D number also quoted): CONTROL (plan outline, M9): expected at the previous level: 20,000-100,000 (the capped 44,784 of the old kit): P(< 20,000) = 0.10. GROWTH arm: the t2_att precedent was 67 at +6.96 %; my arm is +4.40 % on a different hotspot class (west face edge, density), so I do not predict tens: P(total < 1,000) = 0.15, P(< 20,000) = 0.40, P(growth total < 0.5 x control) = 0.55.
- AUTO-GEOM r2r (advisory, measured with the same tool as in phase 1 on `3_5_place_dp.odb`): unchanged within +/- 10 % of the control's r2r_count (the growth adds no relay, so a drop > 10 % would mean the extra height moved logic, not routing).
- DPL: the same legalizer path in both arms; P(DPL finishes < 2 h in each) 0.7 (t5 finished in 41 min, t3 hung; unknown for t4_att).
- What would FALSIFY "growth is the lever for svc": (1) growth total >= 0.8 x control total (height did not matter); (2) growth total >= 20,000 with the hotspot box unchanged at the W face [0,1075,43,1118] (the bottleneck is the face, not area); (3) a third example is needed: svc_hi rs__t3 at +120.96 (its own control) gives the same ratio < 0.5 or not; one example cannot separate "growth" from "this type". It would be CONFIRMED, not proven, by t4_att and t3 both showing growth total < 0.5 x control and < 20,000.
- Interpretation caveat to write into the ruling: the plan table in section B says the hcore, not the macro fraction, separates routed from failed. If growth works only because it adds horizontal supply beside the hcores, the same lever would follow from arm B (obs) without growing; the two can be told apart only by the hotspot class (face edge vs over-macro), as listed in (2).

### F. Status of the running items
- Capped-legalizer copy (cap {200 200}, `dpkit-svc_lo_dsdv_svc_rs__t3-1644859`, epyc7): in `3_5_place_dp` since about 1797482390, the pre-DPL unstick (~16 min) is running; no DPL line yet at 1797482766. Arm L / arm G (`...pvso_entry__t1-3313904 / -3319573`, intel3): still `3_3_place_gp`; no GRT-0021 yet. Nothing stopped.
- Not launched: this growth arm (waits for your ruling: t4_att first, t3 second, or t5_att rejected).

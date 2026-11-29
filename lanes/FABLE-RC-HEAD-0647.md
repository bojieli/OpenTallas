# FABLE-RC-HEAD deep PD review, deltas only (DRAFT, read-only; not posted)

Read 06:47-07:00 PST 11-29 (hub clock). Last cut = my previous file, written 00:51 PST (the brief calls it the 03:40 round).
Live plan W12f 607dd5dd5c82. W13s 148712eff5f7 armed for 09:00:20. W13t b53c0f83a758 pre-gated 10/10 (V3Ce + SEAMNSTRIP + ctl_n v5), apply about 10:35. W13u d800d60e1df0 is the base for the LEP rows.
Not done: no dry run of the W13 launch guard (it writes a temp dir on the hub); the hd_lep0N CTS report I read is not final (CTS still running on epyc8); no HEAD tool arm has a routed number yet, so none is mapped; COORD.md rulings taken from the brief, not re-read; FABLE-TOOLING-1128 and INFRA-GAPS unchanged since the last cut and not re-read.

## Class count
HEAD rows in CLASSES.tsv: 59 -> 68. Open by my status filter: 49 -> 57 (the same filter gives 49 for the last cut; I reported 47 then).
9 rows registered since the last cut: P-PRIVATE-CONT-VISUAL-REGATE, P-DIEJOB-NO-PROGRESS, P-COMPOSE-DROP, C-HEAD-LEP-NOLANE, C-TT-REPAIR-AFTER-HOLD, C-RSTFAN-COPY-UNSEATED, P-ECO2-BUF-OPTIMISTIC-POSTROUTE, C-ECO2-GRT-NOGUIDE, P-ECO-TIMER-MISMATCH.
Classes with a measured sign-off blocker: 1 -> 3 (C-STREET, C-RSTFAN-COPY-UNSEATED, C-RST-RELAY-REACH; all on the two LEP types). C-TAP-LOAD hd_ctl_n is resolved on its probe (clk_t13 2,546 -> 10, max tap 1,052) and waits for W13t.
Signed: hd_st_k5 and hd_st_turn SIGNED on W12f private kits at 03:47 and 03:50 (TT +111.0 / +101.3, DRC 0, LEC equivalent; port hold -87 / -85 with io_hold_parent NOT RUN). SIGN-RATE 06:05 still shows head=5+25t; no lane has posted these two sign-offs.

## NEW-CLASS candidates (not in CLASSES.tsv at 06:42)
| candidate | nearest class | evidence | fix / check |
|---|---|---|---|
| C-CLKECO-PART-TARGET-NULL | C-DIECLOCK-TRUNK-UNPINNED | clk_tile9 ended rc 0, stage_check PASS, reach 394.6 um, TRUNK-PIN 0/5696, yet the ECO matched 0 of 19,800 tile taps (target_ps null). Intra-tile arrival spread 289/581/761 ps against 16-64 in dme4 and a plan tolerance of 40. Found only by Fable review-1 | ECO-PART-TARGET 5ccc02b823 is on main. The fail-closed check in tree_eco and the per-part tap spread gate are named but not posted as landed. clk_tile10 is the first run of the fix (ETA 07:25) |
| C-STREET-MX-PINS | C-STREET | street_rule.py does not mirror the pin table for MX macros: reports the u_rg2 to bank gap (12.97 um) as pinless while 1,110 K-side pins face it. About 2.1k of the GRT overflow sits there | row LEPW-STREET-1 f3f5919dd0ad in form_gate; the tool fix has no owner yet (posted 06:46) |
| P-LANDREMAP-SILENT | P-FALSE-GREEN | TOOL-TAPASSIGN 06:10: normalize_plan recorded a landremap error only in its report, PRE --base passed new=0, then republish failed on landing_local_resets depth 7 != 2 (rst_rl_238) after 16 new taps renumbered the reset relays | landremap errors must fail normalize / PRE. Not registered by the lane |
| P-PROVENANCE-WRITE-FAIL (FLEET) | P-SIGNED-UNVERSIONED | autopilot log: 117 "PROVENANCE write failed ... closed/s81_head/<type>__<sha>/AUTOPILOT.json" lines, all since 06:04, 45 on HEAD, retried every tick. Same ticks PROMOTE old-plan HEAD records to signed.tsv (hd_tile twice at 06:49, wshim_rx, wshim_tx twice) | FLEET-OPS; I did not trace the cause |

## Rising classes
| class | last -> now | cause, measured | fix in flight | closes? |
|---|---|---|---|---|
| C-STREET | 9 -> 9, first measured blocker | hd_lep0N_w W13s probe (type identical in W12f and W13t): GRT-0116, overflow 8,488 (M6 3,679, M8 2,044, M3 1,252, M5 687) | LEPW-STREET-1 f3f5919dd0ad (region A, about 2.1k); LEPW-WPORT-1 approved 06:50 (region B, 5.4k), not built | NO as stated: 2.1k + 5.4k = 7.5k of 8,488. About 1.0k has no cause assigned, and GRT needs 0. hd_lep0N GRT not finished |
| C-RSTFAN-COPY-UNSEATED | new, 2 (lep0N_w FAIL, serdes UNKNOWN) | hd_lep0N_w final CTS setup -543.81; the worst path is u_rrl_271 -> u_cland_rfan_coll_i0_1 (the copy's own D leg, about 844 um) | RSTFAN 723165b219fd ROW-READY (in W13u); serdes seat 7f818878a297 waits for rt/current >= 84a27821acdc (rt/current is 59deba30ed38, no guard) | UNPROVEN: the row moves the two FSTART loads to local leaves and leaves the copy with 0 loads. Nothing posted says the copy flop or its D leg is removed or seated. The -543.81 endpoint is the copy itself. Needs one CTS number on the row |
| C-RST-RELAY-REACH | 10 -> 10 + 2 measured | recovery (group asynchronous) at CTS: hd_lep0N_w -245.84 (u_rg1.u_lfan leaf -> u_ltree root, rtap clk_t52); hd_lep0N -369.60 (u_rstr group -> local, rtap clk_t108; report not final) | none: PADSPREAD b640d7925527 covers u_rst_in/u_run_in only | NO row for the ltree / rstr recovery paths |
| hd_lep0N setup (no class owner) | new | CTS, not final: clk -668.19 (u_cland_coll_i3 seen -> u_fault_port), fclk_in_coll_i3 -374.52, path delay -336.74; TNS -290,212. The census finds 0 RSTFAN copies on this type | LEPW-TAP-1 e6844ae024e3 (cross-tap endpoints 52,256 -> 31,725, model), gpl_td row (probe-only) | UNPROVEN: no row has a CTS number on hd_lep0N, and the RSTFAN row does not apply to it |
| C-DIECLOCK-TRUNK-UNPINNED | 1 -> 1, 7 failed builds | tile4-8 rc 1 (O(P^2) attach, pack reach, stale snakes, parity), tile9 BAD (above), clk_dme5 FAILED after 52 min: no legal channel detour with the carve keepouts | parity 530914dcde67 and ECO-PART-TARGET 5ccc02b823 on main; clk_tile10 running | MANIFEST moved 04:30 -> 08:30 -> 11:00. 11:00 holds only if tile10 passes review first time. Carve rects still live only in the wrapper env (review F7) |
| C-DIECLOCK-PHASE-BIND | 26 -> 26 | third re-date taken at 05:31: 22 rows deferred past 21:00 with no date. Whole-die model lost; 9 types have no routed view on any live host | none; waits for W13t re-sign builds | NO date |
| P-STAGE-REFRESH-REWRITES-CONSUMED-INPUT (FLEET 7) | HEAD 0 -> 13 kits | "REVIEWED PLACE REFUSED", chain rc 3: 6 of the 8 REVIEW-NOW-HEAD kits (00:57-01:00), PILOT A/C/D, ORPATCH 2, STAGEBAL 2 | a48a2778 in rt 535b23bd; PILOT A/C/D passed after relaunch | the 6 REVIEW-NOW-HEAD kits were never relaunched (result.json stage cts FAIL since 01:27). REVIEW-NOW-HEAD has not posted since 00:56 and is not in LIVE-LANES |
| P-APPLY-GUARD-SIGNED-TYPE | 2 -> 2, 2 more at risk | apply_w13_at_cut.v6.sh (written 11-28 20:54) calls w13_launch_guard, which passes an only_item only if it is eligible or "wave item in flight". hd_st_k5 and hd_st_turn are in only_items and signed off after the script was written. On 11-27 the same guard refused (rc 66) on two signed types | none; HEAD-INT-R3 04:59 still lists both types as WAIT-FORM | AT RISK for 09:00:20. Not verified: needs the guard dry run before 09:00 |
| P-VISUAL-UNMEASURED-HOLD | 14 -> 12 WAIT-FORM | 0 GEOM lines by REVIEW-NOW-HEAD in GEOM-REVIEW.md; the 09:05-09:30 release of 8 types depends on those lines | fallback: HEAD-INT-R3 self-review at 09:30 | only through the fallback |
| P-LAUNCH-SETUP-FAIL | 43 HEAD job deaths in 6 h | TOOL-CAS 6 (ADMISSION_TOOLS FAIL at preflight_route, 06:31-06:37), NOT-RUN missing input 6, die-clock kits 6, refused resumes 13 | per lane | TOOL-CAS cause not posted |
| C-TAP-LOAD | 3 -> 3 (+2 siblings, model) | hd_lep0N tap_assign A: max 1,789, 37 taps over the new cap 560 | LEPW-TAP-1, replay running | hd_ctl_n yes on probe. LEP: model only |

## Fixes that will not close as planned
1. hd_lep0N_w GRT: the two approved rows explain 7.5k of 8,488 overflow (table).
2. RSTFAN row vs the -543.81 path: the row is ROW-READY on a gate replay with no timing number (table).
3. Row composition on the LEP types: RSTFAN names D relays rst_rl_238 / rst_rl_195; LEPW-TAP-1 adds 24 / 35 taps and its landing_remap rewrote 89 relay names. The rows sit on different bases (W13s, W13t, W13u) in two lanes, with LEPW-STREET-1 (moves 13 anchored taps) and LEPW-WPORT-1 (moves hd_st_n4 E-face windows, 11 types) on top. TOOL-TAPASSIGN already hit "depth 7 != 2 (rst_rl_238)" on this exact combination. No combined replay of all LEP rows is posted (all3 bd41f0a360ed is the EAST rows only).
4. eco2 on hd_lep0N_w: routed -111.75 -> -116.96, stopped. LVT cone T0 gives +0.28 at GRT RC (RVT -70.83), not routed; the routed multi-VT arm is still placing.
5. C-TAP-DENSITY row b8e8560e4638: measured worse (str span 1,005 vs 425 um, hold -206.85 vs -97.44), OUT of all cuts. The cohort-pinning defect in --freeze-density has no fix.
6. C-TT-REPAIR-AFTER-HOLD: c8df40ad7e9 on main, but OT_HOLD_AFTER_TT is set in 0 of 4 die envs and 0 of 1,388 specs. hd_tile pilot interim: internal hold +26.2 after the guard; KEEP/RESTORE verdict not in yet. The default flip waits on it.
7. W13s 09:00:20 apply: launch-guard risk (table). A refusal also moves W13t (10:35) and every post-W13t LEP row (13:00 / 15:00 ETAs).

## Closed or down since the last cut
P-DIEJOB-NO-PROGRESS 1 -> 0 (heap fix b8269fd636). C-GPLTD-DROPS-LOGIC-CLUSTER closed by 7b404ee74012. C-PERBIT-STATION-MODEL-GAP: V3Ce measured GRT 0 on hd_mesh (was 46) and hd_ctl, in W13t. hd_spn_end 256dd proven inside W13s. C-LEG405 placed residue (serdes, tile, host_e): all positive setup/hold, advisory. C-CLKPIN-UNDER-MACRO: not a defect (3_place artifact). P-ABSPATH-WAVEPREP-LINEAGE fixed 125ce57c0eba.

## Static checks
New since the last cut: rstfan census (rst_reach_construct.py census --rtl-dir, main e7dc088439cf, report-only).
Still missing: (a) tree_eco fail-closed on a part with no target, plus a per-part tap spread gate; (b) street_rule orient mirroring; (c) landremap error -> PRE fail; (d) a recovery / async-group check in the reset reach census (the two LEP recovery violations passed rstreach 0 FAIL); (e) apply-guard dry run as part of the staged-cut checklist whenever a sign-off lands after staging.

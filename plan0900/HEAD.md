# HEAD (s81_head) plan for the 11-30 09:00 cut

Written 11-29 21:35 PST from hub posts up to 21:28. Live plan W13s 148712eff5f7 (event head_rp21z20NF15f_r18w13s_1129). Planning only; nothing posted or changed.
Tags: [measured] from a kit/gate report quoted in a post; [static] gate only; [model] estimate; UNSURE = not checked by me.

## 1. Decision

Build TWO forms tonight on one rt, apply ONE at 09:00:20.

- **W13v (primary)** = W13u d800d60e1df0 + combined LEP + serdes + mesh street + clock landing.
- **W13u2 (fallback)** = W13u d800d60e1df0 unchanged, re-gated and re-sealed. It failed tonight only on PRE (unnamed clk_t64 drop; then the 22 expired deferrals). Both are now fixed by files, not by plan edits.
- Die clock dme8 is NOT in either form (section 5). Its replay starts tonight.

No form lane is live: HEAD-FORM-R3 silent since 19:04. HEAD-INT-R4 starts HEAD-FORM-R4 at 21:45 (its own rule). Every step below is FORM-R4's unless named.

## 2. W13v compose order and base

Start from the plan that is already gated and probed, not from d800:

| # | Step | sha / file | Evidence | Note |
|---|---|---|---|---|
| 0 | Base = 12e25e451669 (intel1 HEAD-RSTREC-R1/rows/plan_RSTREC-1d_lepc2.json) | = W13u + LEPW-STREET-1v2 5a749ca54cab + TAP-1v2 + PADSPREAD3 + WPORT revert 3255e86e031e + RSTREC-1d frags f0ba950501ad / dd39862b78cf, NO fences | gate 10/10 on rt 59deba [static]; hd_lep0N_w CTS setup +66.87 TNS 0, recovery +396.28 on rt 2e8f [measured] | contains W13u (V3Ce stations, RSTFAN, ctl_n v5, clk_t64 drop) |
| 1 | GPLTD e2af0a361140 (types ^hd_lep0N(_w)?$) | in EAST-R5 w13u_lep_all 522a2618dcd2 | tool default by owner rule; setup -148.62 vs control -710.42, but CTS hold TNS -383k vs -89k [measured] | not counted as a gain; decision at GRT hold (EAST-R6, about 00:30) |
| 2 | LEP0N-PZSEAT-2 b2024c5f361d | intel1 HEAD-LEP0N-CLOSE/rows_final | gate PASS except the base deferral [static] | seat only |
| 3 | LEP0N-NZPREDICT-1 9bd9791faca1 + 2 RTL files from main c50d7f7ea1e (split e244e14c44d9, lep_nr 662af52c4009) | rows_final/LEP0N-NZPREDICT-1/rtl | equivalence 87658/87658, negative control fails [measured]; form gate NOT run | the W13v tree must be cut from main with these files; closes P-MAIN-RTL-NOT-IN-TREE |
| 4 | LEP0N-IOCHAIN-1 0e97521d6b01 | rows_final | place HPWL -11.6%, vertical -22% [measured, place]; gate was running 21:14 | IN unless its GRT probe 1129194208 is worse than control P2 1129181302 |
| 5 | RSTREC hd_lep0N re-solve on the IOCHAIN probe CTS census (reset_reseat.py solve, then apply) | owner HEAD-RSTREC-R1 | current frag was solved on W13s placement; residual -67.76, 5 endpoints [measured] | if no re-solve by 01:30, keep frag f0ba950501ad as is |
| 6 | hd_serdes row 236074ab8ede + kit_wave ops 96b9c3995add (item_env OT_REGDUP=0) + drop line c4134c5e94ad | intel1 HEAD-SERDES-R3/rows | gate PASS, PRE 0 with deferral v4; tap_assign max 995, over_cap 0 [measured, CTS] | needs rt with main 5d94ff276f0 |
| 7 | Sparse-cap street, hd_mesh leaves ONLY (cap viol 65 -> 17) from 17a8c719271d | epyc9 spcap_kit/out_rs/head_sparsecap_row.json, base W12f | [static] only | re-run the tool on the composed plan for hd_mesh; the hd_lep0N_w leaves are covered by STREET-1v2 |
| 8 | Clock landing: re-run clk_land_clear.py --max-move-um 120 on the composed plan, LAST | PROP-CLKLAND row_plan efaefc20b7d2, ledger 660c97a4bda9 | gate 10/10 on W13u, rt 764d [static]; 217 sites in 8 types, residual 4 on hd_tile | must follow every seat-moving row (2, 4, 5, 7) |

Files every gate needs:
- compose_drop_list.txt = dl_w12f bf9e0ac0d904 + serdes line c4134c5e94ad (clk_t64 is already in bf9e).
- phase_bind_deferred.json = v4 98660d163ffe (hub autopilot/head-int-r4/phase_bind_deferred.v4.json).
- kit_wave edits staged with the apply: item_env hd_host_e OT_GRT_CONG_ITERS=60 kept; hd_serdes OT_REGDUP=0; hd_lep0N_w OT_GRT_CONG_ITERS=60 and the OT_TAP_ASSIGN opt-out until TOOL-TAPASSIGN posts the B8 verdict (due about 23:00); the LEP env marker OT_KW43_FIX removed if it is still there (RSTREC 19:43: LAUNCH-REFUSED KNOB-NOT-REACHED). UNSURE whether it is still set.

only_items for W13v: W13s 15 + hd_mesh + hd_lep0N_w + hd_serdes. hd_lep0N stays out (section 6).

## 3. Conflicts

1. **22 expired ADV-PHASE-BIND deferrals.** Since 21:00 every HEAD gate fails PRE. INT-R4 re-dated them at 21:16 (v4, owner HEAD-INT-R4, eta 12-01 09:00). Two open points: (a) COORD has not accepted the re-date (asked 18:53); v3 had a COORD accept. COORD should answer tonight. (b) Every row gate run with v3 must re-run PRE with v4 (PRE only, minutes; SERDES already did, 0 findings). The derive itself needs routed views of about 12 types, and dme8 changes the tree it derives on, so derive once, on the dme8 tree.
2. **Clock ports ab3825a39255 (43 ports on hd_lep0N_w) against TAP-1v2.** Both re-tap the same type. The ports row was judged on W12f ports, has no probe and no render review, and it would void the +66.87 CTS result and the RSTREC hd_lep0N_w solve. LEFT OUT (section 5).
3. **RSTREC against tap and seat rows.** Any tap or stage-seat change moves the reset copies. Order is taps, PADSPREAD3, seats, then RSTREC. hd_lep0N_w is consistent as probed in 12e25. hd_lep0N needs the re-solve of step 5.
4. **LEP0N rows are based on e1c44f50e4b0, not 12e25.** They are op lists on hd_lep0N stage groups 110-120, rx3_addr_pz and verilog_defines. Apply as ops; the gate (G0, bind) must show no overlap between IOCHAIN rects and the 287 RSTREC relay seats. UNSURE until gated.
5. **Clock landing against in-flight W13s kits.** It changes the block of hd_host_e (wave kit: GRT 0 at 60 iterations, setup +121.11 [measured]) and hd_spn_wshim_rx (private route kit). If either signs off before 08:30 the launch guard refuses the apply (P-APPLY-GUARD-SIGNED-TYPE, as on 11-27). Drop the clock-landing leaves of those two types at compose; DEFERRED to 11-30 21:00, owner PROP-CLKLAND. Keep hd_lep0N, hd_lep0N_w, hd_mesh, hd_serdes, hd_tile, hd_host_w. The same check applies to hd_st_n4 (private route kit; W13v must leave its block equal to W13s).
6. **Clock landing against dme8.** dme8 regenerates the reserve rows of 8 types and shows ADV-CLK-LAND-OBS 92 (base 29). clk_land_clear must be re-run when dme8 lands. It is a script row, so no hand work.
7. **Seal bound to rt (P-SEAL-COHORT-RT-BOUND).** A seal republished on one rt fails kit_rtl on a later rt when bootstrap RTL differs; this killed the 79e3 seal tonight. rt moved 6 times since 18:31 (now de668f42ab80). Final gate, re-seal and publish_gate must all run on the rt that is current at 09:00. Ask SHARED-GATES for no promotion that touches HEAD bootstrap RTL from 05:30 to 09:10.
8. **rt bind fallback.** On rt 128c and de668f4 wave launches of QC, S81, KV fall back to an old bind rt; fix 87c3b4b35ed was not promoted at 21:18 (intel2 disk; 263 G free at 21:28). UNSURE whether HEAD is affected. Gate on the rt that carries 87c3b4b35ed and run bind_rt_follow for s81_head before the apply.
9. **gen_hosts.** Live s81_head gen_hosts has 8 hosts (epyc7, epyc8, intel2, intel1, epyc9, epyc10, epyc13, epyc2); the W13u seal was replicated to 3. Replicate the new tree to all 8 or the apply fails as KV's dry run did.
10. **Three LEP bases (P-PRIVATE-BASE-DIVERGENCE).** 836ae139f1b5 keeps hd_lep0N_w fences and is void. Only 12e25e451669 is used.

## 4. Gates, durations, what starts tonight

Measured durations: form gate 27 types 58 min warm (3518 s, 48 threads), about 1 h 45 with republish; kit_rtl dry 8 min; GENDRY 98 s on the fixed rt.
Hosts: intel1 scratch 110 G free and falling 47 G/h (floor 100), so run gates on epyc8 and epyc13, not intel1.

| When (PST) | What | Owner |
|---|---|---|
| 21:45 | FORM-R4 starts; COORD answers the deferral re-date | INT-R4, COORD |
| 21:45-22:30 | Compose W13u2 and W13v r1 (steps 0-4, 6-8); cut tree from main with c50d7f7ea1e | FORM-R4 |
| 22:30-00:30 | Gate W13u2 (epyc8) and gate W13v r1 (epyc13), in parallel | FORM-R4 |
| now | hd_lep0N_w GRT on the composed form: continue probe 1129194009 (epyc9, at CTS) to GRT. The combination was never routed globally. | HEAD-RSTREC-R1 |
| now | RSTREC hd_lep0N re-solve when the IOCHAIN probe reaches CTS | HEAD-RSTREC-R1 |
| now | dme8 pocket-form placement replay + strict bind, LATCHECK, G0 on base W13u | HEAD-TILE-R5 |
| now | Review the W13s kits at WAIT-VISUAL (hd_ctl, hd_host_n, hd_spn_end, hd_spn_eshim_rx/tx, hd_spn_wshim_tx, hd_st_n3_transit, hd_turn_b); auto review is skipped for the die, so they idle | INT-R4 assigns |
| now | Two plan reviews of the W13v renders (hd_lep0N IOCHAIN seats, hd_serdes, hd_mesh). Parallel; they gate sign-off, not launch | INT-R4 spawns |
| 23:00-01:00 | Verdicts: TAPASSIGN B8 (23:00), RSTREC hd_lep0N CTS (23:30), P1/P2 GRT hold and IOCHAIN GRT (00:30), NZPREDICT+PZSEAT CTS 1129203513 (00:30) | lanes |
| 01:30 | Row freeze. A row with a measured regression is dropped as DEFERRED + owner + eta | INT-R4 |
| 01:30-04:30 | Compose and gate W13v r2 if the row set changed | FORM-R4 |
| 05:30 | Last start for any gate, on rt/current | FORM-R4 |
| 06:30-08:00 | Re-seal, replicate to 8 gen hosts, candidate, launch guard, publish_gate --commit (GENDRY fix 313fd4134246 is in rt, so no exception is needed) | FORM-R4 |
| 08:30 | apply v2 script posted; faked-clock dry run | FORM-R4, INT-R4 |
| 09:00:20 | Apply | INT-R4 |

Apply conditions for W13v: gate 10/10 with cohort 27/27, LATCHECK 334/334, G0 0 errors; PRE 0 findings with the two files of section 2; publish_gate PASS on rt/current; launch guard PASS against the 08:30 signed list; compose check lists every HEAD ROW-READY row as IN or DEFERRED + owner + eta.

## 5. Left out, and why

| Row | Why | Owner, eta |
|---|---|---|
| Die clock dme8 (plan 8fba183a40a9, MANIFEST df5c8a8d3133) | Manifest says NOT FOR ADOPTION: placement replay, strict bind, LATCHECK, G0 not run; reviews r3 and r4 BAD, fixes not re-judged; not composed on W13s; 7 type views to rebuild, hd_mesh re-sign. Landed hops fail before and after (TT setup margin -633.70, FF hold -523.72 [measured]); that is C-DIECLOCK-PHASE-BIND, not dme8. | HEAD-TILE-R5 replay tonight, FORM-R4 compose; 11-30 21:00 |
| Clock ports ab3825a39255 | Conflict 2. Re-judge on the tap_assign dump of probe 1129194009; if over_cap is 0, close as not needed. | PROP-CLKTAPS; 11-30 21:00 |
| hd_lep0N and hd_lep0N_w fences (CLANDFENCE, CLANDFENCE2, rx_l3_ctl, coll_i1/i2) | DPL-0033 in two probes [measured]; hd_lep0N_w fences have no purpose (0 paths in coll_i1/i2). | HEAD-FENCE-R1 (silent since 18:58); no date |
| LEPW-WPORT-1v2 | No overflow gain, setup 30 ps worse [measured]. Dropped. | closed |
| East arm 1 (+1 station), arm 2 env | Arm 2 moved 0 cells; arm 1 -478.01 [measured]. | closed / parked |
| Clock landing on hd_host_e, hd_spn_wshim_rx | Conflict 5. | PROP-CLKLAND; 11-30 21:00 |
| SEAMHOLD-LOCKUP-SERDES-RST, C-START-RAWRST-SETUP | Model lost with epyc12; need routed views. | HEAD-SERDES-R3; after routed views |
| hd_lep0N in only_items | Section 6. Its rows are in the plan; the type is not launched. | HEAD-LEP0N-CLOSE |

## 6. Remaining blockers

**hd_lep0N** (measured sign-off blocker, so the launch hold is justified):
- GRT overflow 1,461,567 on W13s (old tools); 669,464 and 618,478 on current tools at tap-balance GRT. Vertical demand in a 337 um channel between the two lep_pair macros (OBS M1-M5) that holds all logic and 25 SRAMs.
- IOCHAIN-1 is worth about -14% [model]; not enough. Y growth does not fix it (V 1.12 -> 0.92 [model]); TXSWAP was rejected by model.
- Structural fix: move the two safe_write SRAM columns out of the channel into the west side strip (y 850-1340, use 0.08 / 0.24), with a stage register on the bank buses (+1 cycle is pre-approved). Model says channel core falls to about 1.0. Target before any kit: hot-river V <= 1.0 in the RUDY model, then one place+GRT probe. This is my proposal from the lane's what-if; no row exists. Owner HEAD-LEP0N-CLOSE, row draft by 11-30 12:00, 21:00 cut.
- Setup: pop loop -137.5 / -172 (NZPREDICT-1), addr_pz (PZSEAT-2). CTS verdict 00:30.
- Recovery -67.76, 5 endpoints: RSTREC re-solve (step 5).
- Hold TNS -383k at CTS with GPLTD against -89k control: EAST-R6 reads GRT hold; if worse, the fix is in the gpl_td tool. PROP-GPLTD is dead; COORD names a fixer.

**hd_lep0N_w** (launches with W13v):
- GRT overflow 2184 -> 1 with STREET-1v2 (one M5 gcell with capacity 0 at 479.4, 644.1) [measured], not re-measured with TAP-1v2, PADSPREAD3, RSTREC or on current rt. Tonight's GRT probe answers it.
- If the residual stays: street leaf that opens that gcell (move the reserved site), plus OT_GRT_CONG_ITERS=60. LEPW-R1 is done; owner HEAD-LEP0N-CLOSE or a new LEPW lane named by INT-R4.
- Hold -119.78 before route [measured, CTS]; read at GRT.
- Hold record HEAD-W12F-EAST-WSTART-REACH is still set. Its reason is gone at CTS (+66.87); INT-R4 releases it with the apply if the GRT probe shows no setup fail.
- tap_assign: 4768 -> 15080 overflow under the old default [measured]; opt-out stays until the B8 verdict.

**Die level:** C-DIECLOCK-PHASE-BIND (26 rows, 22 deferred) and the parent I/O hold check (7 HEAD names rest on records with the parent check NOT RUN) have no running job. INT-R4 owns the derive; nobody owns io_hold_parent.

## 7. Fallback ladder

1. W13v full.
2. W13v without the rows that fail at 01:30 (IOCHAIN, NZPREDICT, GPLTD, mesh street, clock landing are each separable; the 12e25 base + serdes is the minimum).
3. W13u2 (gated in parallel from 22:30, so it costs no time). hd_lep0N_w then stays out of only_items (16 items), as ruled at 18:55.
4. Stay on W13s. Still apply the kit_wave-only edits (item_env) and roll to 21:00.

A third roll of W13u is the outcome to avoid: it has slipped 09:00 and 21:00 today for process reasons, with no measured design blocker.

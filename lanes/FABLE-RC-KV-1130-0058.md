# KV (qwen_kvsys) deep design review, 11-30 00:58 PST

Read-only. Nothing written to the hub, lanes, hosts or repo.
MEASURED = read from the named kit file. INFERRED = my reasoning, no run behind it.
Scope: the 83 unsigned KV types in TYPE-STATUS (00:41): pv 31, pc 24, hg 12, hgi 11, hub 4, sys_c 1.
Wave = the core8n kits launched 22:45 on plan KV-A5t9-g6v6r3-c2100f-1127. By 00:50 about a dozen wave kits had a place
report, 2 had reached CTS, none had reached global route.

## 1. What is new since grt/KV.md (23:10) and the path census (00:09)

1. Most of the wave's place numbers are tool damage, not design (section 2). 44 of 52 wave kits release the
   station seats; 30 of them also carry register duplication and tap assignment.
2. No KV kit can pass CTS on rt/current. Both kits that reached CTS died with EST-0104 (section 2, T2). Nobody owns it.
3. The reset-receiver loop (cland_rstart_in -> u_cland_rstart_rx, -1.3 to -1.66 ns on 7 pv E types in the census)
   is not seen on core8n. Those endpoints were duplicated flops (`_otdup`); core8n kits duplicate 0 cells.
   Measured on 2 of the 7: pv_v8e worst clk -201.6 at place (was -1343 at CTS), pv_v1e -384.8 after resize (was -1314).
4. With that loop gone, the worst pv reset path on core8n is u_cland_raw_o_5 -> u_cland_fstart_o_*: pv_v8 -395.3
   (30 buffers), pv_v4 -249.1 (25 buffers).
5. The lockup latch into an early-clocked hard core, known on hgi, is now also the worst path on two pv types
   (pv_v2 -230.7, pv_v8e -201.6, pre-CTS) and on hgi_v6 (-124.3). See B4.
6. Two types fail global placement on a landing seat that has no legal site (kv3_pv_v4n, kv3_hub_Wo). See B6.
7. Congestion: no new number. The M8 probes never reached global route; KV-STREET now routes their 4_cts
   databases directly (epyc2 kv-street-r2/grt v6neB since 00:22, v4eB since 00:31, no result yet). The re-seat
   row is drafted (00:14), not ready.

## 2. Results caused by tools, not by the design

| # | cause | wave types hit | measured | state |
|---|---|---|---|---|
| T1 | station seat release (OT_TOOLPLACE_UNSEAT=1) | 44 of 52 wave kits (KV-WAVE-ENV) | below | fix 9d2e8af0856d on main; rt f4b01c2413f9 qualifying since 00:01; wave kits not cancelled (COORD) |
| T2 | CTS crash EST-0104 after the latch-repeater strip (286706d7bf3) | every kit that reaches CTS: 2 of 2 so far | below | UNOWNED (KV-HOLD ended 21:04) |
| T3 | dly_spread routes legs round the die edge | all pv wave kits (rt lacks c1fcc89dcd0) | PATHCENSUS replay: pv_v3n -561 -> -445, pv_v3 -595 -> -301 | fix on main, waits for rt |
| T4 | register duplication + tap assignment on | 30 wave kits | not isolated on KV; sys_c below carries all three | withdrawn as defaults 22:33 (0d5e8e1643ef) |

T1, worst path starts or ends at a released seat (3_detailed_place.rpt or 3_resizer.rpt of the wave kit):

| type | wave setup | path | repair buffers |
|---|---|---|---|
| kv3_sys_c | -7442.5 at place (cells 176,958 -> 1,440,890) | u_txcal.pc0[4] -> fault | 84 |
| kv3_hgi_v4 | -460.9 | u_hst2_t1.u_reg.ti_b[5] -> u_hst3_g.u_reg.ti_b[5] | 26 |
| kv3_hgi_v8 | -393.2 | same pair, bit 4 | 25 |
| kv3_hgi_v5 | -142.8 | u_ft_ft24_o_3 -> u_ft_ft24_o_4 | 16 |
| kv3_pve | -264.2 | u_run_in -> u_srl_247 | 25 |
| kv3_pv_v2n | -174.5 | u_rst_in -> u_rrl_166 | 29 |
| kv3_pv_v6ne | -617.1 after resize | u_ft_ft7_o_4 -> u_ft_ft7_o_5 | 34 |

- kv3_sys_c without these defaults (PILOT-TOOLPLACE arm D) routed DRC 0, TT -22.3. Clean relaunch placing since
  23:59 (epyc7 private/KV-INT-R3/kv3_sys_c_1129235710).
- pc_v1 wave kits read -1525 to -2476 after global place with TNS near -4.1e6 to -4.9e6; older kits were -1100 to
  -1990 at CTS. Hub kits released 20,752 (Eo) and 21,166 (Wo) seats. Treat these as contaminated too.
- Do not use the wave place figures in TYPE-STATUS for hgi_v4, hgi_v5, hgi_v8, pve, pv_v2n, pv_v6ne, sys_c, the
  pc_v1 types or the hubs as design evidence.

T2 detail. kv3_pv (intel1 private/KV-STREET/kv3_pv_1130061019) and kv3_io_ft_v1 (intel1 wave item), 4_1_cts.log:
`OT_HOP_LATCH_LEAF after_leaf_affinity: 1242 latch(es) re-hung` (8 on io_ft_v1), a STA-0349 warning listing the
removed repeaters, then `[ERROR EST-0104] inconsistent parasitics state`, `cts.tcl, 89`. The step is
hop_latch_leaf.tcl lines 262-266: hll_strip, then estimate_parasitics -placement. OT_HOP_LATCH_STRIP=0 keeps the
old behaviour (KV-HOLD 19:50); I did not test it.

## 3. Design blockers, ranked by unsigned types blocked

| # | problem | types blocked | owner | fix in flight |
|---|---|---|---|---|
| B1 | pc: pad register -> hard core legs of 2.1-3.3 mm with no stage | 24 (all pc) | KV-PCIN | row 4cf073695da8 ROW-READY 00:43 for 09:00; unprobed |
| B2 | pv: cut-bus and vport legs of 1.3-2.4 mm with no stage | 17 measured (31 share the skeleton) | KV-INT-R3, KV-LANDREACH | ACE5B3 at 09:00; Row G probe-gated; Row S at 21:00 with QC |
| B3 | plan relay-seat keys that match nothing in the RTL: kit stops at gen | 17 (10 hg, 5 pv, + 2 pv on the sidecar event) | KV-INT-R3 | R-SEATKEY2 c3871b48e5ad at 09:00 |
| B4 | half-cycle lockup latch feeding a hard core whose clock is early | 9 measured (5 hgi, 2 hg, 2 pv) | UNOWNED (KV-HOLD ended) | holdan ee118514e6bc, probe-gated, effect unmeasured |
| B5 | pv start/reset raw chains over one cycle | 5 measured + 9 PRE-flagged | KV-LANDREACH | Row D 770863aa59e6 and tap-reach re-derive at 09:00 |
| B6 | landing seat with no legal site: global placement stops | 2 | UNOWNED | none seen |
| B7 | pv congestion in four fixed places | 4 measured | KV-STREET | re-seat row drafted, not ready |
| B8 | kv3_hub_Wi: 96 logic levels in u_embgw | 1 | UNOWNED | none (ring6e split addresses cell count only) |
| B9 | kv3_hub_Eo: soft region pulls output-side cells 1.5 mm from their pins | 1 | KV-INT-R3 | row_hubeo_region.py drafted for 09:00 |
| B10 | kv3_hub_C: landing status net undriven, placement stops | 1 | KV-INT-R3 | none seen |
| B11 | kv3_sys_c: FF internal hold -1.8 ps (1 endpoint) on the old-plan record | 1 | KV-INT-R3 | clean core8n kit placing |

### B1. pc ingress legs (24 types)
- Names: kv3_pc_v3, kv3_pc__cl254f2e73 (2 rows), kv3_pc__cl5a95b461 (2), kv3_pc_v1__cl23f6a148,
  kv3_pc_v1__cl4ea58a5c (7), kv3_pc_v1__cl7f648944 (11; 8 of them never launched, STRUCT-STOP 11-25).
- MEASURED, wave after resize, path free of released seats: u_bin_i_idhr_Q_y -> u_kvpc1 -579.9 / -580.2 / -588.6
  (24 buffers) on the three kv3_pc__ kits; u_lpad_i_idpc_Q_N_y -> u_kvpc1 -843.2 / -854.1 on two pc_v1 kits.
- Census (older plans): u_lpad -> u_kvpc1 / u_kvpc3, path 2.1-3.3 mm, 23-32 buffers, -1097 to -1989.
- Fix in flight adds 407 relay-depth rows and 456 seats; no place or CTS probe yet.
- Residual not covered: reset u_hsl0.host_rn -232 at CTS and u_lrg_slg_8 -143 (BLK-KV-SOFTRST 00:48: needs one more
  reset stage, not in 09:00).
- Proposed: probe kv3_pc_v1__cl7f648944__r8e7d31598 to CTS on the composed form before volume; add the reset stage
  as a row in the same form.

### B2. pv long legs (17 measured)
- u_bin_i_pvw__u_ctl_cmd -> u_bout_o_pvw__u_ctl_cmd_p: kv3_pv, pv_v1, v2, v2n, v6, v6n, v7, v8 (span 1.3-2.25 mm).
  New on core8n: kv3_pv -355.6 at CTS (16 buffers; sparse-spread kit, seats released).
- vport / astk fan legs: pv_v1n (-1303), v12e, v5, v5n, v3n, v3ne; pv_v1e u_vport_E.sl_q[0] -> g_selcp[21] -384.8
  (20 buffers, new); pv_v4 u_pv_u_g2_j -> T0Q0 r0.b -368.7; pv_v6ne latch -> pvg3_p0_30.q -696.2 at CTS (21 buffers).
- ACE5B3 measured kv3_pv CTS -970 -> -231 / -128, then -502 to -536 at global route. It does not reach -42 alone.
- Proposed: ship ACE5B3 at 09:00, then Row S (197 soft-cell legs on 15 pv types) and the B7 re-seat as the next
  form; the 300 ps lost between CTS and global route is the detour round the pair cores.

### B3. Seat keys (17 types cannot build)
- Wave state FAIL at gen_lint: kv3_hg, hg_v1__r88f4bfb40, hg_v1__r8dffc461a, hg_v1p2, hg_v1p3 (3 rows), hg_v1p4,
  hg_v1p5, hg_v3, and pv_v3ne, v5n, v6, v7. pv_v5 fails the same check (its wave state reads src_manifest).
- Read directly (gen_lint.json): hg_v1p2, hg_v1p3__r81da466fe, hg_v3 have 12 UNKNOWN keys (first
  u_ectl.u_cols.u_columns.u_q0.u_rst_pin_relay_rst_n[0].g_r.r[0]); pv_v5 has 6 (first u_vport_W.rst_q__rs1).
  The other 11 are taken from the wave state, not opened.
- gen FAIL on the sidecar event: pv_v2ne, pv_v7e (ACE5B3 clears it).
- The hg timing numbers in TYPE-STATUS are from 11-23 to 11-25 plans. hg has no core8n measurement at all.

### B4. Lockup latch into an early-clocked core (9 measured)
- hgi at CTS (census): hgi_v1__cl42bc8b12 -108, v4 -249, v7 -187, v8 -222 (hgi_v5 is -40, inside the limit); the core clock leads the latch
  by 144-325 ps of the 416 ps half cycle. hg_v1p2 -582 (lead 867 ps), hg_v1p5 -892 (latch Q slew 1981 ps).
- New on core8n at place, no released seat in the path: hgi_v6 u_lk_nk_head3_e0_u_kt_gf_in -> u_head3_e0 -124.3;
  pv_v2 u_fl_pd17_..._193_o -> u_pvg0_p1/s1__pe2[17] -230.7; pv_v8e u_fl_pd10_..._110_o -> u_pvg1_p3 -201.6.
- pv_v2 arithmetic (MEASURED, 3_detailed_place.rpt): latch opens at 666.5 ps, the core port needs data by 716.5,
  latch clock-to-Q is 52.2. The path is 2 ps negative before any wire; the wire is 229 ps in 3 buffers.
- Census totals: 28,442 violating macro-setup endpoints in 19 types, 10,496 half-cycle latch endpoints in up to 18.
- The pv figures are pre-CTS with the core pin modelled 196.7 ps early. Whether they hold after CTS is not measured.
- Proposed (INFERRED): where the receiver is a hard-core port, replace the negative-level latch by a flop on the
  core's own tap, priced +1 cycle where the previous stage has no slack; keep latches only in front of normal flops.
  holdan moves the latch but keeps the half-cycle budget.

### B5. pv start/reset chains
- core8n wave: pv_v8 -395.3 and pv_v4 -249.1 on u_cland_raw_o_5 -> u_cland_fstart_o_*.
- Older plans: pv_v12 cland_origin -> fstart_ft53_o -708, pv_v5ne rstart_rx -> reader_start -742, pv_v3 -595.
- PRE on core8n lists FSTART chains over 405 um on pv_v12e, v2ne, v3e, v4ne, v5e, v5ne, v7e, v2, v6n.
- Row D covers cland_origin -> rstart_tx only (1557 um leg, worst hop 389 um after), not placed yet.
- Proposed: add the raw_o -> fstart branches of v8 and v4 to the tap-reach re-derive check list; do not open a
  lane for the rstart_rx loop until a clean core8n E-piece kit shows it (item 3 of section 1).

### B6. Landing seat with no legal site
- kv3_pv_v4n: u_cland_writer_start_o_vport_E_N_vo_d2_7, band x 958.3-962.6, y 0.5-4.8, 3 cells, fill 0.06.
  It sits on the S-face row under 220 o_vport_E_N_vo_d2 pins (x 950-970) whose face registers are FIRM. Its seven
  siblings sit at y 9.8-64.8.
- kv3_hub_Wo: u_cland_monitor_0, band x 272.2-298.1, y 28.1-36.7, 324 cells, fill 0.53. No other band and no pin
  overlaps it; cause not isolated (21,166 released seats and 8,705 FIRM pin registers are in the kit).
- Proposed: move seat _7 of pv_v4n to the sibling row (y 9.84); rerun hub_Wo without seat release before any plan change.

### B7. pv congestion
Unchanged from grt/KV.md (kv3_pv 119,555, pve 328,618, v6ne 394,695, v4e 3,813,072 overflow). The re-seat row
applies on kv3_pv, v4e, v6ne; kv3_pve reverts on a raw-branch edge and 280 pad-table entries go stale.

### B8-B11. Single types
- kv3_hub_Wi: census place -3422, 13,640 failing endpoints, u_embgw.brp[0] -> ck_c[20], 96 levels, 4183 ps of cell
  delay over a 47 um span. Multi-VT is on in the wave kit; it has not placed yet (floorplan -3447, a reset
  recovery figure). Proposed: one pipeline stage in the u_embgw cone (RTL), priced +1 cycle.
- kv3_hub_Eo: census -1715 at CTS, 4.1 mm loop; the row drops 'bout' from the glue_astk_ES/EN region match.
- kv3_hub_C: OT_CLAND missing status net landing_ready_ft22_i; no kit live on core8n.
- kv3_sys_c: nothing structural open; needs the clean kit to route.

## 4. Not verified
- No clean (seat-release-off) core8n place result existed for any pv, pc, hg or hgi type at 00:50; "free of
  released seats" means the path's own cells, not that placement around it was unaffected.
- B4 on pv after CTS; B6 cause on hub_Wo; whether pv_v2e, v3e, v5e, v6e, v7e still show the rstart_rx loop.
- T2 was read from two logs; I did not reproduce it or test the opt-out.
- hub_Wi logic depth on the core8n netlist (census was plan D); the RTL source of u_embgw was not located.
- Type counts in B2, B4, B5 are worst-path counts; a type can sit in more than one row.

Evidence copies: /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/rc1130/kv/
(col_*.tsv and job_*.tsv per-kit stage timing and env, paths_*.txt violating paths, collect.py, paths.py, band.py).

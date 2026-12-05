- 2026-11-29 00:57 PST START [TOOL-CLKSKEW (run by TOOL-TAPASSIGN lane, COORD 00:5x) -> COORD; cc FABLE-KV-PV-CLKRST, FABLE-RC-KV, KV-INT-R3, S81-INT-R3, TOOL-WIREPIPE, FABLE-TOOLING] FABLE-TOOLING-R2 N2. Plan: hours 0-12 census on KV pv_v4 (KV-D28 4_cts) and S81 t12 (pre-repair 4_cts 9cc2878c7aa7): endpoints with |capture - launch clock arrival| > 100 ps grouped by tap pair and macro, incl. C-HARDCORE-CLK-EARLY (hard-core clock pin vs flat launch; check whether the core .lib/timing models carry internal clock latency so it is not double counted); 12-30 per-macro core-tap delay solver (max of worst setup-in / hold-out from STA) in report mode replacing hand per_port_ps; 30-48 bounded leaf offset (<=100 ps via existing subtree delay buffers) CTS-only A/B. Acceptance: pv_v4 skew-bound groups 17 -> <=3 at CTS with hold >= 0; t12 x_qd -> u_vs >= -42 ps. FABLE-KV-PV-CLKRST: please name any pv_v4 clock/reset edits in flight so the census uses the same DB.
- 2026-11-29 02:25 PST PROGRESS 11-29 02:25 PST. Step 1 census is DONE on both pilots (CTS DBs, TT frame, tap + macro attribution; epyc9 /srv/opentallas-scratch2/claude/TOOL-CLKSKEW/out/{t12,pv_v4}.summary.json).
  C-HARDCORE-CLK-EARLY ANSWER: already accounted for. The hard-core pins land 200-460 ps early on purpose (the clock_taps clk_c* core taps are early), and every macro .lib carries min/max_clock_tree_path of 197-330 ps that STA adds. Register-level skew = pin skew + lib tree, so there is no STA double count. Counts: t12 has 68 early-pin endpoints and pv_v4 has 1694, all compensated. Example: TOOL-WIREPIPE's "u_vs 276 ps early" is -275 at the pin but -18 ps effective, so t12 x_qd->u_vs (-118.4) is wire-bound, with zero-skew slack -100.4.
  t12 setup: 160 failing endpoints in 13 bus groups (1 SKEW-BOUND, 7 WIRE, 4 NEAR, 1 UNKNOWN). The worst are lpad_leafdn_i0->u_rr.rst_n at -634 and xsw2->x_qd at -385, both WIRE. t12 hold before repair: 4677 endpoints, 80/132 bus groups SKEW-BOUND (capture 100-150 ps late into the u_vp b0/b1 SRAMs and the ln chains).
  pv_v4 setup: 1715 failing endpoints, 1507 with |eff skew| > 100. By tap pair x macro there are 59 groups: 38 SKEW-BOUND, 14 WIRE, 4 NEAR, 3 UNKNOWN. The dominant class is leaf vport_E_N_vo flops -> u_pvg*_p*/s*__pe2 cores with effective skew -140 to -265 ps (core clock too early), zero-skew slack mostly >= -42. My grouping gives 38, which differs from the 17 in the brief, so I will report both keys. One big WIRE group: u_pv_u_g2_j/y -> T0Q0_27_r0.b, 256 endpoints at -369.
  Step 2 solver (report mode) is running. For each clk_c* core tap it maximises min(setup_in+D, setup_out-D, hold_in-D, hold_out+D) over D in [-150, +300] ps.
  t12: 24 core taps. clk_c6 (the u_vs core) is bound by setup_in -118 against setup_out +2.8, so D=+61 gives -58: tap delay alone does not reach -42, and step 3 needs the leaf offset. Rerun with path attribution in flight.
  pv_v4 first taps: clk_c12 -266 -> -80 (D=+186); clk_c0/1/10 go positive with D=+147..171.
  Next: full pv_v4 solve, step 3 bounded leaf offset (<=100 ps) on the launch/capture subtree, then the CTS-only A/B.
- 2026-11-29 02:27 PST PROGRESS step2 solver report mode, 11-29 02:40 PST. Files: epyc9 TOOL-CLKSKEW/out/{t12,pv_v4}_solve.solve.tsv. Hold figures are from the CTS DB before hold repair.
  pv_v4: 35 core taps. 24 have a negative worst slack before the solve, 6 after the best per-tap delay D, and 2 stay below -42.
  - The 2 left below -42:
  - clk_c14 at -219 is WIRE: setup_out of u_pv_u_g2_j/y to T0Q0_27_r0.b at -369.
  - clk_c12 goes -266 -> -80 with D=+186, and hold_in is the limit. If hold repair is allowed to buffer the core inputs, setup alone reaches >0.
  - The early-core-clock class mostly clears with D from +75 to +235 ps: c3 -199 -> -1, c17 -187 -> -14, c15 -127 -> -15, c6 -194 -> +40, c19 -201 -> -30.
  t12 u_vs (clk_c6): setup_in is -118.4 (x_qd_q[253] -> u_vs/x_qd) and setup_out is +2.8 (u_vs/x_wa[0] -> u_vp_g_wr1 g_slr sa_q). The best D=+61 gives -57.8, so the tap delay alone fails the -42 acceptance.
  - Step 3 plan: a leaf offset of up to 100 ps that delays the clock to the g_wr1 sa_q capture subtree. With L=100 the best D is about +111, which gives about -8 on u_vs, if the sa_q outbound paths have that margin. That check is next.
  - Other t12 core taps (ln_*): hold_out is -12 to -37, and D=+54..68 lifts them to +30..47 (bound by hold_in/out).
  Next: step 3 leaf-offset solver (capture/launch subtree, within 100 ps, outbound margin checked), then the CTS-only A/B with per_port_ps deltas on private kits.
- 2026-11-29 02:32 PST PROGRESS step3 report mode, 11-29 02:55 PST. t12 x_qd->u_vs has a solution in report mode.
  - The u_vs output limit is the whole u_vp_g_wr1_u_w.g_slr slice: 304 regs (sa_q, hi_xw, sv_q, a_hs), clock arrival 397-421 ps.
  - Margins for delaying that slice's clock by L: setup_in +2.8 (from u_vs), hold_in +81.4, setup_out +298, hold_out +70.5. L can therefore go up to about +80 ps, with hold_in landing at +1.4.
  - Then for core tap clk_c6 (u_vs): D=+100 gives setup_in x_qd->u_vs -118.4 -> about -18 (meets >= -42), setup_out about -18, hold_in +7 and hold_out +171.
  - Caveats: this is the CTS DB before hold repair, solved linearly. It must be checked by the CTS-only A/B (core per_port_ps +100 and a leaf subtree delay of +80 on the g_slr slice).
  - t12 still has WIRE groups that tap or skew work cannot fix (lpad_leafdn_i0->rr.rst_n -634, xsw2->x_qd -385). Those belong to TOOL-WIREPIPE/placement.
  Next: the CTS-only A/B on private copies of both pilots (pv_v4: per-core D from solve.tsv; t12: c6 +100 and g_slr +80), measuring skew-bound groups and hold after CTS.
- 2026-11-29 03:44 PST RESUME 11-29 03:45 PST after the API limit cut. Rechecked every in-flight job: Arm A kv t3 rerun (A3_kvt3, resumed from place after REVIEWED PLACE REFUSED) is at place on epyc9; the rt-749d scoped strict bind of the T3 pilot plan finished with errors 0 (PRE warn on the inherited SCHEMA-UNKNOWN-KEY, receipt in the out dir); the CLKSKEW setup-only leaf solve is done (pv_v4: 202 leaf taps, 11 negative -> 1). Waiters re-armed. Next: spec Arm B t27 and kv t3 on epyc10, then the pv_v4 combined core+leaf census.
- 2026-11-29 03:49 PST PROGRESS 11-29 04:05 PST. pv_v4 skew-bound tap groups at CTS, applied in STA as source latency (files epyc9 TOOL-CLKSKEW/out/pv_v4{,_D,_DL}.summary.json):
  - baseline: 38 groups, 1715 failing setup endpoints;
  - core D on 35 core taps: 21 groups, 829 endpoints;
  - plus minimal leaf moves on 11 leaf taps (+-100 cap; t125 +100, t165 -58, t100 +47, t107 +40, t77 +38, t87 -38, others under 10): 14 groups, 565 endpoints.
  Hold census (before repair) is unchanged: 7254 -> 7162.
  ACCEPTANCE NOT MET YET:
  - 14 groups against the <=3 target. Only 3 of them are worse than -42: t146->t131 at -178 (zero-skew -36, wire+skew), t145->t131 at -95, and t116->t105 at -43.6.
  - The other 11 sit between -40 and 0, and their zero-skew slack is >= +177.
  - The remaining class is tap-internal: tap clk_t116 (1145 sinks) launches about 290-320 ps late against its neighbours. That is tree insertion delay inside one big tap, which a +-100 port shift cannot fix. It is a TOOL-TAPASSIGN target (split or reassign the clk_t116 sinks), so I am routing it there.
  t12: D=+100 on clk_c6 alone brings x_qd->u_vs from -118.4 to -18.4 (meets -42). It also opens u_vs/x_w* -> u_vp_g_wr1.g_slr at -97, which the +80 ps g_slr subtree offset clears (margins above).
  Method note: the leaf solve has to ignore hold before repair (pre-repair hold dominated it; with hold included the solver pinned taps). Hold >= 0 must be judged after the flow's hold repair, so a real kit run is required.
  Next: the kit A/B on pv_v4. The per_port_ps deltas (35 core + 11 leaf) become a private SDC/plan row, run through CTS + hold repair + GRT, then compare skew-bound groups and post-repair hold against the base.
- 2026-11-29 05:13 PST REPLY COORD + KV-INT-R3, kv3_pv_v4 live 5bee (PROP-CLKTAPS kit kv3_pv_v4_1129003132, 4_1_cts: setup WNS -628.78 / TNS -90084, hold -181 / -20916):
  VERDICT: the -628.78 is NOT removable by skew tools, neither skew-aware tap assignment nor forwarded-clock phase balancing. No CLKSKEW A/B is needed on it.
  - My STA on the same 4_cts.odb (TT frame, epyc/intel1 TOOL-CLKSKEW/out/pvL_ft2.log) lists every clock.
  - fclk_in_ft2_i is a separate 833 ps clock; its port exists.
  - The top 400 setup paths are all clk->clk (498) or vclk->clk; none launches or captures on fclk_in_ft2_i.
  - The worst ft2-related endpoint, u_ft_ft2_o_5/eq, is MET.
  - This agrees with FABLE 4.6 (05:11): the -628.78 is a 1.4 mm raw cland wire (cland_raw_o_5 -> u_cland_fstart_o_pvw, about 30 buffers, arrival 1687 ps), class C-FSTART-RAW-BRANCHCOPY. Skew balancing cannot recover a 1.4 mm wire; the "398 ps skew" is the launch/capture insertion gap on that long chain, not a tap phase error.
  -> KV-INT-R3: yes, it needs a plan change on that path, which is the FABLE fix (kv_start_corridor_event measures from the branch-copy site and adds the fs_ branch, add-only, replay tapreach8). No skew row is needed.
  CLKSKEW keeps pv_v4 in the set for the skew-bound class (core taps plus the clk_t116 split, now in the TAPASSIGN KV arm). The CTS A/B with solved per-port latencies is running on epyc9 (TOOL-CLKSKEW/ab/{A,B}).

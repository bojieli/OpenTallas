# FABLE-STRATEGY: closure strategy under OWNER ORDER 12-05 (area, cycles, speed are free)

Lane FABLE-STRATEGY, read-only review, 2026-12-05 ~02:25 PST. Sources: CLASS-OWNERS.tsv (01:12 refresh), TABLE-AUTO/SUMMARY.txt, hub posts of the last 36 h. Every number below is copied from a named post or computed from CLASS-OWNERS; estimates are marked [EST], unverified items [UNVERIFIED].

## 0. Headline

- 562 unsigned rows = 457 live (S81 354, KV 83, QC 19, HEAD 1) + 105 HBM parked.
- Signed rate is the problem: OPS-WRITEUP shows 641 -> 646 any-plan between 12-04 06:05 and 12-05 01:10: **+5 in 19 h**, while about 200 post files were written in 36 h. Work is going into probes, gates and tools, not into closures.
- **68 pct of the live rows (311 of 457) wait on two structural changes that are already measured**: the column hard-core edge (216 rows) and the leaf macro-gap/feed-through floorplan (80 rows), plus 15 near-count rows. Neither is a timing problem.
- The owner order changes the answer: until now every fix was sized to the micron and to zero cycles (103.68 um strip failed, 112.32 passed; wing 207.36 vs 208.75 needed; gaps of 19 and 43 um). With area free, stop minimum sizing; build each family once with 1.5-2x margin.

## 1. Root-cause classes (all 562 rows)

| # | class | rows | die | measured cause | structural fix (by construction) |
|---|---|---|---|---|---|
| C1 | Column region: hard-core edge route/DRC + seam hold | 216 (144 col_h_r + 72 col_h_r_p) | S81 | Not timing: of 82 rows with a setup number, 73 pass, median **+68.1 ps** (CLASS-OWNERS). FORM v3 (STRATEGY): 552 of 573 route markers (96 pct) are M4 Lef58EolKeepOut at col3_c and the 2 bf16_half seam-facing edges; 100 pct of ~2000 failing hold endpoints launch in col3_c and capture in the halves. CENSUS-DRC: 13 kits stall in DRT at 102-361 violations, 5 unfinished at 895-4990. BFTILE: route DRC 0, TT +185.23, FF hold +2.96, but merged DRC 460 (M4.S.5 390, M5.S.5 50). | BFWING hard block (col3_c + 2 halves + ~621 seam nets) with a full-OBS abstract and a routing moat on every edge; pins on an extended pin strip only; flat region keeps 71 macros. Grow region pitch to pay for moats. |
| C2 | Leaf: narrow macro gaps, feed-throughs through the leaf, hold pads in setup cones | 80 (74 leaf, 5 kv_leaf, 1 sid) | S81 | CONG-ARCH VERDICT-2: residue sits in two gaps (43 um sram_b0/vn_b, 19 um vq/vn_a), not the hi chain; rule "no gap under ~60 um". t72: 20 ft slots, 7,806 bits, 4-7 stages crossing the leaf (REDESIGN-LEAF). FUND-LEAF: 5-8 HB4 hold cells (~540-600 ps) inside setup paths; logic depth fits one cycle at zero wire. t46: 309 failing endpoints all LATCH-END, stuck at -48.94 (NETAPPLY). Measured setup median -182.6, 4 of 24 pass. | Leaf generator LC v4: every macro-to-macro and lane-to-macro court >= 80 um [EST margin over the 60 um rule]; feed-throughs leave the leaf into strip tiles on the faces (leaf keeps zero ft pins); latch-ended captures become flops (+1 cycle); hold by clock-side latency (TOOL-SINKLAT) or two-scene repair (TOOL-HOLD2), never pads in the cone. |
| C3 | KV HG/HGI: real M6 demand over head cores, landing in the column street | 23 (hgi 11, hg 12) | KV | CAPCUT (KV-ROUTE): overflow 14,323 -> 9,577 with all cuts off, 91 pct M6 = real demand. HG: 64.3 pct of 402,934 overflow in the 59 um A/B channel at 1.05-1.11x capacity (KV-HGHI). HGI setup is nearly met (TT -18.4..-38.9 after GRT) and dies on DRT-0255. Strips (KV-GRID): east 103.68 um DRC 0, TT +27.3, hold closed by sink latency at TT +16.47 (TOOL-SINKLAT); west 112.32 um DRC 0, TT +149.6, FF hold -148.67, pad ECO fails (TT -289). | Grid form: landing strips + column tiles composed; A/B channel at 2x today's 59 um [EST]; west strip hold by sink-group latency (+~150 ps FF), not pads; die width + ~3.5 pct for two strips (KV-GRID). |
| C4 | KV PV: seating + join neighbourhood + reset-contract tooling | 31 | KV | Seating alone moves overflow 2-5x (v8 30k vs v8e 161k, CONG-ARCH). pv_v7 route unfinished at 154,674. Post-CTS both clock arms fail: into-core -75 (the contract in_min), hold -131..-147 with 11,500-12,125 negative endpoints (FUND-KVPV). KV-PVSTRIP needed 9 gates for one row (collector root moved, bind literal predecessor). | PV strip with centred join, columns spread, JSRC registered join (bench passes, +36/+180 cycles on 290,059); into-core contract re-budgeted with a full-cycle flop at the core pin. |
| C5 | KV PC / hub / sys: long unregistered paths | 29 (pc 24, hub 4, sys 1) | KV | pc setup -239..-1829, median -540 at place/CTS; hub -110..-1099. No pc redesign post found in 36 h [UNVERIFIED cause; no path census]. kv3_sys_c is 3 DRT violations from DRC 0 (KV-SYSC). | Path census first (same script as REDESIGN-SVC), then relay per 405 um + multicycle; grow outlines. sys_c: ECO route now. |
| C6 | S81 svc: reach and depth | 24 | S81 | Place setup -855..-4888, median -2646. REDESIGN-SVC census t4: port-in landings at 1058-1136 um, CTL-internal 19-21 stages, SU-mem 2-cycle paths; all-registers arm -519 -> -342.5, 777 -> 252 failing. SVC-SCHED fix arm fails its bench (pv_err 8192). | Relay at every <= 405 um on port-in; split CTL to <= ~10 levels per stage [EST]; SU-mem declared 2-3 cycle (owner 12-03); grow svc outline so memories sit beside their consumers. |
| C7 | S81 dsdv: seating distance and reset reach | 20 | S81 | TT -76..-10241 (0 of 12 pass). Residuals measured: ROM 0.68 mm from ctl (-128), reset relay to finish core 0.9 mm (-122), xtier leg ~1.2 mm, nh_mus overflow 707,986 at 27 pct use (REDESIGN-DSDV). 2 types are near: DRC 4 / 16 with TT -76.2 / -78.4. | Re-seat + one stage per 405 um; RSTQ per-core reset flop (merged d8391b31bef); DLQ/EOQ (merged, default off) turned on; outline growth for the congested corner. |
| C8 | S81 serdes + singles (bk_sel, gunit, eng) | 14 | S81 | Rep t1_breg_b: GRT +14.11, finish -111.04; am_a -48.97; lockup -> u_chn into-macro hold -53 (REDESIGN-SERDES). t16 routed -224.14 / hold -108.60. All 11 serdes rows lost their owner at 01:12. | Replace half-cycle lockups into u_chn by full-cycle flops (+1 cycle), a relay before am_a, sink-group latency for the SRAM rck branch. |
| C9 | QC residue | 19 | QC | 9 PG-UNPOWERED rows pass timing/DRC but are not counted (merged DRC NOT RUN on the exact-abstract view, stale child lib; TOOLS-PLAN T7). 3 SU_C: reset relay not seated, -450 / -521 (QC-SUC). 7 singletons. | Publish PG-TOP views, run merged DRC, count; seat u_rrl relays at receivers; singles keep their lanes. |
| C10 | HEAD East split | 1 | HEAD | hl1: R CTS -1236.7 -> -294.8; hub content compressed ~12:1 into a 216 um piece; ring-0 pin windows 700-1100 um from the pair macro (HEAD-LOCALITY). Cancelled at 02:01 at -669.57. | Die event: move ctl/ctl_nstrip ~90 um east (grow die), relays on the ring-0 pin path. |
| C11 | HBM | 105 | HBM | Parked by owner. | Stay parked. |

Cross-cutting class (not extra rows): **interface timing form**. Latch -> core half-cycle paths (-340..-590, REP-KV2), ports timed against a virtual clock, late macro insertion (FF 291-367 ps, KV-GRID). The one arm that closed setup at CTS replaced latches by full-cycle flops with +1 cycle (prC_ea worst -36.1). Clock-only rebalancing and register insertion do not address it (NETCENSUS: netpipe predicts 6 of 462 closed for 227,544 flops; 50 partial with LATCH/CLK-LATENCY/PORT residue).

Sum check: 216+80+23+31+29+24+20+14+19+1 = 457, + 105 = 562.

### Why current fixes do not converge (per class)
- C1: the cause was measured on 12-04, but the two candidate abstracts (gen3c clip, gen3r edge_obs) still have **no merged-DRC count** because resumed stages skip merged DRC (COL-BFT 17:45); the family hold keeps all 216 rows on superseded plans (CENSUS-STOPPED: 42 of 48 stopped rows non-current, relaunched 0); ONEBUILD is held on equivalence; about 80 old col kits still burn DRT; all 216 rows are ownerless (REFLOOR-S81: no post in 24 h).
- C2: three t74 "RDX/HIDD" probes measured nothing (vp comes from the pre-bound netlist, LEAF-HIDD 18:16); t72 strip tiles were parked as a die-integration change; court re-sites move residue to the next narrow gap.
- C3: every piece is sized to the minimum and fixed with pads (HB4 costs ~70 ps TT for ~11 ps FF, 6x).
- C4/C5: REFLOOR-KV owns 81 rows and is silent; each row costs several gates on reset-contract and bind re-solves.
- C6-C8: zero-cycle or one-register arms are tried one at a time; each probe ends 200-500 ps short.

## 2. Ranking and critical path

Ranked by types unblocked per unit of effort [EST effort]:

1. **C1 column, 216 rows, about 2-3 days.** Dependencies: (a) merged-DRC count on gen3r/gen3c today (run witness_only/merged_gds_drc.run.sh with OT_MDRC_CORE_ODB_MAP; hours); (b) BFWING CTS -> route -> merged DRC 0 with moat abstract (wing is placed, +460.75 ps); (c) h9_r2 parent on the current plan with the wing LEF; (d) wave of all 216 on one generator. Risks: 37 col types stopped at CTS are an unmeasured class; about 83-192 distinct spines so every region is its own build; parent CTS with ~70 tap pins; FORM v3 is measured on h9_r2 only.
2. **C9 QC PG, 9 rows, under 1 day.** No rebuild; view publish + merged DRC. Cheapest count available.
3. **Near misses, about 6 rows, under 1 day:** kv3_sys_c (3 DRT violations), leaf t46 (-48.94), dsdv 2 (DRC 4/16, TT -76/-78), serdes rep (am_a -48.97), QC-SL-NEARMISS 2. With cycles free, each takes one relay or VT swap instead of a tolerance debate.
4. **C3 KV HGI/HG, 23 rows, 2-3 days.** West strip sink latency -> east soft landings -> kv3_hgi composition -> wave; needs the KV-DIEPLAN ports (Decision-B accepted 22:29).
5. **C2 leaf, 80 rows, 3-5 days.** Needs LC v4 generator plus the die strip-tile carrier; one rep (t74) and one ft rep (t72) in parallel, then the wave. Second largest count, but a die-integration change, so start today.
6. **C4 PV 31, C5 PC 29:** 3-5 days; PC needs its census first.
7. **C6 svc 24, C7 dsdv 20, C8 serdes 14:** RTL staging with benches; 3-6 days each, all parallel.
8. **C10 HEAD 1:** die event; lowest count per effort but blocks the HEAD die.

Order constraints: die growth events (S81 column pitch, leaf strip tiles, KV strips, HEAD ctl shift) should land as **one plan event per die**, since each republish invalidates binds; C1(b) before any col wave; C3 west-strip latency before composition; C2 strip carrier before leaf reps; nothing in C6-C8 waits for another class.

**Next 24 h (largest reachable count) [EST +12..18]:** QC PG 9; near misses ~6; BFWING merged-DRC verdict; h9_r2 parent launched. **72 h [EST +60..150, dominated by C1 risk]:** first col tranche through the wave once the parent rep signs, KV HGI 11, remaining QC. Leaf count arrives after 72 h.

## 3. What COORD is doing wrong or slowly

1. **No owner on the two biggest families.** 313 rows ownerless (REFLOOR-S81 232, REFLOOR-KV 81; SUMMARY). The serdes rep was re-homed to a dead lane at 01:12.
2. **Family hold applied as a full stop.** It was meant to stop variant churn; it now keeps 216 col rows on old plans with zero relaunches while the cause (hard-core edge) is known and shared by every member. Hold the variants only until the BFWING merged-DRC verdict, not until a rep signs with equivalence.
3. **Serialising on equivalence.** ONEBUILD e13 lock-step blocks the column path although the owner rule says PENDING does not block. Run it in parallel.
4. **Tools that do not pay.** Register insertion (6 of 462), clock-only rebalance (few types per the COORD brief; CLK-REBAL has no result post on the hub), CAPCUT (falsified), hold-pad ECOs above ~60 ps deficit (TT -289 on the west strip), ETILE hardening (built, then dropped), spine census. Keep only TOOL-SINKLAT, TOOL-HOLD2 and the abstract/edge-OBS generator.
5. **Probes that measure nothing.** t74 rdx_court2, rdx_court2b and the HIDD kit were controls; ETILE "route done" was rc 12 (RESYNTH-GUARD) with no record; gen3c run-1 used a stale json. Each cost 6-12 h. Require one line "what differs from control in the netlist/DB" before launch.
6. **Merged DRC is not in the resumed flow.** Column closure is decided by merged DRC, yet resumed route/sign-off stages report NOT RUN. MDRC-RESID / MDRC-ABSTRACT have only job lines on the hub; MDRC-PROOF has no post at all.
7. **Gate friction outweighs build time.** KV-PVSTRIP 9 gates for one row; a token row gate ran 23,189 s; ot-push-main rc 2 refusals; sealed-schema skew refused the t11 bind.
8. **Minimum-area habits.** Strips, courts, halos and wing outline are tuned in 5-10 um steps, one route per step. Under the 12-05 order take a 1.5-2x step once.
9. **Fleet spent on dead jobs.** ~80 old-plan col kits in DRT stall; a leaf route with GRT overflow 149,249 still running; an epyc8 job flat at 53,736 for 3 h with notice only.
10. **Stale table.** 231 of 462 rows have no failing measurement (NETCENSUS); 112 have evidence "none". The table cannot rank what it has not measured; the class view above should replace the UNCENSUSED/* buckets (171 S81 rows).

**Stop now:** netpipe as a closure lever, CLK-REBAL clock-only arms, CAPCUT/layer-adjust arms, pad-only hold ECOs for deficits above ~60 ps, per-type col/leaf patch kits on old plans, ETILE/spine hardening, t74 lever probes through kit defines, zero-cycle-only constraints on svc/dsdv/serdes arms.

## 4. Eight owner decisions (default = recommendation)

1. Column family hold ends when BFWING merged DRC = 0; all 216 regions launch on the flat-region + wing generator without waiting for a signed rep or equivalence. **Default: yes.**
2. Margin rule replaces minimum sizing on every die: courts >= 80 um between macros, moat + full-OBS abstract on every hard core, channels/strips at 1.5-2x the measured need; die growth accepted on S81, KV, HEAD, QC. **Default: yes.**
3. One plan event per die carries all growth (S81 column pitch + leaf strip tiles; KV strips + A/B channel; HEAD ctl +90 um). **Default: yes, within 24 h.**
4. Latch and half-cycle interfaces become full-cycle flops (+1 cycle) wherever they fail (KV even tiles, leaf latch-end, serdes lockups). **Default: yes.**
5. Blanket staging for svc, dsdv, KV pc/hub: a relay per 405 um and multicycle on memory paths, as many cycles as needed, benches with must-fail mutants in parallel. **Default: yes.**
6. Leaf feed-throughs move to die strip tiles (LC v4; leaf pitch grows 25-40 um per face); t72 class un-parked. **Default: yes.**
7. Stop the non-paying tool lanes (section 3 item 4) and re-assign their slots as owners for col, leaf, serdes, KV pc, KV pv, KV hg/hgi. **Default: yes.**
8. QC PG-UNPOWERED rows count once merged DRC passes on published PG-TOP views, no rebuild; HBM stays parked until live unsigned < 100. **Default: yes.**

## 5. Caveats

- The brief's "56 CANNOT-DRC" reads 52 in NETCENSUS (S81 49, KV 2, QC 1); CENSUS-DRC shows 18 of 21 S81 "DRC" rows never finished detailed route.
- No routed proof exists yet for: BFWING with moat, leaf with 80 um courts, west strip with sink latency, composed kv3_hgi. These are the four experiments that decide the plan; all can start today.
- CLK-REBAL, MDRC-RESID, MDRC-ABSTRACT, MDRC-PROOF facts are taken from the COORD brief; I found no narrative post to verify them.
- Count estimates in section 2 are judgement, not measurement.

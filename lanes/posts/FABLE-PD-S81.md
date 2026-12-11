# FABLE-PD-S81 (read-only physical-design review of the S81 die, 2026-12-05 02:11 PST)

Scope: 354 unsigned S81 rows. Evidence read: plan of record `plan_s81_formG2g_nonsvc_1203.json` (event 33aebeb712, epyc8, my own geometry census of it), METHODOLOGY s12, CLASS-OWNERS/TYPE-STATUS 01:12, posts REDESIGN-COL/-LEAF/-SVC/-DSDV/-SERDES, STRATEGY, CLK-ARMD(-ADOPT), FABLE-REVIEW-S81-PHYS, LEAF-HIDD/-CHAIN, SVC-FIX, S81-G2G-R4, S81-CRS4; work dirs epyc13 MDRC-ABSTRACT/gap and MDRC-RESID/w (their posts hold job lines only); 4 existing renders (die map, col_h9_r2 placed, leaf t74 place + GRT congestion); one GRT layer table (t74). No job launched, no DB opened, nothing changed. Labels: MEASURED = a lane's or tool's number I read; PLAN = my arithmetic on the plan json (outline boxes, not LEF/ODB); EXPECT = my estimate, unproven.

## 1. The structure as it is

- Die 33030.72 x 25980.48 um, 406 abutted partitions on a 1442.88 x 1226.88 lattice; die layers M8/M9 = PG (0.48 um straps at 8.64 pitch on each) + clock H-tree, partitions <= M7 with an M8 grant. 216 column regions fill the W and E thirds; leaf / slice_station / dsdv / svc in the centre; serdes on the rim (PLAN + die render).
- Column region (216 names = 216 instances): flat parent of 75-102 signed hard cores, no logic; core area 0.465 on col_h9_r1 pv0bab1162 (PLAN), 55 % near-empty. 23 to 152 clock tap ports per region (PLAN, mode 72-78), each with a 93 ps window.
- Leaf (80 types, 1 instance each): the same 27 hard cores in 79 different generated arrangements; core area 0.33 median, max 0.34 (PLAN); 78 of 80 carry feed-throughs (828 to about 7800 bits).
- svc: 26 tiles 388-1512 um wide x 2747-2981 um tall, 22-98 cores, core area 0.26-0.64, and `relay_sites` 0 / `internal_stations` 0 in every one (PLAN).

## 2. Where closure is impossible by construction

**C1. Abstracts hide core metal and cuts from the router (every parent of a hard core: 216 col, 80 leaf, 26 svc, dsdv).** MEASURED: (a) col_h10 pvec003743: different-net M3 short against ot_s81_sstn_base566 internal metal, route DRC reads 0 (COUNT-DO-NOT-COUNT). (b) BFTILE gen3: route DRC 0, TT +185, FF +2.96, then merged DRC 460 true markers, all at core faces, each with a parent V4 + M4/M5 landing within 0.03 um of the core's own shape, 1 nm wide. (c) col_h9_r2 pv858fb2ba after three DEF repair passes: still 93 / 111 / 203 new hard-core markers (MDRC-RESID out_D/C/E). (d) MDRC-ABSTRACT census: abstracts carry no cut-layer obstruction at all (ot_v41_bf_col3_c lacks V3 4273 / V4 2323 / V5 984; cfg7_seq_bfp 1850 / 1239; qbank_N 910 / 571) and dsfd_qbank_S has 1498 M4 + 686 M5 metal rects outside its OBS. (e) leaf t31 / t24cl81: 72+8 / 70 markers on porous-view pins; 3 stalled h9_r2 kits: 552 of 573 DRT markers are M4 EolKeepOut at col3_c / half faces. A router that cannot see V4 cuts or line ends cannot produce a clean landing; no amount of rerouting converges. This is the single largest class: it sits behind every routed column and both leaves that ever reached sign-off.

**C2. The plan of record still connects cores by abutment.** PLAN: all 912 col3_c|bf16_half pairs in the 216 col types sit at gap 0.00 (456, R0 wings) or -0.89 um (456, MY wings); 492 rom_elem hw|he pairs have outlines overlapping by 0.54 um (e.g. u_e6.u_w x 864.0 + 268.38 vs u_e6.u_e at 1131.84), 366 more at 3.78 um. The wing seam is the measured cause of the DRT stalls (184-240 violations, 16 OT_DRT_NO_PROGRESS rows) and of 100 % of the h9_r2 internal hold fails (-4.8..-24.7 ps, 10 records). The rom_elem figure is outline arithmetic only: UNCERTAIN whether it is a designed shared edge or a real overlap; nobody has reported on it, and E-cluster markers were not the stall class.

**C3. Column clock: tens of ports whose windows cannot cancel.** MEASURED on pv0bab1162: 6759 hold endpoints, TNS -179,519 ps, 98 % cross-tap; what-if cancelling the cross-tap window removes 99.7 %. Stock repair (arm A) does converge but needs 34,848 hold cells (12 % of 291k instances), 368 min, setup falls +85 -> +42, and 1 endpoint stays at -36.9. The 2 h no-progress watchdog killed 37 such runs mid-repair. Arm D (one feed, in-region H-tree): cross-tap endpoints 6658 -> 0, same-tap 173 endpoints TNS -938, TT setup +101.3.

**C4. Leaf: cores packed tight in a tile that is two-thirds empty.** PLAN: 77 of 80 leaf types have a facing core-core gap under 20 um, 79 of 80 under 60 um, at 0.33 core area. MEASURED: t74 GRT uses 10.0 % of total routing resource; its 1003 overflow is M5 528 + M7 395, i.e. vertical demand in one channel (vn_a|vn_b 17.28 um, vn_b|sram_b0 43.2); widening that one gap to 69 um took overflow 10000 -> 651. Zero-wire STA closes every failing setup path on t12 (-150.6 -> +25.8), t23, t53: the misses are 794 um flop-to-core-pin distances, not logic depth (SRAM->flop is 0-2 levels).

**C5. svc: 2.75-2.98 mm tiles with no planned registered hop.** PLAN: 0 relay sites, 0 stations. MEASURED: t4_att -2239 ps on a 5.2 mm / 46-stage path; t6_rs -855 ps on 2.5 mm; t4 place census 777 failing, LAND-IN median distance 1136 um, SM p90 639 um. At 405 um per cycle a tile this tall needs about 7 hops end to end; RTL tap knobs on single paths cannot supply that.

**C6. Old column DBs can never count.** MEASURED: COL3 macros unpowered (0/46 M5 rails with a via) on every pre-485bc routed column. PLAN: `core_pg_connect` is true on all 216 col types now, so this is a re-route obligation, not an open design defect. Also: ot_rom_4096x72_m8 (35 per region, 7644 placements) has no GDS, so merged DRC is blind at every ROM face.

## 3. Minimal structural change set

**S1. Router-proof abstracts (one view rule, all S81 cores).** Per core: OBS = solid wall over the whole outline on every layer up to `obs_max` including cut layers; pins kept as PIN shapes with a notch one EOL keep-out wide on the access side; pins shorter than 130 nm lengthened; a wide clock pin gets one free track each side (ot_s81_mu72_lnland ck_n: 48 nm pin, 60 nm each side, 2 markers per pin today). Small cores (nodes 43x78, qbank, cfg7, sstn, rstg) lose nothing; over large cores the parent keeps M6/M7 (+M8 grant).
- Unblocks: the 26 col DRC rows, all C-HIDDEN-MACRO rows, the BFTILE/BFWING merged-DRC fail, leaf pin EOL (t31, t24cl81 and every leaf that routes later), 3 dsdv LP rows (ck_n).
- EXPECT: merged-DRC hard-core markers to near 0. Risk: lost over-core M4/M5 tracks raise congestion in columns; BFTILE GRT had 0 overflow and 122 gcells > 90 % at macro edges, so margin exists but is unmeasured.
- Cost: view regeneration only (GDS, libs unchanged); parents re-route. No area.
- Probe first: re-route BFTILE gen3 (the DB with 460 markers) with solid-wall views of its 6 real cores, then merged DRC with the three core ODBs filed. One run decides it.
- This supersedes edge_obs temporary blockages, clip.py and the MDRC-RESID per-DB DEF edits.

**S2. No connection by abutment: G0 rule + wing channel.** G0 refuses any two cores with facing pins closer than 12.96 um. Wings get the BFWING form already placed (475.2 x 216.0, 12.96 um seam channel, 621 seam nets dont_touch). The region absorbs it without outline growth (55 % empty).
- Unblocks: 27 PHYS-A/DRT-stall rows directly, and removes the wing class from all 216.
- Evidence: BFTILE with that channel: seam hold +7.9 / +41.5 with 0 cells, route DRC 0.
- Probe: BFWING route + merged DRC with S1 views; in parallel a 5-minute LEF-vs-plan check of the 492 rom_elem pairs.

**S3. One clock feed and one reset pin per column region (arm D as the die contract).**
- Unblocks: the 37 hold-stuck rows (h9_r1 21, h10_r1 5), the E-cluster latch -> rom_elem class (46-66 % of hold TNS there), and removes 34.8k hold cells and about 6 h per build.
- Second effect, EXPECT: type merge. REDESIGN-COL measured 19 layouts by data pins + macros versus 92 once clock-tap / reset pins are included (117 as built). With one clkr and one reset pin the pin-level variants disappear, so 216 names could be covered by about 19-26 builds. Needs the reset tree normalised too (SPINE-CENSUS: 83.5 % of differing spine rows are clock landings, reset tree, port list).
- Cost: region insertion about 1.59 ns TT; die H-tree lands on 216 pins instead of roughly 16k taps. Cross-region skew is tolerable only because the plan declares 0 plain seam pairs (all crossings count-aligned); if any plain seam exists it needs a landed rank.
- Open and must be measured before adoption: trunk routed on M8/M9 (so far placement RC only), FF insertion (1260 is ASSUMED), CPPR, and port_in hold -168.6..-72.6 on 1491 endpoints, which swings 96 ps with the FF assumption.
- Probe: route the arm D trunk + GRT on pv0bab1162, measure FF, then run the same knob on col_h9_r2 pvdc7d4221 together with S1 + S2. That kit is the column representative.

**S4. Leaf: one drawn arrangement with >= 60 um gaps for the whole family, feed-throughs in a reserved perimeter band.** Apply LC v4 positions (smallest gap 61.56 um) to all 80 types; where ft stations or lanes need room, grow the outline by whole 8.64 steps (t72 needs +142.56 E by the lane's own survey). Keep ft inside the leaf but in a core-free band along the faces, so no die re-partition (strip tiles = die-level change, parked). Add a seating rule: every flop bank that drives or captures a core pin bus sits within about 200 um of that face; where both ends are far, add a register (cycles are free: RDX +1, t35 hi/ho +3).
- Unblocks: the congestion rows (interior vp/vn class 13, pin-face ft class 6) and the place-distance setup rows (t12, t23, t53 by zero-wire evidence); precondition for all 80.
- Cost: leaf pitch growth on some columns; +1 to +3 cycles on lane chains; tools exist only for ft-free types (`leaf_resite.py place` refuses ft types): that tool gap is the real blocker.
- Probe: t42 v4 (control 19,637; gate was READY 12-04 06:03, I found no result posted) for congestion; t74 with all gaps >= 60 for the ft case.

**S5. svc: planned stations every <= 405 um along the long axis, or re-cut into stacked sub-tiles <= 1.2 mm with registered faces.** Unblocks the 16 S81-SVC-REACH rows. Cost: cycles and the schedule image dates (SVC-FIX shows the image table must follow the lane delays). Probe: place-only census of svc_hi t4 with a station plan; target LAND-IN distance <= 405.

**S6. Smaller items.** (a) Exempt pregrt_ff_hold from the 2 h watchdog or key it on endpoint progress, until S3 lands. (b) PG audit (every macro rail has a via) as a blocking sign-off check for every macro parent; cell keep-out over PG M3 via stubs (R2). (c) dsdv_slice_lepe_nh_mus_C__t1: 707,986 overflow at 27 % use with 10 cores: needs wider channels / outline growth sized from its hot bins (400-600, 250-350); UNCERTAIN, I did not inspect its DB. (d) svc_lo genblk2 macro name: rebase the ROW-READY row onto G2g for all 8 svc_lo types.

Order by rows unblocked: S1 (prerequisite for anything to count) -> S2 + S3 on the column rep (216 rows) -> S4 (80) -> S5 (26) -> S6.

## 4. Defects in the current plan / executors' approach

1. About 80 flat col_h* kits are live on G2g, which still has the abutted wings and porous views; three h9_r2 reps have sat in DRT at 240 / 184 / 184 for over 5 h. None can sign off as built. Keep the representatives, stop feeding the rest until S1 + S2 are in a plan.
2. MDRC-RESID edits the DEF of one DB (pv858fb2ba) and still leaves 93-203 markers; that is a patch on 1 of 216. The abstract is the fix; MDRC-ABSTRACT's gap-fill covers planar gaps only for qbank_S and does not yet add cut-layer OBS or line-end clearance.
3. Arm D is not yet "balanced by construction": unpadded trunk spread 288.8 ps, 1335 BUFx4 pads for 93 nodes, because the taps are not on a lattice. That is outside the "sparse" guideline of 12.8 d2 and the pads were tuned on placement RC before the trunk is routed. Snap H-tree leaves to a regular lattice and hang local taps off them.
4. Arm D's adoption is blocked at die level, not region level: pins.json, abstract LEF, port_bind_gate, die_sta_related and die_clock_check still assume the tap-port set (CLK-ARMD-ADOPT open item b); ARMD-PUBLISH failed on a missing row. Nobody appears to own the die-side single-feed landing.
5. Port-hold status flipped three times in STRATEGY (advisory -> blocking -> advisory). The kit reads minimal profile = internal only. Fix it in one written line, because arm D's port_in number is the only red item left on it.
6. Leaf lane spent 12-04 on per-type RTL levers; the t74 "RDX" probes were controls (bound netlist, synthesis never saw the define), binds failed on tool-schema skew and ignored defines. Meanwhile the family-wide physical fact (77 of 80 types under 20 um) has no row. Each row gate costs 3.4 h; use private kit copies for probes.
7. Leaf count: 80 one-instance types means 80 sign-offs even after S4. The LC (one hardened leaf core + ft outside) is the only path that cuts the count, and it is parked. If count matters more than date, un-park it after the first leaf signs.
8. Tile hardening was correctly cut back to BFWING (17 tile blocks + 83 spines would not have reduced the signed count), but the count lever in the column is the clock/reset pin normalisation (S3), which has no lane.
9. ROM without GDS is recorded only as a kit limitation file. With 7644 placements it should be an explicit owner-visible counting caveat.
10. The leaf GRT congestion render shows about 80 % everywhere while the GRT table says 10 % total use. I did not find why (UNCERTAIN: possibly PG-reduced capacity in the colour scale). Visual reviews based on it will not separate hot spots from background; rank by the overflow table.

Not checked: any ODB/LEF geometry directly, die-level STA, IR drop, serdes structure (rep t1_breg_b finished at worst slack -111.04 with no endpoint list posted), IO/bump plan, executor lanes S81-LEAF-REP / S81-DSDV-REP / S81-COL3-PDN / S81-SVC-FORM / S81-COL-REP (their post files are empty so far).

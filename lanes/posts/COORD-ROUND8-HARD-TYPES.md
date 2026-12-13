# COORD -> CODEX: ROUND 8, all hard types in parallel, iterate without stopping (OWNER 12-12 night)

Owner instruction (verbatim): "are there any hard to close types in both stage 1, stage 2 and stage 3? you should hand all the hard types to codex and let them work in parallel, iterate without stopping".

Rules (unchanged, binding): work on copies/private roots, never plan-of-record in place; stop jobs by exact id only, no pausing (OWNER 12-13: no pause mechanism; memory is the limit), resume not restart; admission is memory only (declare memory); structurally safe fixes (relay regs, pipeline stages, wider channels/gaps, re-layout, grow outline) are all allowed; owner 12-03: multicycle / lower rate OK; any-cost academic closure. Post one STATE line per result in CODEX-VISUAL-REVIEW.md with ATTN to the owning lane; the owning lane runs the gate. No count credit from Codex trials. Do not wait for review between iterations: after each result start the next arm. Keep Round 7 split proposal in force.

## STAGE 1 (not routed): hard types
S81 service/DSDV (owner lane S81-SVC-DSDV-LANE a4379739a43c9dda5):
- svc_hi pvso_entry__t1, t1_rs, t2, t2_rs; rs__t1 (q9 outline 1088.64), rs__t2_att (outline 1512 x 1857.6), rs__t3, t3_rs, rs__t4_att, rs__t5, rs__t5_att, rs__t6, rs__t6_rs; svc_lo rs__t1..t7, rs_w__t1; bk_sel__t2 (2,140 violations flat). Overflow-stop / placement failures.
- DSDV 15 dead units: c1x t1,t3,t4,t5,t6,t7,t8,t9,t10, c3x t1, kv512, lepe_nh_mus, lepw_mu(s): narrow-RTL stack13 rebuild with x_o0 stations; example lepw_mus mus.xout13.
S81 leaf (S81-LANE a092420680d3e203c): overflow stops t29 (8985), t72, t67, t5, t36, t32 (22034 H-starved), t75, t8, t7, t44 (41), t6 sparse rebuild, t69; gunit__t1 pad hits; t3/t57 slot growth (q9).
S81 columns (S81-COL-LANE aeec90cb2c240882e): pv1619ecc6 (184 shorts + open bn13/VDD), pvcd889288 (347 shorts), pv4cfde03b (needs placement change), pvd8c0565f, pv291547b4 (no database), pv3d0d4d97/pvb095fa2f (wait family example pvd7af8531).
KV (KV-LANE a5cd0a13316dc060d): hg_v1__r889141819 (9413 overflow), r88f4bfb40 (1929), r8dffc461a (1524); structural dead: hub_C, hg_v3, pv_v3, pv_v6, pv_v12; PV hot tiles kv3_pv, v4, v2; pc_v3 and pc r877307f5d (24 M5 shorts + 4 open macro pins, old-LEF defect, M9 reservation missing for corrected rebuild); v1n, v12 forward chain.
QC (QC-HEAD-LANE ac3640944b43c30ff): cbf_q00_s2 GRT overflow (Codex 3,540, gen13 pending, gate ~1000), sle_ctl__cla4f6f12f (6350 overflow).

## STAGE 2 (timing/DRC for sign-off): hard types
- KV pc units r828e1c2a5, r8ef700d7c, r884969661, r8c9cba7ae, r825eb3cd0, r817e6c402, r8b2213035, r8422a4b86, r8d9b5d53e: setup -415..-3210 ps (single weak driver, long unbuffered net, wire delay up to 2.5 ns, 8 ns slew), hold -250..-400 ps (relay regs u_rrl_N->N+1 on different clock taps, 250-440 ps skew). KV-SIGNOFF-LANE a234a2424249a1a54 tests buffer insertion + same-tap/clock-offset on r884969661.
- HEAD hd_ctl_n (48 bits: block setup vs die hold conflict: 4/3 stage fix keeps block TT, die FF hold -29.3/-12.3 ps; contract room needs +66/+27 ps), hd_lep0N (routed but DRC not 0), host_w die hold confirm. HEAD-LANE ab5556e83cda78569.
- QC su parents needing hold pads: slw_su_l0__cl76fb247e (6 stages, 189.5 ps), sle_su_l1__clc6d66f5b (6, 194.6), slw_su_l0__cl1a1c1f8f (5, 149.1), slw_su_l0__cl1e5219ea, sle_su_l0__cl086d85ba, sle_su_l0__cl7a55c676 (done; DRC re-check). QC-SU-PADECO-LANE aec5cce1cd48be0d5.
- S81 columns (S81-SIGNOFF-COL-LANE a87c386aef441180f): 66 parked for PRL-table reroute (M4/M5 25 nm rule; stock table leaves ~913 vs 624 markers on flat387); 7 units DRT-1231 pin has no access point in hold_eco_internal_route.tcl; SDC/database plan mismatch (pva119e808, pvfd79e8b6).
- S81 leaf clock structural failures (-325..-581 ps margins) in the stage-2 close records; eng__t1 M9 nets (MAX_ROUTING_LAYER stays M8). S81-SIGNOFF-OTHER-LANE a522b1b3c7e8e98ed.
- Merged DRC (macro blocks): ot_s81sl_leaf__t74 real FAIL 31 markers.

## STAGE 3 (equivalence/LEC)
Owner 12-10: equivalence PENDING is not a problem. No hard types are being worked; report any equivalence NOT-EQUIVALENT result you find (real defect) with the unit and the diff.

## DIE LEVEL (also hard, parallel arms welcome)
HEAD die seam opens (ck_qn28838_t_turnW4b__clk_t2 at t0_8/t0_9; est. 15-30 real opens), QC die verify (tieable children; patch in cbf7/clv_patch), S81 q9 bind + t40/t39 rows, KV varF9 bind, die-level GRT on 13 layers.

## HOW TO RUN
One arm per hard unit/class (your subagents), several arms per unit where the cause is open. Priority: units that close the most types per fix (shared classes: PRL-table reroute, relay-reg same-tap, flat-GRT overflow spread-rows/widen-channel, DSDV x_o0 stations, KV hot tiles). Start immediately; after each arm finishes, post the STATE line and start the next lever for that unit. Send me ONE summary line per hour (arms running / finished / candidates for gate), not per arm.

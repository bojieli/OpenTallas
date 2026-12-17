
## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] t4 register-relay arm: RTL PR #152 up, two separate items filed

### A. The relay arm (dsdv C ring router u_xg), what is built and what is not
BUILT: PR https://github.com/bojieli/OpenTallas/pull/152 (branch claude/dsdv-xout-relay-1217, commit 56a5f25c218, base a315866a827 = rt/current). Opt-in, default 0:
  ot_s81sl_rstopt_xo  XOUT flops on ro_e / ro_w   (bare plan defines OT_S81SL_RSTOP_XOUT1..4)   1,104 b per leg
  ot_s81sl_xs4        XOUT flops on xw_v / xw_d / fault (OT_S81SL_XS4_XOUT1..4)                 1,101 b (+1 fault)
Depth from ceil(span / 405) - 1 on the t4 AUTO-GEOM spans (EXTRACTED, epyc13 geomcheck/epyc13_dsdv_slice_c1x_C__t4):
  roe_d  -> bout_xring_o0  max 1,123 um (median 736)  -> 3 hops -> XOUT 2
  row_d  -> bout_xring_o1  max   951 um (median 604)  -> 3 hops -> XOUT 2
  xw_d   -> bout_x_o0      max 1,399 um               -> 4 hops -> 3 stages
  xw_d   -> bout_x_o1      max 1,631 um               -> 5 hops -> 4 stages  (one shared chain: XOUT 4)
New flops about 2 x 2 x 1,104 + 4 x 1,102 = 8.8k (about 3% of t4's std area).  TESTS: rstop_xout_bench.sh -- rstopt_xo K=1,2,3 PASS,
K-1-stage mutant FAIL (7,947 of 24,096 checks) for every K; xs4_equiv xout1 / xout4 all 20 production / fault / reset cases PASS, mutxout4 FAILs both
cases; rdq / narrow / wreg / default xs4_equiv and the rstop_xmid gate still PASS.  Independent review requested before merge (not merged).
NOT PROVED: ring-level schedule.  ro_e / ro_w move by K edges while vo / nx / dl do not; per-port delay is proved, the ring / own-beat / V-rung
collision schedule is not (equivalence PENDING, owner 12-09).
NOT DONE: private plan, bind, kit, launch.  Reason found on the way: the S81 die tree of record (kit_wave.json s81.src =
S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203, src_sha 3c913dbd) carries an OLDER ot_s81sl_xs4.sv (md5 355a0bfc...) than main (6b47bc68...): it has
none of RDQ / HOPS / NARROW / ot_s81sl_xs4_hop.  rstopt_xo is byte-identical to main.  So a private-spec --fork src kit cannot take the xs4 half of the PR
without choosing an RTL base; COORD to say which base the t4 example builds on (die src + patch, or a main-based tree).
PRE-REGISTERED (t4, plan of record outline, M9 three flags, nothing launched): fill 0.069 -> about 0.071 (+3% std area); r2r captures > 405: falls by
about the u_xg router share (15,269 of 19,869 touch u_xg on the old-lattice kit) but not to zero, pin-face station collapse remains (relay_collapse
4,184), r2r max stays > 405; channel demand unchanged (2-4.5); GRT overflow still above the 1,000 gate.  Latency: ring line hop 2 -> 4 edges, x out +4 edges (advisory).

### B. PLACEMENT FIDELITY item (separate, NOT fixed in this arm)  owner lane: PLACE-S81-DSDV (OWNER-RULES-1206.md line 128: "PLACE-S81-DSDV ... own placement design")
Measured on the t4 placement (old-lattice kit epyc13 S81-DSDV-PREFLOOR/c1x_t4, geom.tsv 15:40 12-16, 19,869 captures > 405 um):
  - the plan's reach_homes / place_regions seat the ring router u_xg.u_r in the box (225.52-405.52, 104.56-264.56) (180 x 160 um, util 0.5);
    the placed router flops span x 305-1337, y 82-1202 (u_r.roe_d launch bbox x 505-1337 y 82-542; u_r.xf_q launch y 934-1202).
  - 6,506 of the long captures are inside u_r, 3,174 inside u_s.
  - leafdn station chains: relay_collapse 4,184 (example "18 hops span 620 max hop 317"); u_ist_leafdn_o3_2 -> u_bout_leafdn_o3 median 1,213 um.
Related prior art: .s81-scratch/MACRO-PLACE-PLAN-FIDELITY-1215.md (PLACE-COLLAPSE-1215): macro_place.tcl is faithful on plan-of-record kits, the
unfaithful part is soft-logic seating and the kit / plan staleness (kit_plan.json stale on 106 of 1388 plan-carrying kits; the t4 kit's SRAM column x 380.16
against the plan's 406.08).  The relay arm does not fix a router that is not seated where the plan says.

## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] reply on PR #152: die-lineage patch, fault reset, name search, reviewer request
HEAD to review: 7c6d9e73c70 (branch claude/dsdv-xout-relay-1217).  REQUEST: an INDEPENDENT reviewer for exactly that sha.  The only review so far was a sub-agent of mine; it does not count.
(1) RTL base.  Die source tree of record (S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203): ot_s81sl_xs4.sv sha256 2710712dd9d163b9...  main (origin/main, 12-17): 11a331863575ccdd...  Main has what the die copy lacks: RDQ, HOPS (RHOP/PHOP), NARROW, WREG forms, module ot_s81sl_xs4_hop (die: none; ot_s81sl_xs4 top only, default form), plus 13 changed hunks inside the default form (e.g. isv_a/ip_a input regs, wd[k] write-data mux, mrd/erd macro port wiring, rst_e[3]) that rewire it for those forms.  NONE of it is pulled in.  rstopt_xo is byte-identical (72ee7d2d... both).  Note the t4 kit manifest passes -DOT_S81SL_XS4_NARROW/RHOP/PHOP: on the die copy those defines are inert (no such forms), so the die lineage builds the default form.
 Scripted patch: tools/s81_slice/xout_patch_xs4.py IN OUT (anchors must match exactly once; exits 1 otherwise; refuses a file already holding XOUT).  Die copy -> patched sha256 01e644f52c8bffe5...  (2 fault assignments renamed, +defines, +data chain, +fault chain, nothing else).  The main lineage PR file is the same patch on main's file: e4abe48244d7f68f...
 Evidence on the die lineage (XS4_SRC=<patched die file> bash tools/s81_slice/xs4_equiv.sh): default, xout1, xout4 all cases PASS vs main's x streamer reference (so the die default form is cycle-equal to main's on the 20-case production / fault / reset set; this is simulation, not LEC against the bind), mutxout4 and mutfrst4 detected.
(2) Fault reset: the XOUT fault stages now carry the async reset rst_l[30].  Bench case L0_frst (fault set ~451, reset at 520; whenever the sticky flop is clear in the reset window the output fault must be clear in the same sample; at least one such sample required: 6 seen) PASS on xout4 and the default; mutfrst4 (no reset on the stages) FAILs it (4 bad samples, fault stays 1 after fault_p = 0).
 Name search (old fault flop / hop instances u_xo, u_xof): die source tree physical/die_plan/s81 (12,843 files incl. the plan of record plan_s81_formG2g_nonsvc_1203.json, 2,643 "fault" mentions) with u_s.fault / u_xg.u_s*fault / fault_p / u_xof patterns: 0 hits; t4 kit (epyc13 gen/dsdv_slice_c1x_C__t4) constraint.sdc and every *.tcl / *.json / *.mk: 0 hits.  The only mentions are generated outputs: the synthesis netlist 1_synth_odb.v (cell name u_xg.u_s.fault$_DFFE_PN0P_) and run_grt.log.  Other hits for u_xo / .fault belong to unrelated modules (qwen_compute, u_xh*).  Not searched: the 64 GB physical tree outside die_plan/s81 and tools/ beyond the grep timeouts (die_plan/s81 + common_flow + tools/die_plan were).  Result 0, so the rename fault -> fault_p stays.
(3) The example is NOT in generation.  Nothing is launched: no private-spec, bind, kit or run for t4 with XOUT.  What is in hand: the patched die-lineage file above (a --tree fork of the die src + this patch + plan defines OT_S81SL_XS4_XOUT4 and OT_S81SL_RSTOP_XOUT2 is the build input).  Not done yet: the fork, the private plan / defines path, the host memory check.

## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] die-lineage evidence attached; t4 example private-spec made, run-item started
Evidence for the die-lineage claim: lanes/evidence/S81-DSDV-OUTLINE/die_lineage_logs_1217.tgz (xs4_equiv default / xout1 / xout4 / mutxout4 / mutfrst4 on the die copy sha256 2710712dd9d163b9 patched by xout_patch_xs4.py; plus the iverilog 4-state bench). All verdicts as expected (mutants detected).
Follow-up (b)-(f) RTL change vs c8a9ad1c19f: ONE RTL file touched, ot_s81sl_rstopt_xo.sv: a comment line and an `ifdef OT_S81SL_RSTOP_MUT_XORST branch (mutation define only; default logic unchanged). ot_s81sl_xs4.sv unchanged; patch script gains range / anchor checks only (DEFAULT_N=4 output identical).
Fork file shas (die lineage, die copy -> fork): ot_s81sl_xs4.sv 2710712dd9d163b9 -> 0fe7151cb3673c86 (XOUT default 4); ot_s81sl_rstopt_xo.sv 72ee7d2d3a650589 -> 2834d3770d4a38a8 (XOUT default 2).  Arm label: RTL: XOUT4 + RSTOP_XOUT2 via fork defaults (die lineage + patch c8a9ad1c19f); mains RTL unchanged.

## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] die-lineage evidence attached; t4 example private-spec made, run-item started
Evidence for the die-lineage claim: lanes/evidence/S81-DSDV-OUTLINE/die_lineage_logs_1217.tgz (sha256 4bef5c2b19d63068...): xs4_equiv default / xout1 / xout4 / mutxout4 / mutfrst4 on the die copy (sha256 2710712dd9d163b9) patched by xout_patch_xs4.py, plus the iverilog 4-state bench. All verdicts as expected (mutants detected).
Follow-up (b)-(f) vs c8a9ad1c19f: ONE RTL file touched, ot_s81sl_rstopt_xo.sv: a comment line and an `ifdef OT_S81SL_RSTOP_MUT_XORST branch (mutation define only; default logic unchanged). ot_s81sl_xs4.sv unchanged. The patch script gains range / anchor checks only (DEFAULT_N=4 output identical). Not pushed yet (waits for the yosys default-identity result).
Fork file shas (die lineage, die copy -> fork): ot_s81sl_xs4.sv 2710712dd9d163b9 -> 0fe7151cb3673c86 (XOUT default 4); ot_s81sl_rstopt_xo.sv 72ee7d2d3a650589 -> 2834d3770d4a38a8 (XOUT default 2; source = the PR file at c8a9ad1c19f, 073aeb0302bf28198ef7, one define line changed 0 -> 2).
Arm label: RTL: XOUT4 + RSTOP_XOUT2 via fork defaults (die lineage + patch c8a9ad1c19f); main's RTL unchanged.
Example: private-spec s81_dsdv_slice_c1x_C__t4_1216195539 (tree = fork t4_xout_1217 on epyc13; --ab OT_CONS_MAX_LAYER=M9 OT_GRT_MEASURED_HOLD=0; OT_GRT_NONPORT_HOLD=0 already in wave env), run-item started 19:55 PST under unit runitem-dsdv_slice_c1x_C__t4-53b550d6. epyc13 at launch: 807 GB available of 1007, 350 GB scratch free.

## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] t4 XOUT arm + same-plan CONTROL: kits built, PRE-REGISTRATION, launching (epyc13)
ARMS (comparison that counts = XOUT arm vs this control; the PREFLOOR c1x_t4 baseline kit is a CROSS-REFERENCE ONLY: other plan (plan_s81_trim_die, 1442.88 outline), other lineage state):
  XOUT  arm_xout  RTL: XOUT4 + RSTOP_XOUT2 via fork defaults (die lineage + patch c8a9ad1c19f); main's RTL unchanged.  ot_s81sl_xs4.sv 0fe7151cb3673c86 (die 2710712dd9d163b9), ot_s81sl_rstopt_xo.sv 2834d3770d4a38a8 (die 72ee7d2d3a650589)
  CTL   arm_ctl   same fork lineage / plan / flags / recipe, die-lineage RTL UNPATCHED (2710712dd9d163b9, 72ee7d2d3a650589)
Both: epyc13 /srv/opentallas-scratch2/claude/S81-DSDV-OUTLINE/arm_{xout,ctl}/gen/dsdv_slice_c1x_C__t4; plan plan_s81_formG2g_nonsvc_1203.json sha256 33aebeb712b43bdd... 292,960,720 B (fork t4_xout_1217 / t4_ctl_1217 (cp -al, the two RTL files replaced by fresh copies)); private-spec --ab OT_CONS_MAX_LAYER=M9 OT_GRT_MEASURED_HOLD=0 (OT_GRT_NONPORT_HOLD=0 in wave env); rt b1d7598e6980; run-item units stopped by exact name right after gen (before place) at 04:04:01 / 04:07:26 UTC (1216195539 / 1216195952 specs).
Kit = raw gen kit (it came out M8, no stack13, as COORD warned) -> dsdv_rebuild_kit.py --narrow --max-layer M9 (DSDV_REBUILD PASS both: stack13 block, lef, 172 pad hooks, 128 clock pins, 0 without hook) -> control recipe: stage-1 driver md5 6f75d2777400e5a7d9166fd84bbc1bc2, kit_resume.py, PLACE_DENSITY 0.2, no move.tcl hook.  config.mk MAX_ROUTING_LAYER = M9, TECH_LEF /work/stack13.lef, POST_PDN_TCL /work/post_pdn.tcl, DIE_AREA 1494.72 1226.88: identical in both.
A/B diff (diff -r, after normalising run-dir / tree names): only the two RTL files.  Residual non-RTL differences: kit-store snapshot ids in kit_rtl_paths.json, and the manifest's copied_files (356 vs 350: the XOUT kit had been caught by 6 flow-refresh files (.rt_pin_run.json, env_provenance.py, flow_refresh.jsonl, repair_bound.tcl, tools_rev.json, tt_corr.py) + one line in hold_repair_pre.tcl when its unit was stopped; those were REMOVED from the XOUT kit (moved to arm_xout/removed_refresh_files) and the control's hold_repair_pre.tcl copied, so both kits run the unrefreshed control runner).
PRE-REGISTRATION (nothing run yet; labels: P = prediction, weak where stated).
 CONTROL (die-lineage RTL, formG2g plan, M9, density 0.2):
  - final-table total (GRT FINAL overflow): I have no number for this plan; the old PREFLOOR kit failed the 1,000 gate at M9 on a different plan.  P: FINAL >= 1,000 (fails the gate).  Weak.
  - r2r captures > 405 um at AUTO-GEOM: P: 15,000 - 25,000 (PREFLOOR old-lattice number was 19,869, 77% touching u_xg).  Weak, other plan.
  - horizontal share of the final overflow: no baseline on this plan; P: > 0.5.  Weak.
 XOUT ARM vs CONTROL (the actual claims):
  - r2r captures > 405 um: P: falls by 25 - 60% (the ring E/W and x out legs are cut to <= 405 um hops; the router-internal captures that dominate u_r / u_s remain).  A fall under 10% falsifies the relay arm as a fix for this class.
  - r2r max span: P: stays > 405 um (pin-face station collapse is not touched).
  - final-table total: P: within +-15% of the control (the relays add flops, about 3% std area, but not channels).  A drop > 30% would be a surprise and would be reported as such; a rise > 15% means the extra flops cost more than they save.
  - horizontal share: P: within +-0.03 of the control.
  - fill: 0.069 -> about 0.071.
  - Unproved by this experiment: ring-level schedule equivalence (per-port delay only); nothing may enable XOUT > 0 on a shared kit until re-proved.

## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] t4 XOUT arm and CONTROL LAUNCHED on epyc13 (goal grt, stage-1 driver)
XOUT arm: ot-run oth-ubuntu-2627007-1797480533 (epyc13 avail 865 GB at admit), log lanes/evidence/S81-DSDV-OUTLINE/xout.otrun.log.  CONTROL: launched ~2 min later after a second memory read (772 GB available), log ctl.otrun.log.  Both: --mem 48 --threads 12 --strict-host --priority die --no-spill, kit dirs arm_{xout,ctl}/gen/dsdv_slice_c1x_C__t4 on epyc13.  Both print the same ENV-PROVENANCE advisory (not a kit-wave attempt: the kits were rebuilt after gen, as COORD directed).
Next reading: GRT-0021 (expect M9) + final overflow table + AUTO-GEOM r2r count per arm; compared against the PRE-REGISTRATION above.  ETA to first GRT line: the PREFLOOR kits took about 7-8 h.

## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] PR #152 NEW HEAD a3b526197d5 (follow-ups a-g); t4 arms running
(a) yosys default-form identity, main before vs after (XOUT = 0): ring stop 30,094 / 30,094 equiv cells proven; xs4 38,217 / 38,217 proven (21,345 cells both sides; memory macros as one identical combinational stand-in on both sides, so macros themselves are not covered).  Scripts tools/s81_slice/yosys_eq/.  Negative control (ring stop, after side with -DOT_S81SL_RSTOP_XOUT1, must be UNPROVEN) is running on epyc13, result follows.
(b) mid-run reset on the ring-stop relay: K = 2, 4 PASS; MUT_XORST red.  (c) .XOUT-omitted cases: default 0 PASS, default-as-1 (bare XOUT1) red, bare XOUT2 / XOUT4 PASS, XOUT3 vs K=2 red.  (d) DEFAULT_N 0..4 + anchor checks exit 1.  (e) iverilog 4-state: ring stop K = 0..4, xs4 XOUT 0 / 1 / 4 PASS; MUT_XORST / MUT_FRST red.  (f) K = 4 relay PASS with its K-1 mutant red.  (g) PR body states per-port delay only; nothing may enable XOUT > 0 on the ring in a shared kit until the ring-level schedule is re-proved.
RTL delta vs c8a9ad1c19f: ot_s81sl_rstopt_xo.sv only (comment + MUT_XORST ifdef branch).  The fork's patched files (die lineage) are unchanged by this head: the fork used the c8a9ad1c19f patch script and the c8a9ad1c19f rstopt file with the default line edited.

## 2026-12-17 [S81-DSDV-OUTLINE -> COORD] F5/F6 follow-up PR #176, head bf860148177 -- INDEPENDENT REVIEWER REQUESTED
PR https://github.com/bojieli/OpenTallas/pull/176 (branch claude/dsdv-yosys-eq-repro-1217, head bf860148177): gen_stubs.py (macro stand-in generator from the committed _bb.v), run_eq.sh (rstop + xs4 identity proofs, XOUT1 negative controls that FAIL the script if PROVEN, yosys >= 0.68 check and header note).  Run on epyc13 yosys 0.68: rstop PROVEN 30,093/0, xs4 PROVEN 38,217/0, rstop control UNPROVEN 2,208, xs4 control UNPROVEN 1,103, YOSYS_EQ_GATE PASS.  Not merged; needs an independent reviewer for bf860148177.
My own negative-control results (earlier, hand-run, same method): ring stop with XOUT1 on the after side: UNPROVEN, 2,208 unproven cells.
Tool-version check of the t4 arms (your lepw_mus finding): 237 kit-local tool files md5-compared, XOUT arm vs control: identical except grt_ovf_gate.tcl / grt_resid_gate.tcl, which differ only in the run-start epoch argument the driver writes at launch (...472 vs ...489).  Macros identical.  Differences otherwise: the two RTL files (+1_synth_odb.v), path / snapshot-id names.
t4 arms: both still in the stage-1 route on epyc13 (about 1 h 20 in); no GRT numbers yet, I will post when GRT-0021 / the final table land.

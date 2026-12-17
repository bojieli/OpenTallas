# PR-REVIEW-152-1217 (REVIEW-152, Sonnet)

PR #152 "S81-DSDV-OUTLINE: opt-in XOUT register relays". Reviewed heads: 7c6d9e73c70b0aaf0729bcd4bbd249d2a8023f09 (first) and c8a9ad1c19f84d5b7fee09d77fa8909d1794b021 (current). Base used: merge-base a315866a827.
Isolated `git archive` extraction (rtl, tools, bench catalog, macros) under /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-152/new. Local verilator 5.050 (~/.local/opentallas-tools), yosys, python 3.12 venv.

## VERDICT: APPROVE (both shas), with four non-blocking follow-ups (F1-F4)

## 7c6d9e7 -> c8a9ad1
`git diff 7c6d9e7 c8a9ad1` touches exactly one file, tools/s81_slice/xout_patch_xs4.py (+7/-4). The "no RTL" claim is TRUE. The change adds an optional 3rd arg DEFAULT_N, which rewrites the `define ...XS4_XOUT 0` default line in the DEFS text.
- Arg absent: output byte-identical to the 7c6d9e7 output and to the PR's ot_s81sl_xs4.sv (cmp). Explicit `0` is identical to absent.
- N=2 and N=4 give `define OT_S81SL_XS4_XOUT 2` and `... 4` in the default branch.
- Non-integer ("abc", "1.5", "") gives ValueError, rc=1, no output file.
- F3 (minor): the range 0..4 stated in the docstring is not enforced. N=9 and N=-1 exit 0 and write `define ... XOUT -1`, which is an illegal depth (negative XOUT_N).
- F3b (minor): the replacement is a silent str.replace. When I broke the `define ... 0` line in DEFS (mutation), N=3 exited rc=0 and the default stayed 0. It cannot fire on an unmodified script, but it is not the "exit 1 unless anchor matches once" discipline of the other anchors. Use need_one on the default line.

## Evidence run (7c6d9e7 RTL, identical in c8a9ad1)
- `tools/s81_slice/rstop_xout_bench.sh`: ends RSTOP_XOUT_GATE PASS. rstopt_xo K=1,2,3 give PASS (24096 checks, 4373 active). The K-1-stage mutant FAILS for all K (7947 bad). xs4_equiv xout1, xout4, mutxout4 give BENCH PASS.
- Not part of that script, run by me: xs4_equiv.sh mutfrst4 gives BENCH PASS (the mutant is detected: "fault_p=0 but fault=1" at cyc 525). Default (no flag), wreg, rdq and narrow forms give 0 bad cases, BENCH PASS. The L0_frst case also runs in the default form.
- Patch script on the base main xs4.sv: rc 0, output IDENTICAL to the PR's ot_s81sl_xs4.sv. Patching an already-patched file gives rc 1. Five broken anchors give rc 1 with no output written: the xw-assign line changed, the fault marker renamed, the file duplicated (module anchor), `fault <=` removed, and the module renamed.

## Mutation checks (>=10 guards; 20 mutants)
Result: detected = bench fails.
rstopt_xo (tb_s81sl_rstop_xout, K=2):
1. chain depth XO_N-1 (the `xs < XO_N-1` mutant): DETECTED (4373 bad)
2. xw chain fed from xe_d: DETECTED
3. data slice [W-2:0] instead of [W-1:1]: DETECTED
4. valid tap xe_c[xs][1] instead of [0]: DETECTED
5. ro_w tapped one stage early: DETECTED
6. valid-bit async reset removed from the xe_v/xw_v stages: **SURVIVED** (PASS) - F1
7. default OT_S81SL_RSTOP_XOUT 0 changed to 1: **SURVIVED** (PASS) - F2

xs4 (xs4_equiv; xout4 unless noted):
8. XOUT default 0 changed to 1 (default-form run): DETECTED (cases fail)
9. xw_v taken from xo_c[0]: DETECTED (22 cases)
10. fault chain stage fed from fo_c[0]: DETECTED (13)
11. fault chain reset disabled: DETECTED (only L0_frst, 1 case; the new +frst check is live)
12. data chain depth XOUT_N-1: DETECTED (22)
13. data chain bit rotation: DETECTED (22)
14. fault chain depth N-1: DETECTED (13)
15. fault output taken from fo_c[0]: DETECTED (13)
16. xw_d tapped one stage early: DETECTED (22)
17. MUT_XOUT negative control: DETECTED. MUT_FRST negative control: DETECTED (mutfrst4).
patch script:
18. five anchor breaks (see above): all rc 1, no partial output
19. DEFAULT_N non-integer: rc 1; out of range: accepted (F3)
20. broken DEFS default anchor: silent no-op (F3b)

## Findings
- **F1 (inert guard)**: the async reset on the valid bit (xe_v/xw_v) of the rstop XOUT chain is not exercised. tb_s81sl_rstop_xout asserts reset only at t=0 and runs 2-state verilator, so deleting the reset still PASSes. The xs4 side does have a mid-run reset check (frst) and it is live; the rstop side has none. A mid-run reset on the stop would leave stale valid beats in the relay. Please add a mid-run reset case (assert rst_n with a valid beat in flight, require ro_e[0] and ro_w[0] low within the pipeline depth) and prove it with mutant 6.
- **F2**: the rstop bench always instantiates with an explicit `.XOUT(x*K)`, so the macro default (0) is never tested. "Default logic-identical" for rstopt_xo rests on code reading only (XO_N=0 gives pure wires `xe_c[0]`). Add a check that instantiates without the parameter, and/or a netlist comparison.
- F3 / F3b: DEFAULT_N range and anchor, above.
- F4 (open limitation, stated by the author): the tb comment says the ring-level schedule (line hop = 2+XOUT edges against an unchanged V rung / own-beat schedule) is NOT re-proved, since equivalence is PENDING per owner 12-09. Only per-port delay is proved. That is correct as stated; nothing downstream may enable XOUT>0 on the ring without a schedule check.
- Instantiations/defines: the XOUT macros appear only in the 6 PR-touched files. Other instantiators of ot_s81sl_xs4 / ot_s81sl_rstopt_xo (e.g. ot_s81sl_xgt_xo.sv, tb_s81sl_rstopt_xo_vtc.sv, tb_s81dv_frame_xs.sv, the tools/s81_dv generators) set no XOUT, so they get 0. I confirmed the grep for XOUT only; I did not re-simulate those other benches.

## NOT RUN / unverified
- Yosys equivalence/miter of default before/after: attempted on rstopt_xo (equiv_make, proc on 56k items) but it did not finish in the time available, and I killed it. **Unverified by formal means.** Default-form logic identity is supported by (a) the default xs4_equiv run against reference main xs (0 mismatches, incl. frst case), (b) code reading: XOUT_N=0 yields wires, fault_p is the same flop renamed. The two N=0 hop instances and the fault_p rename mentioned in the claims were not netlist-compared.
- 4-state X-after-reset: all benches run here are Verilator 2-state (--x-initial 0). iverilog was not used. **Unverified**: no-X after reset on the new unreset data stages (they are unreset by design: data bits 1103/1100 per stage, the valid bit reset; the xs4 note says power-up unreset controller bits already reach xw_d in the reference).
- Die-source-tree lineage file: I could not find that file on this machine (only main-lineage copies), so "patched die-lineage file passes in default/xout1/xout4" is **unverified**; I verified only the main lineage.
- "0 references to old names in the die tree and t4 kit" and "yosys-clean": not checked.
- Pipeline depth per bit width: confirmed by the benches (rstop 1,104 b, delay exactly K edges for K=1..3; xs4 1,101 b, xout1/xout4) and by the K-1 mutants failing. K=4 for rstop was not run (the bench tests 1..3).
- Not merged, pushed, or commented.

---

# ROUND 2: head a3b526197d5642d77949f951b69d27ee471a79e2 (previous reviewed: 7c6d9e73c70, c8a9ad1c19f)

## VERDICT: APPROVE (a3b5261). F1-F4 are closed; no new defect. Two items are not fully closed by my own run (listed under "Not finished / unverified").

## RTL-delta claim (verified by diff c8a9ad1..a3b5261)
Changed files: ot_s81sl_rstopt_xo.sv (+6/-2), tb_s81sl_rstop_xout.sv, new tb_s81sl_rstop_xout_x4.sv, new tb_s81sl_xs4_x4.sv, rstop_xout_bench.sh, xout_x4_bench.sh, xout_patch_xs4.py, 3 yosys_eq/*.ys. The RTL delta in rstopt_xo is exactly one comment line plus the `ifdef OT_S81SL_RSTOP_MUT_XORST` branch (valid-bit chain without reset). Default build is unchanged (the `else` branch is the old code). ot_s81sl_xs4.sv is untouched. TRUE.

## Formal default-form identity (re-run by me, yosys 0.68 from ~/.local/opentallas-tools, author's scripts, base = merge-base a315866)
- Ring stop (eq_rstop.ys, my own setup of lib/ rs_before/ rs_after/): "Found 30094 $equiv cells; 30094 proven, 0 unproven"; gold and gate stat both 39,682 cells. Matches the author's 30,094/30,094.
- xs4 (eq_xs4.ys): the stubs/ directory is NOT in the PR (only the 3 .ys files are), so I wrote my own macro stand-ins (combinational XOR-fold in which EVERY macro input bit reaches an output, incl. clk/ce/addr/wd/mask, for all three macros). Result: 38,681 $equiv cells, 38,681 proven, 0 unproven (73,337 cells both sides; the author's counts 38,217/21,345 differ because of a different stand-in; the proof does not depend on the exact stand-in as long as it is the same on both sides and depends on every macro input).
- Soundness checks:
  * Macro stand-in does not hide logic that drives the macros: control experiment mB = after side with `.w_addr_in(p_wa ^ 1)` on the SRAM macro: result "2252 unproven $equiv cells" (on rd_out of the macros and downstream). So a change to what drives a macro IS visible with a stand-in of this form. (The author's stand-in is not in the PR; if it ignores an input the proof would be weaker. F5 below.)
  * async2sync is applied identically to both sides and models an async reset as a combinational override of Q; changing a flop's reset kind or dropping a reset would change the cone and show unproven. `setattr -mod -unset keep_hierarchy` plus `flatten` is applied identically to both sides, so it cannot make a difference vanish, only flattens it.
  * Residual limit of the method: equiv_make pairs by name; every one of the $equiv cells being proven (0 unproven) means no unmatched state element was left over, so the renamed fault flop (fault_p) and the two N=0 hop instances are covered.
- Negative controls (expected UNPROVEN): xs4 after-side -DOT_S81SL_XS4_XOUT1 (mA) and ring stop after-side -DOT_S81SL_RSTOP_XOUT1 (eq_rstop_mut.ys): netlists differ in size (73,340 vs 73,337 cells; 39,688 vs 39,682), but the equiv_induct stage had not finished when I stopped them (~20 min; one "fail" seen for xw_d[736] in mA). **NOT FINISHED by me; the author is reporting the ring-stop result from epyc13.** The mB control above is a finished independent negative control for the xs4 proof method.

## Benches re-run on a3b5261 (verilator 5.050; iverilog 4-state)
- rstop_xout_bench.sh: K=1..4 PASS and the K-1 mutant FAIL for all four K (K=4 now covered); midrst K=2 PASS, MUT_XORST FAIL (3 bad); K=4 midrst PASS (re-run by hand after a disk-full build failure), midrst_mut FAIL (11 bad); default0 PASS (.XOUT omitted); default_is1 FAIL; bare2/bare4 PASS; bare3_not_2 FAIL. My first full-gate run showed "BUILD_FAILED / GATE FAIL" because the shared host root filesystem filled to 100% during the run (`No space left on device` in the compiler logs); I re-ran the affected cases individually after freeing space and they pass. Not a PR defect.
- xs4_equiv.sh (rebuilt over the a3b5261 tree): xout1 PASS, xout4 PASS, mutxout4 PASS (mutant detected), mutfrst4 PASS (mutant detected), default PASS (incl. L0_frst).
- xout_x4_bench.sh (iverilog 4-state): ring stop K=0..4 PASS, K=1..4 MUT_XORST FAIL (1/2/3/4 bad); xs4 XOUT 0/1/4 PASS, XOUT4 + MUT_FRST FAIL (4 bad). XOUT_X4_GATE PASS. So F-"no X after reset" is now covered 4-state for the valid/fault bits and (K + 6 edges) the ro_e/ro_w/vo/fault outputs; the g_*/nx_* payloads are explicitly not judged (they carry X in the unchanged K=0 design too).

## My own mutants on a3b5261
- F1 valid-bit reset: my sed mutant (reset branch `if (1'b0)`) is now detected by TB_XOUT_MIDRST for K=2 (1 bad) and K=4 (7 bad), and still passes without MIDRST (as expected: the mid-run case is what tests it). CLOSED. (A sloppy first sed that converted ALL async blocks to sync passed because the testbench holds reset several edges; that is a valid equivalent, not a hole.)
- F2 default: default macro 0->1 with .XOUT omitted: FAIL (7947 bad). Default 0->2 with K=2 OMIT: PASS (equivalent by construction, not a mutant). CLOSED.
- K=4 depth mutant (XO_N-1): FAIL (4373 bad). 
- F3 DEFAULT_N: 0,3,4 give the matching `define; 5, 9, -1 exit 1 "outside 0..4"; "abc", "1.5" exit 1 "not an integer"; absent = byte-identical to the previous output; broken default-line anchor in the script text exits 1 ("not found exactly once"); the base anchor break still exits 1. CLOSED.
- F4: the tb/RTL comment still states that only per-port delay is proved and ring-level schedule is not (PR body note requested by COORD (g) was not checked by me: unverified).

## Non-blocking notes
- F5: add the yosys stand-in stubs (or a generator) to tools/s81_slice/yosys_eq/ so the xs4 proof is reproducible and its soundness reviewable; the .ys files reference stubs/, lib/, before/, after/ which do not exist in the tree.
- F6: eq_rstop_mut.ys / the xs4 control have no assert on the expected UNPROVEN result; wrap them so the script fails when the control comes out proven.
- Yosys 0.9 (/usr/bin/yosys) cannot parse `3'(push)` casts in ot_s81_pq_calendar_reader.sv; the scripts need yosys >= 0.6x (0.68 works). Say so in the header.

## Not finished / unverified
- Ring-stop and xs4-XOUT1 negative controls: still in equiv_induct when I stopped (see above); author's result awaited.
- The author's own stand-in and its 38,217-cell run were not reproduced (different stand-in; mine proves the same property).
- PR body note (g): not read.
- Die-source-tree lineage patched file: still unavailable here (round 1 caveat stands).
- No merge, push or comment.

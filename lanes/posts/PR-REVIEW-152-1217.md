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

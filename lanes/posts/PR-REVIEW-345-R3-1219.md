# PR-REVIEW-345-R3-1219

PR #345 round 3, head 144823531224d71bdb263c9e6ab9ed0f6dced54d. Read-only, path-limited archive, real data read over ssh from epyc13 / intel2 (copied to scratch, deleted afterwards).

## Verdict: APPROVE at 144823531224, with two non-blocking recommendations (R3-F1 fallback sanity, R3-F2 policy)

Suite: 55 passed. I did not re-run the wider regression claim (1057 passed, same failures as main); sparse archive.

## Verified
- t9_m11 (epyc13): refused, xrt1 at (475.308, 97.356), 2114 of 2114 pins 0.048 um off. t1_m11: PASS, 47 of 47 placements, 2114 pins judged.
- Plan of record 33aebeb712b4 against the formG tree (78 LEFs): 0 FAIL. The earlier false failure on the `ot_hdc_v41x_attn_tr_x_xoff*` views is gone (single-MACRO fallback). `judged=21161 unjudged=11`. The 11 unjudged cores are `ot_s81_kp4_dchn` (plan path `results/head_core_clockfreeze_release/...` is absent in that tree); the author's `unjudged=0` needs the plan-parents path, which I did not reproduce.
- An xrt1 core moved to y 97.2: FAIL PINTRACK with the tree present.
- Mutation on the new branches: single-MACRO fallback off, fallback for any MACRO count, name match dropped, WARN->FAIL, UNJUDGED line dropped, LEF-SEARCH / LEF-SOURCE dropped, orientation FAIL dropped, off-track FAIL dropped: all 9 RED. Zero survivors.

## R3-F1 (low-medium, recommend): the single-MACRO fallback has no sanity check
`master_of` uses the LEF's only MACRO whatever its name or size. I made a copy of the xrt1 LEF with its MACRO renamed `totally_other_macro` and pointed `module: ot_s81sl_xrt1` at it: the gate judged it as xrt1 (FAIL, 2114 pins, judged=1). A plan row whose `lef` path points at the wrong view is therefore judged on that view's pins, which can give a false FAIL (blocking) or a false pass. Suggest requiring the LEF basename or the MACRO name to share the module name as a prefix (the real cases are `<module>_xoffN`), else keep it unjudged.

## R3-F2 (policy, say it plainly): with the tree absent, a missing-LEF xrt1 is only a WARN
- Tested: the off-track xrt1 core (origin y 97.2) with an empty tree gives only `WARN PINTRACK-UNJUDGED ot_s81sl_xrt1`, no FAIL. The 16 M6/M7 hard cores are protected by the plan gate only when their LEF is found. 
- The kit preflight is then the only blocking gate for them, and it does fail closed (checked in round 2 on the real t9 kit, and again now). That matches the claim, but a plan-only PRE no longer stops a t9-class plan in a tree without the views; the defect is found at kit preflight, before any placement.
- This is the trade-off I proposed in round 2 (option i). I accept it. The LEF-SEARCH / LEF-SOURCE LIST lines show where the views came from, so the WARN is visible. If a stronger plan-side guard is wanted, make the WARN a FAIL only for a module that a previous run recorded as carrying M6/M7 signal pins (the xrt names).

Cleanup: /tmp/r345c deleted except this file; local ref removed. No remote writes.

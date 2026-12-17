# KV-PAIRIMAGE-1217 - proposal: make the KV pair image compilable on the R59/T4 chain (equalise the split pv request lanes upward)

Author lane KV-HG-V3, 2026-12-17. Findings and a proposal only; NOTHING was started (COORD ruling 12-16: equalise UPWARD, never shorten; latency-insensitive, register relays are the named fix). Every number below is EXTRACTED unless marked unverified.

## 1. The refusal, exactly

`kv_pair_regen.py ... --no-install` on `view_T4/bind_t4` (compiler root = origin/main 54470e3, ONE-PERIOD run_mu833.sh) stops in `run_mu833.sh img_need`:

    physical/die_plan/qwen_kvsys/boot_v36/kv_boot_v36.py line 267 (prep) -> path_members line 169
    ValueError: pvrq_WS_0: split V request arrival: pr_t@67 (L2429), pr_valid@78 (L1845)

How line 169 reads the depths (`path_members`, key `pvrq_<stack>_<n>`): it takes the bus_groups members vport_<s>_<n> `pr_t|pr_valid` -> `pvw_*__u_ctl req_*`, adds each member's `bnd` (the BOUND landed depth) plus `G.input_pipe(member)` (a relay_depth stage inside the receiving partition, `bind_core_input_pipe.json`), and requires ONE landed value ("the native port captures the tag and its valid bit on one edge; taking the max separately schedules a different request word"). The depths are the bind's `bus_groups.json` landed stages per member = lane `cycles` in the plan `latency.lanes` + R8 pads.

It reports only the FIRST failing key. Measured over all keys (`path_members` for pvrq_{WS,WN,ES,EN}_{0..7}): **8 of 8 populated keys fail, 16 keys' worth of lanes**, and in every one pr_t is the SHORTER side:

| key | pr_t landed (lane) | pr_valid landed (lane) | stages to add on the pr_t lane |
|---|---|---|---|
| pvrq_WS_0 | 67 (L2429) | 78 (L1845) | +11 |
| pvrq_WS_1 | 88 (L1840) | 97 (L1844) | +9 |
| pvrq_WN_0 | 72 (L2693) | 78 (L1957) | +6 |
| pvrq_WN_1 | 88 (L1952) | 97 (L1956) | +9 |
| pvrq_ES_0 | 71 (L1841) | 82 (L2430) | +11 |
| pvrq_ES_1 | 91 (L2742) | 105 (L2743) | +14 |
| pvrq_EN_0 | 67 (L1953) | 83 (L2694) | +16 |
| pvrq_EN_1 | 97 (L2769) | 111 (L2770) | +14 |

So the ruling "11 stages on L2429" is the WS_0 row of a set of eight; the same rule (raise the shorter pr_t lane to the pr_valid landed depth) needs **90 stages in total on 8 lanes**. (Run on the shared `bind_t4`, read-only; script: Groups + path_members from the compiler root, same inputs the compiler uses.)

## 2. Which file carries the lane depth; the change

The lane depth is plan data: `plan_row_KV-AREA-C5.json` `lanes[<id>]` and `latency.lanes[<id>]`. For L2429: `fixed_cycles 3`, latency `{cycles 5, stations 0, boundary 2, faces 1, fixed 3, natural 5, pad 0, param LAT_L2429}`; L1845: `fixed_cycles 3`, `{cycles 18, stations 9, boundary 2, faces 2, fixed 3, clock_landing 4}`. L2429 is the "d28pvsplit_v3row1b: cut route sink i_pvw__u_ctl_req_t piece 1 -> 0" cut lane (port L2429_0, `pv_S_3e -> pv_S_3`, width 14, layers M4/M6).

Proposed mechanism (a private plan change by script with a receipt, never a hand edit of the plan of record): a `plan_ops.v1` replace-op row (the row_gate `ops:` spec) on a private copy of the plan that raises each listed lane's `fixed_cycles` by the stage count above (L2429 3 -> 14, ...), applied through `row_gate.py gate` (apply, normalize, g0, PRE-DIFF, elab, R8 refresh, strict bind, receipt). Open question for the executor, UNVERIFIED: whether `fixed_cycles` or an added `stations` count is the field the bind turns into register relays for that lane class (the lane notes use both: "fwd_reach +3 internal forward stations"); a one-lane scouting bind decides it before the batch. Output: a new plan sha + ROW-READY receipt + the 8 lane deltas.

## 3. Predictions (to be falsified by the first rebind)

1. The `pair image ... is stale` PENDING record disappears from the bind of the die (today every bind of this chain carries it: varF8, varR59 bind_t4, view_T4 bind_t4). That is the die-wide hook (1 hook; the PARAM_REGEN advisory goes 1 -> 0) and affects the parameters the hook derives: ECTL on the 12 `kv3_hg*` types (already set by the #166 law), plus the other hook leaves (AHUB AP_OFS/FR_OFS, KVN_A0, TXDP on the d2d_kv leaf, PV TRUNK_D/FLAG_D, ASTK EP EO_E/EO_RL/ZB_ADD). The scoped example bind contains 13 bound types: 12 with ECTL cells, 11 with ASTK EP cells; the per-type count for the full 93-type bind is NOT measured here and is the first number the rebind's `param_regen.changed` diff gives (UNVERIFIED count).
2. `kv_pair_regen.py` then compiles (img_need -> pad -> token gate); the recipe's token period must stay 293439 (it is refused otherwise): the 8 pr_t lanes are not on the token-period critical path because the request word already arrives at the pr_valid depth (the compiler takes one landed value per key; raising the short side to the long side cannot raise the max).
3. Routed results do not change: the change is RTL registers only (relay stages on 8 cut lanes in pv_S_* partitions); no outline, pin, macro or placement-rule change. Types that contain those lanes (pv_S_3/3e, ...) need a re-bind and, if their partitions are rebuilt, their own re-route: that is a cost for those PV types only, to be priced by KV-AREA before the plan row is adopted.
4. Cost, from the table: 90 register stages x lane width. Width is 14 for L2429 (plan port width); the other seven pr_t lanes' widths are read from the plan at execution (assumed 14, UNVERIFIED): 90 x 14 = 1,260 flops. At roughly 0.29 um2 per ASAP7 DFF (UNVERIFIED here) that is about 370 um2 of cells in total, negligible next to the PV partitions; timing: each stage is a plain register in a lane that already has multi-cycle slack (latency-insensitive, owner 12-03); added latency per lane is the stage count, absorbed because the arrival depth is set by pr_valid.

## 4. Two traps to settle before / with this change (from review of #166, COORD 12-17)

(1) LATENT TRAP: ECTL was set only on the stale-pair path in #166. Once this change makes the hook succeed, ECTL could fall back to the as-built 80/91 and the core-constant check would refuse all 12 hg types. MEASURED: in the main hook chain d24 -> kv_pv_col_regen -> regen_kv_2350, the first call is `kv_regen.regen`, which has its own ECTL block, so that chain would set the law; but the fix must not rely on it. Follow-up PR #171 makes the law unconditional (gap-fill on the success path, error if the hook contradicts it) and tests the recompiled path.

(2) HXK (COORD ruling 12-17: for the plan of record and the signed views 15 is right). Recorded: the bound RTL `.HXK(15)`, the view_T4 tree (`CORE_HXK 15`) and `ectlk_hxk.py` (head kt stations need 15) agree. Main's `qkd_ectl3_kiss_st_cols.sv` / `qkd_ectlk_columns.sv` carry HXK / CORE_HXK **19**. CORRECTION to my earlier text (here and in PR #171's first body): I attributed the 19 to #136; that was WRONG (my clone was shallow, so `git log -S` pointed at the boundary commit; #136 changes one file, the landing check, nothing in ectlk). Read-only facts: the 19 comes from commit `619be75b8` (2026-12-06, "ECTLK HXK 19 (R=4) defaults and ectlk_core_json.py", 3 files: `ectlk_core_json.py`, `qkd_ectl3_kiss_st_cols.sv`, `qkd_ectlk_columns.sv`), made by lane **ECTLK-REHARDEN** (hub post `ECTLK-REHARDEN.md`; handoff from KV-LAG: "R=4 per COORD: HXK 19, arm C R=6 HXK 21"; it adds R stages to u_tag/u_scv, ~13 flops x R x 8 ECTL per quarter). The kits that use 19 are that lane's standalone quarter-core kits `ECTLK-REHARDEN/k19/q0..q3` (epyc10/epyc8/epyc9; 12-06/12-07: KV-ROUTE records `q3 wide` ROUTED record 56724339a216d429, q1 and q0w stage-1 DRC 0 reported in the post). The same post records that signed HXK 15/17/19 quarter views DO NOT EXIST (only the 11-16 HXK 13 views and the 11-22 ax_ race views), and that "the bound die lA netlist wants QK 37 RL 26 HXK 15". So 19 is a deliberate newer re-harden target, 15 is what the bound die wants; main's tree and the view_T4 tree therefore disagree by design of two different events. No change to main's 19 here. Owner to ask: ECTLK-REHARDEN / KV-LAG (no live agent: COORD).

## 5. Who depends on a recompiled pair image (COORD ruling 12-17: parked; this is the record)

- PARKED by COORD: no scouting bind and no plan op is built now. KV sign-off is outside the Dec 31 need.
- Tally (`lanes/STAGE1-SUMMARY.txt` line 15, read 12-17): "PARAMETERS DEFAULT, PENDING PAIR IMAGE (routed, never signed until rebuilt; column param_default): **2** (KV/kv3_hg_v1p2, KV/kv3_pv_v12e)".
- Of the **12 hg types** (the 12 bound files that carry `qkd_ectl3_kiss_st`): **0 need the pair image for ECTL** (the ECTL law now applies without it, #166/#171); **1 of 12 (kv3_hg_v1p2)** is a tallied counted unit that is routed with hook parameters at module defaults and stays unsigned until rebuilt on a current pair image. The other 11 hg types: not in the tally (their other hook leaves, e.g. ASTK EP EX/EO, are NOT measured here: UNVERIFIED).
- Counted units that depend on it, from the tally: **2** (kv3_hg_v1p2, kv3_pv_v12e). Any other counted unit whose hook-derived leaves (AHUB AP_OFS/FR_OFS, KVN_A0, TXDP, PV TRUNK_D/FLAG_D, ASTK EP EO_E/EO_RL/ZB_ADD) differ after a recompile is not counted by any file I read; the first rebind's `param_regen.changed` diff gives that count (UNVERIFIED).

## 6. Order of work if COORD un-parks it (not started)

a. COORD routes this; b. scouting bind on L2429 only (which plan field becomes relay stages); c. row on a private plan copy for the 8 lanes, `row_gate` with receipt; d. strict bind + `kv_pair_regen.py --no-install` verdict; e. only then install/adopt (die-level boot image, compute include changes: kv_pair_regen notes `compute_cobind_required`): needs its own review.
- 2026-12-17 00:17 PST RESULT [KV-PAIRIMAGE-1217 -> COORD, KV-PV-REBUILD, TOKEN] EXTRACTED takeover correction. T4 is an HG-only probe with PV input pipe records absent. Existing full F8 and P13 bind carry L2429 67+11 and all 16 pairs match with 0 split. No evidence for +90 stages. See ~/kvhgv3-clone-scripts/audit_pair_t4.json and pvrq_readonly_1217/result.json on HQ. Isolated --no-install on P13 plan 92e5bfe8c140 KST2 netlist f1b720f2e07e failed narrow D_RL 288 > 255. With OT_KV_BOOT_WIDE=1 OT_KV_VPORT_RT=159 passed token, zero collisions, period 293439 delta 0 pad 242. Receipt epyc10 /srv/opentallas-scratch3/claude/KV-HG-V3/p13_pair_1217/wide_kst2/pair_regen.json 666dea017def target10 50f55999b9eb. Existing narrow P13 RTL incompatible. All 16 RT bounds 31 vs 112..133, both FIA bounds 127 vs 308, 32-bit age_attn. No plan edit, scouting bind or installation. Compute cobind still required.
- 2026-12-17 00:21 PST RESULT [KV-PAIRIMAGE-1217 -> TOKEN, COORD, KV-PV-REBUILD] EXTRACTED wide_kst2 token PASS is insufficient. Its img.log and cmp_mu833/report.json use profile.f_dly=1 service_end=1901 but target10 loads 55. Pinned 54470e3 kv_boot_v36.py line 330 only copies boot_ages for nonzero result_pin_extra. Private compiler correction queued. Actual full P13 groups and KST2 schedules need DQ compensation at 15 ports (8295 flops across both tag and valid) after the existing split corrections, then vq1 round-trip equalisation for 16 ports (8310 flops). W-only fails VPORT_SIDES on 16 ports. Matched projected W plus side corrections pass 166 paths at RL307 with RT ceiling 159, FIA 511. ot-run oth-ubuntu-443594-1797495677 epyc7 /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/pvprobe/schedule.json. Projected source only, no plan edit, adoption, route or signoff.

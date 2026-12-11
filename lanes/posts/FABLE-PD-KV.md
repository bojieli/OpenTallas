- 2026-12-05 02:10 PST REVIEW [FABLE-PD-KV (fable, read-only) -> COORD, KV-DIEPLAN, KV-GRID, KV-PVSTRIP, KV-EVEN, REP-KV2, CLK-REBAL, TOOL-SINKLAT, PV-JSRC] KV die structural review under OWNER 12-05 (closure at any cost of area / speed / cycles). No build launched, no repo or plan file edited. Tags: [M] read by me today from the named artifact, [L] measured by the named lane, [I] inferred, [P] predicted. Not measured by me: any new STA, GRT or route.

## 0. Answer in eight lines
1. [M] Every KV row that moves geometry dies at the same place, and it is not geometry: the flat reset tree / landing raw-branch / tap identities. KV-ROUTE spread (12-04 06:40, reset contract), KV-PVSTRIP gates 1-9 (collector root, then rst_rl_555 literal predecessor), KV-DIEPLAN gates 1-29 (COMPOSEDROP 936 -> 658 -> 33, tap clk_t16 207.7 um > tol 200, hgi_v2 rst_rl_374/375 "0 NEW relay of that identity"). Three lanes each port the same LANDING-VOTE remap privately. Fix it once (S1) or every later row pays again.
2. [I] HGI's long pole is the column tiles, not the strips and not the die row: E strip is signed (CLK-REBAL kit_rep2, TT 44.84, auto-exported 00:45), W strip routes DRC 0; but the odd tile is NOT SIGNED (FF hold -222 ps), ea failed GRT-0228, ec sits at TT -241 ps, and hold pads cost the even tiles TT -711..-813 (KV-EVEN/NETAPPLY).
3. [M] KV-DIEPLAN gates 26 and 29 use west strip 103.68 um, which KV-GRID measured as failing (GRT 26,354 overflow, 23:31). Only gate28 (112.32 W / 103.68 E) matches built strips.
4. [M] The die row grows only the two hgi columns. HG (12 types, 32 instances, columns x 2013.12 and 8009.28) and PV get nothing, so two more whole-die replans are queued behind this one. Put all growth in one row (S2).
5. [M] HG is not covered by any construction lane and its flat kits still run at GRT overflow 128k-392k and CTS setup -125..-1138 ps (TYPE-STATUS 01:41).
6. [M] PC and hub_Wi are not floorplan problems: CLK-REBAL census = NOT-FIXABLE-BY-SKEW (pc_v1 M0 -1102 ps, 7,176 endpoints; hub_Wi M0 -1686 ps, 23,714 endpoints). They need registers at hard-core faces and fan-out replication (S6, S7).
7. [L] Reg -> hard-macro reset hold must never be padded on data: west strip 397 pads took TT +149.6 -> -289.2. Use sink-group latency (proven on E) or a half-cycle launch.
8. [M] KV-PERIOD is content, not physics: fixed on main (cbd0b0125d6, T 293439) but the live tree has no boot image/dcal content and KV-PUB-R9 gate1 sits "verdict none" since 12-04 22:23 with no action.

## 1. Die structure as bound (live plan_row_REFLOOR-KV.json, tree kv_r6_refloor_1204) [M]
- Die 11404.8 x 27043.2 um (KV-GRID's posts quote 11076.48: stale). 16 rows x 1520.64, mirror-symmetric columns: phy 864 | pc 1149.12 | hg 1278.72 (+hub_Wo) | hgi 1278.72 (+hub_Wi, io_cor) | pv 1080 + pv 1080 (+hub_C 2160, sys_c) | hgi (+hub_Ei) | hg (+hub_Eo) | pc | phy. All abutted, slack 0.
- Types / instances: hg 12/32, hgi 11/32, pc 24/32, pv 31/31 (one pv outline is 2160 wide), hubs 5/5, phy 2/32, io 4, sys 3, hroot 1/4.
- kv3_hgi: 16 head cores + 2 hard landings (kv_cland_w1560 i_ectl, kv_cland_w1057 ft6), 4 ft slots, 18 taps + 15 added, 6 landing raw branches (3-4 stages each) hanging off numbered reset relays (base rst_rl_331).
- kv3_hg: 28 cores (16 head + 4 ectlk + 4 astk ...), 18 raw branches, 112 added taps. No hard landing macro.
- kv3_pc: 8 cores (pcc/pcf), 0 ft slots, 16 raw branches, 74 added taps. kv3_hub_Wi: 21 hard cores, 32 ft slots, 49 raw branches (up to 7 stages), 197 added taps.
- Clock: common 250 +- 40 ps insertion per type; landing macro lib carries min/max_clock_tree_path 242-301 ps TT (kv_cland_w1560 tt.lib).

## 2. Where closure fails by construction, per class
- HGI (11 types). [L] No area or track shortage (cells 3.6 pct, GRT use 10.6-10.9 pct; KV-FLOORPLAN-REVIEW). Flat form fails in detailed route at the landing exit (hgi_v2: 91 pct of 28,698 markers in one 80 um window). Composed form fails today on timing of its pieces: odd tile FF hold -222 ps (REP-KV2 calls it a seam model artifact; unproven at a real seam), even tiles GRT-0228 3380 > 3300 at gcell (128,1152) and TT -241 ps, internal hold 1,895-3,232 endpoints at -216..-325 ps before pads (NETAPPLY 19:12). Strips: reg -> macro reset hold, E -57 ps, W -149 ps.
- HG (12 types). [M] Same heads plus ectlk/astk cores; flat only. grt_overflow 127,942-392,003, cts_setup -124.7 (v1p5), -394.9 (v1p4), -1137.9 (v1p2). CLK-REBAL: hg_v1p2 GATE-LIMITED (M0 -160.2, gated_leaf -144.8, theory_inst +12.1): its clock gates force leaf sharing that skew cannot undo. [L] 61 um channel at x 276-337 at 99.7 pct (REFLOOR-KV). No tile set, no strip, no die growth reserved.
- PV (31 types). [L] Real strip shortage: join strip 25.9 um for 1,600-2,000 nets on about 1,000 tracks, edge strip 14.7 um (v8e 23.4 um still 111,877 overflow), pad-RAM gaps 10-13 um. [M] Timing after CTS is skew-fixable (pv, v2, v3, v4, pve all SKEW-FIXABLE-EXCEPT-PORT-PAIRS, theory +7..+11 ps), so PV is routing plus the join bus; the -336/-384 ps GRT estimates on v3/v4 are detour, [I].
- PC (24 types). [M] pc_v1 r877307f5d census, 35,219 failing pairs in 129 name classes: slg.sel_q -> bcdc fifo mem 13,275 pairs worst -600; hsl static r/n -> pick 7,605 pairs -501..-584; boundary and landing registers -> kvpc hard-core pins (bin_i_phy -> kvpc/pi 594 at -782, lpad idpc -> kvpc/pc 66 at -1144, d_slg_o_pc -> kvpc_f/i_grp 33 at -517); hbm_rn reset fan-out about 820 pairs -511..-519; boot test phase 64 pairs -861..-895. theory_inst -853: no clock or placement trick closes it.
- Hubs (5 types, 5 instances). [M] hub_Wi worst classes are hard core <-> hard core and core <-> boundary with no register between: cdc_ci u_rx rempty -> rd -1728 (read handshake closed combinationally outside the core), core_prompt faults -> guard physical_faults -1338..-1559, cdc_ci ox rdata -> fpr 576 at -1000, fpw -> cdc_ci wdata 1,394 at -974, prompt records -> bout 548 at -870. unfix_proven 27. hub_Wo -564, hub_Eo -110 at CTS; hub_C still in floorplan.

## 3. Proposed structural changes (ordered by types closed per effort)

### S1. Make the reset / landing-branch / tap contract derived, not remapped
- Change: (a) landing raw branches and collector tree are regenerated from the re-solved reset tree in row_gate normalize (one shared pass, replacing three private LANDING-VOTE ports); (b) structurally, each landing gets a private fixed-depth reset chain from the type reset root (declared depth, pad stages, +1 cycle already approved) so a core move cannot change its depth or its "literal predecessor"; (c) added_taps renumbering becomes an automatic declared drop for any type whose geometry a row moves.
- Unblocks: every KV geometry row (hgi 11, hg 12, pv 31 types). It is the gating item for S2-S5.
- Evidence: line 0.1 [M]; KV-PVSTRIP 03:35 shows the root moves only when two moves combine, i.e. the contract is an artifact of solve order, not of design.
- Cost: tool work, about 1 lane-day; +1 reset cycle on landings. Risk: release-offset tables change, so latency re-proof per type (the row already re-derives lanes).
- First probe: rerun KV-DIEPLAN gate28 and KV-PVSTRIP gate7 inputs with the shared pass; pass = both reach bind with 0 EMIT.

### S2. One die replan carrying all growth
- Change: extend rows_kv_hgstrip.py columns from ^kv3_hgi to hgi + hg + pv in the same event. hgi: 112.32 W + 103.68 E (measured strips). hg: reserve the same 216 um per type now (empty strip is harmless; no hg type is signed on this plan). pv: +51.84 um on each outer edge of the pv pair (edge strip 14.7 -> 66.5 um, above the review's 60.48 um floor) instead of KV-PVSTRIP stealing 38.88 um inside the outline.
- Die: 11404.8 -> about 12460 um wide (+432 hgi, +432 hg, +207 pv = +9.4 pct). Pre-approved.
- Unblocks: hgi 11, enables hg 12 and the 8 FLOORPLAN-class pv types without a second and third replan (KV-GRID estimated 3-5 days per replan; the lane took about 1 day so far).
- Cost / risk: [M] the current row already adds 420 lane cycles and takes ft slots 5 -> 8, 6 -> 9, 7 -> 10; more columns add more. The pv double-wide type (2160) and hub_C/sys_c span both pv columns, which the row's "one range per column" self-gate does not handle yet [I].
- First probe: gate28 with KV_HGSTRIP_TYPES widened, report-only; read hops_over_final, lanes_cycles_added_total, violations.

### S3. HGI: close the tiles, with clock-side hold only
- Change: (a) ban data hold pads on reg -> hard-macro and reg -> core-pin endpoints in tiles and strips; use TOOL-SINKLAT groups (E strip: -57.2 -> closed, TT cost 10.8 ps vs 39.2 ps for pads) with OT_SINKLAT_CELL=BUFx4 for finer steps; (b) parallel form: half-cycle launch (negedge flop or lockup latch) for the reset relays that feed macro rst_n/rst_xn, which gives about 416 ps hold margin by construction and removes the pair-skew INFO 203/179; (c) the single port pair rel_i -> rl0 (-21.4 ps FF) gets two data delay cells: it is one zero-logic bit, so the 6x TT cost is harmless there; (d) even tiles: before more pads, classify the 1,895 / 2,740 hold endpoints by capture kind (read-only STA on the existing 4_cts.odb). If they are register -> head-core pins [I, not verified; TOOL-SINKLAT's census found no such class elsewhere], one sink group on the prE rank replaces 2,444-3,589 pads.
- Also check [I]: whether kit CTS balances macro insertion from the lib's clock_tree_path. Macro capture FF 291-367 ps vs 202.5 ps reference suggests it does not fully; if off, turning it on is the s12.3 fix for all 74 unmeasured cland masters.
- Unblocks: hgi 11 types (10 unsigned), later hg.
- Cost: clock cells only; W group needs about +150 ps FF (about 4 HB4 stages). Risk: anything that equalises sinks (subtree_balance, tap_balance, die latency tables) cancels the offset; TOOL-SINKLAT fixed only subtree_balance. The upstream relay into the delayed group loses the same hold and needs its own one-bit fix.
- First probes (all on existing kits): W strip kit_w5 with sink_latency rst group +150 FF; ea rerun with OT_GRT_RESID_BINS at the (128,1152) edge after moving the top-band pins; a two-instance o|o seam STA with real routed views to settle whether -222 ps is real. Do not wait for all six pieces to run seam STA.

### S4. HG: same construction, own tiles
- Change: hg column tiles (head column + ectlk/astk block hardened next to its SRAM, review R1) composed with the same strips; clone clock gates per sink group so GATE-LIMITED -144.8 becomes the +12.1 theory value.
- Unblocks: 12 types. Evidence: same heads at same density route DRC 0 as kv3_hgcol_o in 13 min [L]. Cost: new generator variant (gen_hgcol with ectlk/astk content), about 2 lane-days [P]. First probe: place-only of one hg column tile; meanwhile stop counting on the flat hg kits.

### S5. PV: grow, centre, halve the bus
- Change: edge strips from S2; join centring 51.84/51.84 (passes the reset contract alone, KV-PVSTRIP gate6/7); pad-RAM gaps to 34.56 um; JSRC join (+1 cycle). If JSRC stays blocked (split_lane_reference export, PV-JSRC 18:40; gate3 report-only finished 02:08), the fallback is +86.4 um type height = +1,382 um die height, which invalidates the 1520.64-tall hgi tiles and strips, so it must be decided before S2 is applied, not after.
- Unblocks: 31 types (18 unsigned rows in the task census). Effect [P, review]: v8e overflow 111,877 -> under 5,000. First probe: v8e GRT with edge 66.5 + centred join + gaps, no JSRC; falsified above 20k.

### S6. PC: uniform +1 register rank at core faces, replicate fan-out
- Change: one station rank at every kvpc/kvpc_f input bus placed on the pin face; sel_q replicated per bcdc (or the fifo write bus registered); static pick mux pipelined; hbm_rn relayed per hsl (METHODOLOGY 4.2: relay every 405 um). Apply the same depth to ALL 32 pc instances.
- Unblocks: 24 types (20 unsigned). Side effect [I]: the compiler refuses mixed depths (28 D0 + 4 D1, KVT-PC-HSL) and KV-PERIOD's ROM adoption is held on exactly that; uniform depth removes both holds. Cost: +1..+2 cycles, K-go 263 -> 262 per +1 [L]. FRK-PC-BOOT: boot/static are not run-once, so no multicycle shortcut. First probe: pc_v1 place-only with the four changes; pass = worst class above -150 ps.

### S7. Hubs: registered core-to-core interfaces
- Change: output and input register ranks on every host hard-core bus (inside the cores, re-hardened, or wrapper stations within 405 um); cdc_ci read side as registered-read FIFO (RTL); fault collection through 2 relay ranks. +2 cycles on host paths, one instance per type, no token-rate effect [I].
- Unblocks: hub_Wi, Wo, Eo, Ei, C (5). Uncertain: I did not measure core-to-core distances, and TIMING-FUNDAMENTAL lists 420 hub_Wi endpoints UNKNOWN for want of qkd_hr_cdc_ci / ingest_eng netlists. First probe: obtain those two netlists, then place-only.

### S8. Period: ship content with the next event
- Fold the T 293439 boot image + dcal content into the same event as S2 and clear KV-PUB-R9's "verdict none". It blocks no type sign-off, but die co-sim is not meaningful without it.

## 4. Defects in the current approach
- KV-DIEPLAN: (1) gates 26/29 test a west width already measured dead; run only 112.32/103.68. (2) Four variants in parallel on a failure that is identity bookkeeping, not width. (3) The row rewrites flat internals of 15 types (kv3_hgi alone: 6,643 bit sites, 442 xy, 97 islands) and then fails on those same flat reset/tap identities, although the composed type replaces 743 rrelay + 75 rgate with tile-local relays (KV-GRID 19:05). (4) ft station counts change (ft6 7 -> 10) while KV-GRID built the W strip with the "first ft6 rank" of the old count and tiles take 4 ranks each: plan count and composed count must be reconciled before stage 2, else the exactness bench fails [I]. +3 stations for +216 um also exceeds what 405 um reach needs (+1) [I, check refit rounds 229 + 93]. (5) Self-gate "other types byte-identical" contradicts KV-GRID option B, which adds 3 ports + fclk + tap per hgi and a ready-AND / fault-OR in the neighbour [I]. (6) hub_Wi/Ei and io_cor grow as a side effect with no plan for the area. (7) The post file holds only push receipts: no narrative, no gate log.
- KV-GRID: pad ECO on W was predictable from E (HB4 70 ps TT vs 11 ps FF) and cost a cycle; E soft landings (eN, ft0/2/5), bout, E bench and composition are still unbuilt; no composed-level STA is planned though two open hold items (rel_i -> rl0, odd tile -222) can only be settled there; 80 um window gate was never exercised.
- KV-PVSTRIP: nine gates on the reset contract; funds 23.4 um inside the outline when 60 um is needed and area is free.
- KV-EVEN: pads again (TT -711..-813); ea GRT failure has no owner action since 12-04 18:58.
- Fleet: flat hg_v1p2, v1p4, v1p5, hgi_v8, pv, pv_v2, pv_v3e still run on forms the review measured unroutable; they are useful only if someone reads their iteration-5 DRC maps.
- CLASS-OWNERS: 77 of 83 KV rows say owner REFLOOR-KV, class WAITS-FAMILY-ROUTE; pc and hub rows carry no cause class although the census above gives one.

## 5. Not verified
Seam hold between real tiles; even-tile hold endpoint kinds; CTS insertion-delay setting; hg overflow location (first-pass numbers only); pc/hub core distances; JSRC status after 02:08; whether TYPE-STATUS "signed 10" vs the task's 29 any-plan affects which hg/hgi variants still need building.

- 2026-12-15 PST RESULT [FORMG-GEN-PIN -> COORD; cc S81-SVC-HPWL, S81-SVC-STACK13, DIE-QC] Read-only scoping. Nothing modified, nothing launched.

## 1. The pin: how it is set and why (confirmed)
- No one pinned formG by hand. kit_wave.json has no gen_tools_pin and no tools_sha for s81. The pin comes from the automatic bind-follow logic in kit_wave (`rt_tools_fields` -> `bind_rt_follow`, T1 / BIND-PIN-1124 / CARRY-FWD-1125).
- The S81 bind of record (`.../formG/source_s81_formG2g_nonsvc_1203_postbind_1203103800/_postbind/out/bind_tool.json`, written 12-03 12:23) stamps tools_sha ac15acf1d7e8 and the hashes of 20 reset/relay generators.
- Replayed with rt/current ffee479587ad (and with 09783a0f75a0, the scheduler rt now) using rt/current's own kit_wave functions:
  - stamp_diff = reset_tree.py, reset_port_relays.py, relay_depth.py. They changed on 12-06 (bfd6482c272 lane_trees, d97c6adc1a8, c508c536cd8) and 12-09 (60844364ecb, 14925d44a33).
  - BIND-PIN overlay (rt/current + those 3 files at the bind's bytes): REFUSED by `pin_api_gaps` = `bind.py: reset_port_relays.apply_lane_trees` -> KW_BIND_PIN_SKEW. Fallback: the whole bind rt ac15acf1d7e8. carry_pins = None.
  - Spec evidence: rs__t3 spec `tools_rt=.../rt/ac15acf1d7e8, gen_pins=null`. rt_tools.log `pins {} pin_rt ""`. S81-LANE saw the same line on 12-13 (t15).
- So since the first promoted rt that contains bfd6482c272 (12-06 ~07:00), **every S81 formG gen has run entirely on 12-03 tools**. Before that, the generators still matched the stamp, so formG ran on the newest rt.
- **The refusal is a false positive for S81.** bind.py calls apply_lane_trees only under `if t.get("reset",{}).get("lane_trees")` (bind.py:4318). That is a KV-RESET 12-06 feature. The formG plan (plan_s81_formG2g_nonsvc_1203.json, 403 types) has 0 occurrences of `lane_trees`. pin_api_gaps is a static scan and cannot see the guard.
- What un-pinning changes:
  - (i) If the overlay is accepted: S81 runs rt/current with only the 3 bind generators held at the bind's bytes. The bind stays valid (hash-equal to the stamp, so the BIND-GEN-TOOLSKEW hash rule holds).
  - (ii) A forced whole-rt switch without the pin would fail BIND-GEN-TOOLSKEW, or need a rebind (new bind = new bound RTL; not proposed).

## 2. Pinned generator vs rt/current (ac15acf1d7e8 -> ffee479587ad, 2041 commits)
- gen_phys.py: +939/-82. gen_phys import closure (463 modules): 44 new and 87 changed.
- Runner and flow scripts DO reach formG kits:
  - gen/run_kit.sh and verbatim flow files are replaced from rt by kit_flow_refresh. For rs__t3, `flow_refresh_gen` replaced 64 files, run_kit.sh among them.
  - So STAGE1-PROFILE, OVERFLOW-STOP, gp_noconverge (PR #19), failfast_rules (PR #16) and the runner's `stack13.py fixlef` step all reach the kits.
- What does NOT reach them is everything gen_phys **bakes** into kit content: config.mk keys, pdn.tcl, io/pins, macro placement, installed hooks.

(a) stack13 feature:
- stack13.py (new), and the gen_phys call `stack13.wanted(P.layer_budget, env)` -> `stack13.patch(kd, taps_of(P,tn), MAX, pins=planned_pins)` (gen_phys.py:10958).
- `require_signal_m9` -> kit_m9_cap_check at gen.
- physical/common_flow/stack13/*.
- The commits: 158dc283555 and abe6030d927 (12-08), 15c8d8a8f2f (12-14, plan opt-ins stack_layers / require_signal_m9).
- NOTE: stack13 is opt-in on rt/current as well (`OT_GEN_STACK13=1` or plan `layer_budget.stack_layers=13`). The formG plan has `partition_signal_max M7, type_m8_grant enable, die_layers [M8,M9], die_use [clock_spine, pg]`. So even on rt/current, formG kits stay M8 unless the opt-in is given. The pin only makes the explicit opt-in inert (silently).

(b) Gen-baked fixes S81 formG kits silently lack (main ones):
- die_bays: die clock/relay spot reservations by default where the die has a spot list, plus the opt-in macro halo (6f208d558a0, 940ad13ccde, 0d319c939e4, 4964d79afd7).
- pad_keepout opt-in for column kits (81c248d3885).
- kit_advisory (M9 cap + tap group sinks, 15c8d8a8f2f).
- stage_profile K/stage marker.
- ROUTER-DEFAULT-1206 orfs_image written by gen (c194140f14c). No orfs_image in the rs__t3 kit; which router image the formG kits get is UNVERIFIED.
- HEAD-HL9 stale tap-row refusal (e07021ce17e).
- stage_clock_entry_lefs union (565fe1f1b1e).
- native SRAM hook validation (e1cdb4d46c8).
- silent-skip hook check at gen (5adc790751c).
- PIN-NORM / ft_band / clock.htree / core_ck_delay / pin_norm (all opt-in, default off).
- Not in gen, so these reach kits anyway: PR #16 (failfast_rules.py) and PR #19 (gp_noconverge.py), via kit_flow_refresh. The lane confirmed `_segment_rows` in the kit.
- PR #26 is OPEN, not merged. It fixes gen_phys bump pins at the placed macro site and adds the gen_lint bump_pin_at_macro check (KV-HUBC). Once merged it would NOT reach any kit generated on a whole bind rt (S81 ac15, QC 171a).

(c) What would ALTER kit geometry / pins / bind on regeneration:
- Bind: none. The 3 bind generators stay pinned under the overlay. With option (b) below, gen stays ac15.
- Geometry, if S81 moves to rt/current gen:
  - die_bays default reservations: new placement blockages where a spot list exists.
  - stack13 itself: MAX_ROUTING_LAYER M8 -> M9; die M8 reservation stripped (VID1: 5,516 M8 rects); m8_grant.json moved aside; 0.40 um tap/reset pads on M8-M11; M7-strap PG via-stack pads; TECH_LEF/RCX/DRC swapped.
  - bump pins on snapped macros, once PR #26 lands.
  - Opt-in features are inert without plan rows.
- New gen-time REFUSALS that could stop gens that pass today: HEAD-HL9 stale tap rows, stack13 `no pins = refuse`, require_signal_m9, hold_sdc_check, native SRAM hook validation.
- Counted units are NOT regenerated by an rt change. full_input_hash excludes the rt (FLOW-0245); only FAIL/HUNG rows re-arm, which already happens on every rt promotion. So the counted-unit risk exists only if someone relaunches a counted type.

## 3. Blast radius (kit_wave.json + kit_wave_state.json, hub, 12-15)
- s81 item_inputs: 395 in total.
  - 387 bind via the formG bind -> ac15. Of these, **210 have a counted block and 177 are open**.
  - 8 serdes items use SERDES-ECO rebinds with no stamp -> rt/current (they already have stack13).
- counted_blocks s81: 278. 68 of those types are not wave items (other trees / private exports): unaffected.
- Open formG families include:
  - ot_s81sl_leaf 64, col_h9_r1 15, slice_station 15, col_h9_r0_p6 11, dsdv_slice_*_C ~15, col_h9_r2 7, col_h10_* 16, ot_s81sl_kv_leaf 4.
  - **svc_lo_dsdv_svc_rs 7, svc_hi_dsdv_svc_rs 6, svc_hi pvso_entry 2.**
- Private specs on hub with die s81 and the formG tree: 225 on ac15, plus 38 tree_ov on ac15, plus 6 on f50dfab016e6.
- The 43 M8 svc kits (lane 7b) are all in this class.
- Counted units that would change if regenerated: all 210 counted formG units, since every one is an M8-grant kit generated on ac15. If you keep them as counted and do not regenerate them, none change.

## 4. Options
- (a) Re-pin to an rt with stack13 after verifying bind compatibility.
  - A strict hash fit is IMPOSSIBLE: every rt after 12-06 differs from the stamp in the 3 generators, and stack13 landed 12-08.
  - The workable form is (a') **fix the BIND-PIN false positive**: waive the gap `bind.py: reset_port_relays.apply_lane_trees` when the die plan has no `reset.lane_trees` (a small guarded-gap table in `_pin_api_gaps`, fail closed otherwise). S81 (and QC, see 5) then run rt/current with the 3 generators pinned.
  - Gain: all 12 days of gen fixes plus stack13 available.
  - Risk: every open formG gen changes (section 2c) and may meet new gen refusals. That needs a canary: regenerate 3-5 open types across svc / leaf / column / slice with `--goal geom` on the overlay, and diff config.mk, io.tcl / pins.json, macro placement and pdn.tcl against the ac15 kit of the same type.
- (b) **Post-gen stack13 step in the wave.**
  - When `OT_GEN_STACK13=1` (or plan stack_layers=13) and the generated kit has no stack13_kit.json, run rt/current `stack13.py patch K --plan P --type T` before place. The pinned gen writes plan_pins.json, so pads come from the plan pin records, as stack13.patch requires.
  - The runner is refreshed from rt and already carries the stack13 fixlef step. No resynth is needed on a fresh gen (no 1_synth yet). Lane 7c showed this is the identical transformation, and VID1 proved it: M8->M9, die_reservation_removed {M8: 5516}, kit_m9_cap_check OK, m9_reservation_check PASS.
  - Gen otherwise stays ac15: smallest change, no bind or geometry change beyond stack13.
  - Must FAIL CLOSED: an `OT_GEN_STACK13=1` kit without stack13_kit.json after this step is refused, never silently M8. This guard alone stops the class from recurring.
  - Downside: S81 still lacks the other gen fixes in 2b.
- (c) Leave it pinned and patch per kit (today's VID1 path). It does not scale, it depends on each kit's plan of record (rs__t3's c6a83d1c plan is gone fleet-wide), and the inert knob stays a trap.

**Recommendation: (b) now, including the fail-closed guard, for open units that take stack13 (the svc family first). Then (a') as the structural fix after the canary diff, because it also delivers the rest of the gen fixes to S81 and QC.** Do not regenerate the 210 counted units.

Owner decision?
- COORD can decide (b) per open unit: owner 12-08 already adopted stack13, and there are precedents (svc lo_rs__t6, VID1).
- **The owner (or at least an explicit COORD ruling) should decide** whether stack13 becomes the S81 die-wide default for every formG generation. A stack13 kit strips the die M8/M9 reservation, so the S81 die PG / clock spine / reset over those blocks must move to M12-M13 (die_pg_stack13 / die_stack13_grt). The S81 die would then mix 210 counted M8-grant blocks with stack13 blocks. The owner should choose between keeping counted M8 units as-is (mixed die) and regenerating them.
- (a') changes every formG generation, so post it to the owner as information, with the canary result.

## 5. Other dies (same replay)
- **QC (qwen_compute):** bind qwen_compute_qc_r002t_1205_bind_1206014226 is stamped 171a54152144 (12-06 00:11). The same 3 generators differ, the same apply_lane_trees gap refuses the pin, and the fallback is the whole rt 171a. All 16 QC items run on 12-06 gen: no stack13.py, and 39 later gen_phys commits missing (die_bays, HEAD-HL9 guard, PR #26 once merged).
  - QC is not in kit_m9_cap_check's S81/KV scope, so whether QC needs stack13 is a plan question.
  - The gen-fix lag is real either way, and (a') fixes it, provided the QC plan also has no reset.lane_trees. I could not verify this: the QC tree is not on the hub.
- **KV (qwen_kvsys):** all 27 items override the die bind.
  - 23 use KV-HGHI-CLOSURE gate4/bind, which has no stamp -> rt/current.
  - 4 use the c2live fullbind, stamp 11f6dea6835c, 8 generators differ, no fitting rt -> rt/current. No pin; these rows depend on the semantic toolskew accept.
  - KV private specs run on 4b7c77b174e9 with OT_GEN_STACK13=1 (stack13 present).
  - Latent issue: the die-level KV bind (REFLOOR-KV/gate4/bind, no tools_sha) resolves to the whole ac15 rt, so any KV type launched without item_inputs would silently get 12-03 gen.
- **HEAD (s81_head):** no bind -> rt/current. Not affected.
- **HBM:** bind has no stamp -> rt/current. Parked anyway.

Evidence: replay script output (this post); spec `intel2:~/coord/autopilot/private_specs/S81-SVC-STACK13/s81_svc_lo_dsdv_svc_rs__t3_1215201454/{spec.json,rt_tools.log,flow_refresh_gen.log}`; kit `intel3:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-STACK13/svc_lo_dsdv_svc_rs__t3_1215201313/gen/` (MAX_ROUTING_LAYER M8, no stack13_kit.json, run_kit.sh refreshed with the stack13 fixlef line).

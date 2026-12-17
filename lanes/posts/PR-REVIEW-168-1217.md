# PR-REVIEW-168 (Sonnet reviewer) - PR #168 head 030a328cb9aca3232d4ac4e3d952d660ff85d6c7 (verified with gh: OPEN, base 52bb8032af0)

pad_keepout follow-ups F3/F4/F5 (S81-LEAF-OVF). Reviewed code-read + local tests + real OpenROAD routes on epyc7 (image openroad/orfs:asap7lock-ot6). Nothing merged, pushed or commented.

## VERDICT: APPROVE (with 4 non-blocking findings, N1-N4; none changes the default-off behaviour of any pad-keepout kit)

I found no defect that blocks the stated F3/F4/F5 claims. Findings below are gaps in test coverage and one disclosed behaviour change in a shared script.

## What I verified

1. Diff read in full (14 files, +359/-26). All ECO edits are gated on the block property OT_PAD_KEEPOUT_ROUTE (or OT_PAD_ECO=1). A block without the property: the new procs return 0 before creating, listing or destroying anything. Sourcing pad_keepout.tcl in an ECO session only defines procs and sets two variables (no side effects).
2. Default-off: `test_generated_kit_without_the_keepout_is_byte_identical` (4 params) passes; the generated kit is unchanged when the key is absent and the base chain does not source m9stack.tcl. Real route arm `eco_ctl` (block routed without keepout): no OT_PAD_ECO line, no obstruction created, 2 obstructions in edited.odb (the fixture's own). EXCEPTION: hold_eco.sh sed change, see N1.
3. New real-route tests on epyc7: `OT_PAD_ROUTE_IMAGE=openroad/orfs:asap7lock-ot6 pytest test_pad_keepout_route.py`: 9 passed in 184 s (all arms: control, keepout, keepout_noprehook, m9full_control, m9notap_control, m9notap_keepout, m9first_keepout, keepout_twice, 3 ECOs eco_on / eco_off / eco_ctl).
4. Local tests, PR head vs merge-base 52bb8032af0 (same sparse tree, python 3.12): `test_pad_keepout.py test_eco_guard.py test_m9apply.py test_capskew_eco_run.py` 83 passed (base: 73 passed; +10 = the new tests). Wider set (test_hold_eco_auto, test_hold_eco_heartbeat, test_stage2_close, eco2/, test_post_route_drv, closure_loop *hold*/*eco*): identical 21 failed / 323 passed on both head and base (pre-existing, caused by my reduced checkout: physical/die_plan not extracted because of the 2 GB rule). physloop/tests need hotspot_census (not in my tree): physloop/actions/test_eco_reroute*.py and physloop tests NOT run - unverified.

## Mutation checks (I applied each mutant myself on a copy, ran, restored)

Real-route mutants (epyc7, only the touched test, all RED as required):
- R1 = M14 (delete `ot_pad_keepout_remove` at the top of `ot_pad_keepout`): `test_f3_...` RED (92 vs 46 tagged). GREEN restored.
- R2 = reverse-order mutant (`again` re-lay after m9stack disabled, `if False else ""`): `test_f4_...` RED (taps hit).
- R3 `ot_pad_eco_end` made a no-op: `test_f5` RED (keepouts left in edited.odb).
- R4 `ot_pad_eco_wanted` always 0: `test_f5` RED.
- R5 eco_reroute.tcl `ot_pad_eco_begin` deleted: `test_f5` RED.
- R6 block property creation deleted: `test_f5` RED.

Unit/static mutants (local, tests = pad_keepout, eco_guard, eco2, capskew, m9apply):
- M1 `_hook_sources` returns False: RED. M2 `again` always empty: RED. M3 drop ROUTE property create: RED (fake-db test).
- M6/M7 eco_reroute.tcl begin/end deleted: RED. M8/M9 eco2 end/begin: RED. M10/M11 eco_drt_guard end/begin: RED. M12 hei begin deleted: RED. M13/M14 hold_eco.tcl end/begin: RED (all via the static ordering test). M15 hold_eco.sh sed reverted (both scans): RED.
- UNGUARDED (green): M4 `ot_pad_eco_end` no-op and M5 `wanted`=0 are caught only by the real-route test (not by unit tests; fine, but they are skipped without an image); M16 hold_eco.sh drop of the `OT_PAD_ECO` passthrough, M17 eco2.py copy of pad_keepout.tcl, M18 eco2_run.sh copy, M19 eco_reroute.py copy (`shutil.copy2(... pad_keepout.tcl ...)`), M20 capskew_eco_run.py `/padko` mount + `OT_PAD_KEEPOUT_TCL`: ALL GREEN, i.e. no test pins them (see N2).
- R7 (extra): deleting the pre-removal does not turn f4 red (expected: m9stack destroys the first call's obstructions between the two calls; f3 owns that guard).
Total mutants run: 27 (6 real-route, 21 unit/static).

## F5 ECO-flow analysis (question 2)

Scripts changed: hold_eco.tcl (+hold_eco.sh), physloop/actions/eco_reroute.tcl(+.py), eco2/eco2_session.tcl (+eco2.py, eco2_run.sh), post_route_drv/eco_drt_guard.tcl (used by capskew_eco_route, fwd_reconnect_eco, serdes_arm/route, hold_eco_internal_route), hold_eco_internal_route.tcl (GRT), capskew_eco_run.py (mount).
- Add/remove placement: hold_eco.tcl begin (~l.218, before repair/GRT) / end (l.455, after the DRT, M6-stub and face-pin removal, before filler and the only `write_db 6_final.odb` at l.488). eco_reroute.tcl begin before its GRT, end after DRT before the open/kept accounting and write. eco2: begin before each round's GRT, end right after DRT (before the open / kept_lost / kept_changed accounting and before every `write_db` incl. the mid-round one before RCX). eco_drt_guard: begin/end around the guarded `detailed_route`. I found no `write_db` between a begin and its end in any of them (checked by grep, all five scripts).
- Leftover keepout in a saved db: error paths (`exit 3` freeze_rejected, `error` after DRT failure, OT_ECO2 REJECTED, open-net error) all leave the script without a write, so a crash cannot save keepouts. Retry/resume: the hei checkpoint `hei_grt.odb` DOES carry the keepouts (documented in the PR); a resumed run lays again (idempotent) and removes before `hei_routed.odb`. See N3 for the one way a leftover can still be written.
- kept/frozen accounting: obstructions are not wires; `keep_sig`, `kept_lost`, `kept_changed`, clk_freeze snapshots/asserts compare wires/nets only (grep: no obstruction use in clk_freeze/hold_eco/eco2 accounting). The real ECO test (13 nets re-routed on M8-M9) shows 0 DRT violations and the fixture's own obstructions preserved.
- Can the keepout block the ECO's own required path? In the same way the original route was blocked (same windows, same layers M8/M9): nets that must repair cross the same free tracks. ECO-inserted cell pins are M1-M3, below the M8/M9 keepouts. DRT-0255: not seen in the fixture (0 DRVs); a real-leaf ECO that needs M8/M9 through a pad window would come back as an open net (the sessions fail closed on open ripped nets / DRC), not as a silent hit. Real-leaf behaviour UNVERIFIED (the PR says the same).
- Sign-off seed copy: the ECO outputs (6_final.odb, edited.odb, 5_2_route.odb, hei_routed.odb) are written after `end` in every covered path, and the real test asserts 0 tagged obstructions in edited.odb. The ORFS stage re-runs and prd/eco_loop keep the kit's own PRE_GLOBAL_ROUTE chain + POST_DETAIL removal + prehook (code-read via prd_mk.sh:208-212; not run: UNVERIFIED, as the PR states).

## Findings

N1 (low, disclosed, default-off impact). hold_eco.sh sed now matches `override export` and `:=`. This changes ECO_PK / ECO_MEG detection for ANY kit with `override export PRE_GLOBAL_ROUTE_TCL/POST_DETAIL_ROUTE_TCL` lines (gen_phys.py:7910 grt_pre_nonport.tcl, :7939 macro_ff_pre_grt.tcl, core_flow.py:294 grt_pre_core.tcl, ...), not only pad-keepout kits. Repro: config with `export PRE_GLOBAL_ROUTE_TCL = /work/a.tcl` plus `override export PRE_GLOBAL_ROUTE_TCL = /work/x_pk.tcl`: old sed prints only a.tcl, new prints both, so ECO_PK flips 0 to 1 for a kit whose hook name ends _pk.tcl. The PR body discloses it ("intended fix") but the "kits without the key are unaffected" sentence is therefore not strictly true for hold_eco. Suggest: owner/COORD acknowledges, or split into its own PR. Not blocking (my grep finds macro_edge_via_guard only in hold_eco.tcl and grt183_resume.tcl, so the practical blast radius is small).

N2 (low, test gap). Real ECO routing is exercised only for eco_reroute.tcl. hold_eco, eco2, eco_drt_guard, hei and capskew have regex/ordering tests only, and the staging glue (eco2.py/eco2_run.sh copy of pad_keepout.tcl, eco_reroute.py copy, capskew mount, hold_eco.sh OT_PAD_ECO forwarding: mutants M16-M20) is pinned by nothing. If a staging copy is lost, the only symptom is the `OT_PAD_ECO WARNING ... does NOT keep the pads free` log line, which no gate reads. Suggest a one-line test each (assert the string in the file list / the -e flag), or make that WARNING fail closed for sessions that will write a db.

N3 (low, edge). In eco_drt_guard `ot_edg_pad end` and in the other fallback branches, when pad_keepout.tcl is missing but the db already holds tagged keepouts (the hei resume from `hei_grt.odb`, or a db saved by a failed/partial session), the session only prints the WARNING, routes with the keepouts and WRITES them into the output db (hei_routed.odb), while the message claims only "does NOT keep the pads free". Wording is misleading and the leftover reaches downstream. Suggest: in the no-procs branch, if any obstruction carries OT_PAD_KEEPOUT, `error` instead of warn (cheap, fail closed).

N4 (info). Unmeasured: each ECO session / each eco2 round destroys and re-creates ~187k obstructions on a real leaf (stated in the PR). Also GRT guides of capskew / serdes_arm / fwd_reconnect (guided.odb made earlier without keepout) are followed by a DRT with the keepout; mismatch is plausible but unproven either way. `OT_PAD_ECO=1` on a block without the property also creates the property in that block (side effect persists to the delivered db; harmless but worth a line).

## Not run / unverified
- physloop pytest suite and the full tools/die_plan suite (checkout trimmed to 600 MB, physical/die_plan 3.4 GB not extracted): unverified.
- hold_eco.tcl, eco2, hei, capskew, fwd_reconnect, serdes_arm, prd/eco_loop with a real route: not run (heavy / need kits).
- Real-leaf ot_s81sl_leaf__t15 behaviour and performance: not run.

Artifacts: epyc7:/srv/opentallas-scratch2/claude/REVIEW-168/ (removed at the end); local review dir removed.

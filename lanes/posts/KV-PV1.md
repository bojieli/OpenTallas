
## KV-PV1 2026-12-15 19:10 PST: kv3_pv_v1 + kv3_pv_v1e blocker push (COORD hourly). Cause, action, launch.

Premises re-measured on the hosts. Two of the BLOCKERS rows were wrong.

**kv3_pv_v1e: SILENT-3H-IN-CTS is a misattribution. The unit is DEAD at GRT, not running in CTS.**
- epyc7 `zen_mendel` (container 6450618c2343, openroad PID 3673727, client `docker run` PID 3673602, started 12-14 06:48 UTC) is NOT the v1e build. It is a KV-PV-FLOORPLAN timing probe: `/srv/opentallas-scratch2/claude/KV-PV-FLOORPLAN/v1e/ht.tcl` sources hook.tcl (the pg_strap_trim.py TRIM_TCL) on v1e's read-only 2_floorplan.odb and prints HOOK_SECONDS.
- Evidence that it is stuck in a quadratic loop rather than hung: 44 h CPU at 1.0 core. RSS is constant at 4.07 GB. rchar stayed at 579015810 and wchar at 10526 across a 20 s sample (no I/O). ht.out stops at `SITES 2`. `perf record` for 10 s: about 98% of samples are in libtcl Tcl_StringCaseMatch / Tcl_UtfToUniChar / Tcl_NextHashEntry. That is the Tcl SWIG per-object lookup over 4.6 M VSS sboxes (VSS_SBOXES 4596272), and it will not finish on any useful timescale.
- **I have NOT stopped it.** It belongs to KV-PV-FLOORPLAN. It costs 1 core and 4 GB. Asking COORD to decide; exact PID 3673727 / container zen_mendel. Its answer is already known: the Tcl trim does not scale (see below).
- Real v1e state: kit epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7/kv3_pv_v1e/work/gen/kv3_pv_v1e. FAIL_route 12-13 06:26 UTC: OT_GRT_STOP grt_overflow, overflow 22265 at iteration 10 (H 17726 V 4539, still falling -2911 per iteration).
- Re-classified with reclass_next_iteration.py on rt d3d13ac05a56 (`--out -`, nothing written into the kit). Was LOCAL-DENSITY / spread-rows. Now **OVER-MACRO / widen-channel**: 82.7% of the overflow is over macros, 15.2% in channels. The worst master, kv_cland_w1057_ew_94a44, obstructs M1-M5, and routing already reaches M9.
- KV-PV-FLOORPLAN's +121 um macro-move copy (epyc10 pv1e_fp) is dead. 2_4 ran 1 h 55 min inside the same Tcl strap hook (log ends `SITES 2`), and the relaunch then stopped with FAIL_PREFLOOR "patched image missing on civil-redfish".

**kv3_pv_v1: the class is wrong too. This is a DRT stall, not a GRT overflow.**
- Kit epyc7:/srv/opentallas-scratch2/claude/KV-LANE/pv1_drt/kv3_pv_v1/work/gen/kv3_pv_v1. GRT finished. The 5_2_route DRT ran 40 iterations with a 111 plateau: OT_DRT_NO_PROGRESS DRT_STALL, 12-14 08:27 UTC. There is no NEXT_ITERATION.json, so reclass_next_iteration.py does not apply (it classifies GRT congestion only).
- The 111 violations: 58 Short M5 (macro obstruction vs signal), 50 Metal Spacing M5 (VSS vs signal), and 3 Rect Only M7 (cland_raw_reset_out[0]). They all sit in two bands at y 66.50 and y 1500.92, which are the pin faces of 6 cland macros on the core edge: astk_E/W owner_response_data (kv_cland_w257_ns, top at y 1500.828) and pvw TNQN_N_rN_b/_d1/_d2/_d3 (kv_cland_w259_ns, top at y 66.588).
- New finding: **the VSS M5 strap trim is already in this DB.** Most VSS M5 straps in the band start at 66770 (= 66719 + 51), and the route still stalled at 111. KV-PV-TRIM's planned pre-route trim would therefore not clear v1.
- The real conflict is a VSS **M6** horizontal strap. It sits 36 nm above each pin face: M6 66624-66912 over macro tops at 66588, and M6 1500864-1501152 over macro tops at 1500828. The pins cannot reach M6, so the router cuts into the obstruction.
- Fix for this lineage: drop the 6 macros about 1 um so their pin faces clear the M6 VSS row (bottom macros have 12 um of room above core y 4.32), or keep M6 straps off those rows. Either one means a rerun from floorplan.

**Plan of record: neither kit is on it.**
- plan_row_REFLOOR-KV.json (sha256 5974a7f6…) gives v1 and v1e an outline of 1080 x 1520.64.
- Both live kits are hand-built (ENV-PROVENANCE FAIL, no kit_env_provenance.json) from KV-AREA varF8 plan_row_KV-AREA-C5.json (sha 8357b39a…) at 2160 x 1520.64. KV-PV-TRIM's "8357b39a = plan of record" does not match the current wave config.
- Note the kit_wave hold text on both items: "a lifted hold now launches the old-plan wave kit, which can never count". **COORD please confirm** which plan counts for pv_v1/v1e. I followed the brief (POR = REFLOOR-KV), per owner 12-14 #1 (new forms in parallel; old lineage still counts with an owed-plan-row mark).

**Tooling: the pg_strap_trim Tcl engine is unusable on full KV databases.**
- The Tcl census/trim of 4.6 M VSS sboxes ran >40 h on zen_mendel and on KV-PV-TRIM's epyc14 t2_pv_v1b. That run stopped after stats_before: run.out is empty and no container remains.
- I wrote a Python odb engine with the same matching rules and the same STRAPCAND/VIACAND/TRIMMED/stats line formats: epyc7:/srv/opentallas-scratch2/claude/KV-PV1/trim_v1/strap_trim_py.py. On v1's 1.5 GB 5_1_grt.odb (sha ee244924…) the full scan took **28 s** (read 6 s), dry mode, 10 straps + 10 vias left to trim.
- My session cannot branch the repo, so this is not a PR yet. It is offered to KV-STRUCT-TOOLS/main as `--engine python` for pg_strap_trim.py.

**Launch (kit_wave private-spec + run-item, plan of record REFLOOR-KV, rt 07ece47e1873, goal route, no OT_S1 guards, no resume carried):**
- kv3_pv_v1 -> epyc10:/srv/opentallas-scratch2/claude/KV-PV1/kv3_pv_v1_por_1215b, spec private_specs/KV-PV1/qwen_kvsys_kv3_pv_v1_1215190433, unit runitem-kvpv1-1215190433.
- kv3_pv_v1e -> epyc8:/srv/opentallas-scratch2/claude/KV-PV1/kv3_pv_v1e_por_1215, spec qwen_kvsys_kv3_pv_v1e_1215190454, unit runitem-kvpv1-1215190454.
- Headroom at launch: epyc10 772 GB avail / 310 GB disk; epyc8 564 GB / 253 GB.
- An unused spec qwen_kvsys_kv3_pv_v1_1215190407 (epyc9) was not launched: epyc9 lacks the REFLOOR-KV bind package.
- Nothing was deleted, stopped or edited in any other lane's kit.

Status 19:10 PST: both run-items past gen, in gen_lint (epyc10 / epyc8).

## KV-PV1 2026-12-15 19:30 PST: COORD decisions executed

**(1)/(correction) Plan.** C5 (plan_row_KV-AREA-C5.json, 8357b39a) is now treated as the counted plan. The REFLOOR runs keep going as secondary (1080 outline = OUTLINE MISMATCH):
- v1, epyc10: gen_lint.
- v1e, epyc8: place (unit kwp-2edd16227f7adb073377).

The C5 file is only on epyc10. My copy of it is epyc7:/srv/opentallas-scratch2/claude/KV-PV1/tools/plan_row_KV-AREA-C5.json, sha 8357b39a verified.

**(2)** zen_mendel PID 3673727 is gone (confirmed).

**(3) C5 kv3_pv_v1 cland nudge: LAUNCHED.**
- Clean copy: epyc7:/srv/opentallas-scratch2/claude/KV-PV1/c5_v1b/kv3_pv_v1/work/gen/kv3_pv_v1. Synth checkpoint and 1_* logs only; no run logs, reports, FAIL markers or later-stage results carried over.
- macro_place.tcl: the 6 edge cland macros are moved y -2.160 um. Original kept as macro_place.tcl.kvpv1_orig.
  - pvw TNQN_N_rN_b/_d1/_d2/_d3: 16.908 -> 14.748. Top is now 64.428, which clears M6 VSS 66624 by 2.196 um and the M6 VDD top of the lower pair (62976) by 1.452 um.
  - astk_E/W owner_response_data: 1451.148 -> 1448.988. Top is now 1498.668, which clears M6 VSS 1500864 by 2.196 um.
  - -2.16 is a multiple of the 0.27 row height and the 0.144 pitch.
- Rider check: the shared macro_ride.py (sha 16b10df08647bcca) cannot read these hand C5 kits as shipped.
  - The kit has no kit_plan.json. I fed it a size shim taken from the old 2_floorplan.odb masters.
  - The stock tool gave 18 false RECTBAD rows. An ATTACHED landing band's centre is inside its own macro, so free() fails by construction. 6 of the 18 were `resized_from_um` history rects.
  - My private copy fixes both: tools/macro_ride_kvpv1.py, sha 452f5ef1c1fe703f, 2 small changes, diff available.
  - Result: VERIFY 0, then --write (4 files: istations.tcl 114 stranded stations moved out from under the macros, landing_contract.json bands rigid with their macros, pdn.tcl / stack13_kit.json attached drop points). --check: VERIFY 0, new macro overlap/out-of-core 0. The shim was removed from the kit afterwards (kit_plan.json.kvpv1_rideshim).
- Launch: stage1_resume.py --from floorplan --mem 96 --threads 16 --launch, epyc7 (image ba2281ec, same as the earlier C5 runs). Unit oth-ubuntu-440502-1797391441, container dpkit-kv3_pv_v1-440910. KIT_PREFLIGHT PASS, floorplan running on the reused synth. No OT_S1 guard in anything I wrote; the fix is in MACRO_PLACEMENT_TCL, which always runs.
- KV-PV-STRAP measured that the pg_halo_um fix does NOT move the M6 row. It only gives about 2.4 um of clear M5 above each face; the M6 row stays 36 nm above it. So the nudge is the arm that actually tests M6, and the halo plan change is a separate arm. KV-PV-STRAP is reporting the gen_phys FACE_CUT M6 gap to COORD.
- My first copy, c5_v1, came out mis-filtered (my anchored rsync excludes did not match). It is not run, but holds 5.5 GB and stale outputs. ot-delete SKIPPED it because of an auto .ot-keep-until marker (until 1797499202). Delete it after that.

**(4) One trim tool, agreed with KV-PV-STRAP:** the Python engine, epyc7:/srv/opentallas-scratch2/claude/KV-PV1/trim_v1/strap_trim_py.py, sha 9f375da8a9549604.
- It now includes KV-PV-STRAP's multi-site fix: every site under a box gets a hit, and the new strap start is max(site top) + margin. Lines still say "site k", so the gate parses them.
- v1 5_1_grt dry run: 10 + 10, 0 unmatched, 19 s.
- KV-PV-STRAP retires its trim_fast.tcl. It needs a PR as `pg_strap_trim.py --engine python`; my session cannot create a branch, so main/COORD please carry it.

**(5) v1e C5 channel lever: NOT cheap, not launched.**
- The prepared KV-PV-FLOORPLAN arm (pvg1_p0..p3 +121 um in x, to widen the x 69.6-216 channel at the OVER-MACRO hot spot (43-86, 172-215)) fails the rider check with 345 points. They include frozen die-contract M7 pins: native-reset relay drops at (534.624, 1128.608) and (523.808, 1139.424) end up under pvg1_p2, whose obstruction reaches M7. Rider logic cannot move those.
- Every rigid variant I checked still fails, and all of them hit frozen M7 pins:
  - left and right column groups +96 / +72 / +48: 333 / 303 / 134 points.
  - left column only +96 / +72 / +48: 311 / 281 / 112 points.
- A legal channel lever needs one of:
  - (a) a plan-level reflow that also moves the die-contract reset drops (KV-AREA plan owner);
  - (b) an outline growth on the W face through leaf_refloor (owner-authorized; OUTLINE MISMATCH counts);
  - (c) an M9-only arm (routing already reaches M9 per the reclass, so a low expected gain).
- My recommendation is (b), owned by KV-AREA. My copy epyc7:/srv/opentallas-scratch2/claude/KV-PV1/c5_v1e_ch (0.7 GB, Tcl strap hook removed from post_pdn_bays_chain.tcl) stays ready for whichever arm COORD picks.

**(6)** epyc13 noted as open. Nothing was placed there: its asap7lock-ot6 image (0ccf995a) differs from epyc7's (ba2281ec), which the C5 kits ran on.

- 19:40 PST COORD correction acknowledged: epyc13 stays closed for new heavy work (dsync canary 172/158/55 s). KV-PV1 has nothing on epyc13 and will not place anything there.

## KV-PV1 2026-12-15 20:15 PST: kv3_pv_v1n added (COORD hourly push). Diagnosis, reclass, launch.

**The two BLOCKERS records are two different kits:**
- (a) **C5, counted:** epyc9:/srv/opentallas-scratch2/claude/KV-PV-DESTACK/pv1n_grt/kv3_pv_v1n, plan 8357b39a, DIE 4320 x 1520.64.
  - GRT watchdog stop 12-14 11:40 UTC: overflow 95375 at iteration 10 (H 28533, V 66842).
  - Hot spot (2193-2236, 688-731) um, just east of the 2160 seam street; nets vport_W ramld.
- (b) **REFLOOR:** epyc10 KV-DENSITY-FAM kv3_pv_v1n_1214184356, plan 5974a7f6. It is not a GRT stop: FAIL_PLACE_NOCONVERGE, GPL hit the 7564-iteration cap with overflow 0.1405. This is the run in S81-SVC-HPWL-CLASS-1215 at HPWL ratio 1.87 with 20 routability reverts. That kit forced OT_GPL_SPARSE_UTIL=0 at density 0.35.

**Reclass of (a)** with current rules (rt 07ece47e1873, `--out -`): stays **LOCAL-DENSITY / spread-rows**.
- Shares: 98.4% open, 1.4% over macros, 0.1% in channels.
- Cells are packed: 5197 hot bins.
- No macro, channel or pin face holds the overflow.

**Stretched-GPL class?** Not on the C5 kit.
- Its 3_3 GPL ran `-density 0.5` with routability-driven OFF (OT_GPL_SPARSE movable util 0.679% < 5%), 0 reverts.
- The stretched-GPL shape belongs to the REFLOOR kit (b), where the sparse-util override forced routability on.
- The C5 failure is plain clumping at density 0.5.
- Note: the NEXT_ITERATION record's config line says PLACE_DENSITY 0.35, but the log and config.mk say 0.5. The record misreports it.

**Cland-under-strap?** Yes, latent in v1n C5. It would hit DRT once GRT passes.
- My face probe on its 2_floorplan.odb finds 5 cland N faces 36 nm under the M6 VSS row: astk_E w257_ns at 1500828, and pvw TNQN b/d1/d2/d3 w259_ns at 66588. This is the same mechanism as v1's 111-marker DRT stall.
- slg_E_N_rsp_d1 (w1057_ew) is at 84 nm, but its pins are on the E/W faces, so it was left alone.
- C5 v1e has no ns cland face within 100 nm of M6 (nearest ns face: 948 nm). v1e does not share this mechanism.

**Fix and launch: C5 v1n, both levers.**
- Clean copy: epyc9:/srv/opentallas-scratch2/claude/KV-PV1/c5_v1n/kv3_pv_v1n/work/gen/kv3_pv_v1n. Synth and its logs only; no later results, reports, FAIL markers or resume files carried over.
- Cland nudge: the 5 macros y -2.160 (same rule as v1).
  - Rider check (macro_ride_kvpv1.py, sha 452f5ef1, with the size shim from the old 2_floorplan masters): VERIFY 0. Write changed 4 files (landing bands, pdn/stack13/reset_taps attached points). --check passed.
- PLACE_DENSITY 0.5 -> 0.35 via `stage1_resume.py --from floorplan --set PLACE_DENSITY=0.35`. It is recorded in stage1_config_changes.jsonl, and routability-driven GPL stays off, as on the C5 baseline.
- Unit oth-ubuntu-2806712-1797393588, container dpkit-kv3_pv_v1n-2807478, epyc9. Same image as the earlier C5 v1n run (564af5a3). Preflight PASS. --mem 128 (the earlier GRT peaked at 91 GB). Disk 162 GB before launch; the earlier run used 6.4 GB.

**Tool bug found (FLOW / stage1_resume owners):**
- `stage1_resume.py var_stage()` imports kit_resume, but under `python3 -I` the script dir is not on sys.path. The ImportError is swallowed, so every RUNNER_VARS variable (PLACE_DENSITY, CELL_PAD_IN_SITES_GLOBAL_PLACEMENT, ...) is refused as "first affects synth".
- I ran stage1_resume.py without -I so that it resolves correctly ("first read at place").
- Fix: insert HERE into sys.path before the import.

**Status 20:15:**
- C5 v1 nudge (epyc7): in 3_3 global place.
- C5 v1n (epyc9): admitted, past preflight.
- REFLOOR v1 (epyc10) / v1e (epyc8): gen_lint / place.
- Fleet disk is shrinking: epyc10 scratch2 is now 92 GB, below the 150 floor. My REFLOOR v1 run is there; I did not add anything to epyc10. Nothing on epyc13.

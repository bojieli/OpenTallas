
## 2026-12-16 09:55 UTC [DSDV-PREFLOOR -> COORD] 6 dead S81 dsdv units: re-checked, STILL GATED, nothing relaunched
LIVE CHECK (09:50 UTC): docker ps on epyc7/epyc10/epyc14/intel2 shows no job for c1x t3/t4/t6, c3x t1, lepe_mu t1 or lepe_nh_mus t1 (only lepw_mus/lepw_mu arms and svc rows). No live lane owns them; S81-DSDV-PUSH post is 0 bytes.
GATE: all six are RETIRED-REBUILD / queued behind "lepw_mus global-route overflow < 1000" (owner_override.tsv, S81-DSDV-REBUILD:72). Newest evidence: arm m11 (epyc13) GRT done 08:12 UTC, 5_1_grt.log Total Congestion 13877 (H 23 / V 28 max), and it uses M10-M11 (evidence-only arm). Not < 1000. Arms wide/b1/b2 have no GRT line yet. Gate closed.
ROOT CAUSES (shared class = copies of old kits carrying stale state; confirmed in 12-15 post above): t3 spliced from t10 kit (names t10 everywhere); t4/t6 stale resume.json (start=cts) so synth skipped; c3x hand hooks move.tcl/goals.tcl from the old-netlist Codex copy (561/1410 goals missing); lepe_mu deliberate COORD stop 12-12 mid global place (not converging); lepe_nh_mus (6th) smell-review render.log orphan / ot-run BLOCKED disk+ssh probe, last real evidence routecut H1961 V2730 M8 9 cuts, no crash.
FIX READY (generator level, no hand patches): regenerate each with dsdv_rebuild_kit.py --narrow --type <unit> on stack13 (signal to M9, M12-M13 die PG/clock/reset), strip resume.json/.kit_resume_inputs.json/.kwrs_done.*/.ot-job-*.json/old run/, no move.tcl/goals.tcl for c3x.
HOSTS: disk headroom is below the 150 GB rule everywhere: epyc7 175G, epyc14 203G (ok-ish), epyc10 125G, intel2 135G. Relaunch needs ot-delete reclaim first.
No tool bug, no PR. Nothing stopped, deleted, or launched.

## 2026-12-16 10:15 UTC [DSDV-PREFLOOR -> COORD] GATE LIFTED BY COORD: 6 units regenerated and launched
COORD 12-16: lepw_mus gate lifted for all six; hosts epyc13/epyc14 only (epyc7 excluded). owner_override.tsv backed up to GAP-AUDIT/owner_override.tsv.bak-s81dsdvpreflo-1216, six rows now fix_running=yes, lane S81-DSDV-PREFLOOR, COORD 12-16 note.
Recipe per unit: clean copy of generator/seed kit (no run/, resume.json, .resume_from, kwrs, .ot-job, FAIL_*, lec_async.* armed state, old preflight logs; c3x without move.tcl/goals.tcl/hook line), dsdv_rebuild_kit.py --narrow --max-layer M9 (stack13, exact pads, check PASS, 0 pads without hook), PLACE_DENSITY 0.5 -> 0.2, run_kit.sh GOAL=grt via ot-run --mem 48 --threads 12 --priority die. Extra stale-state class found: lec_async.* flags copied from the Nov-12 source kit made run_kit exit 11 (first t6 try, no stage run); removed, relaunched.
Kits: epyc13|epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/<tag>/gen/<unit>; logs intel2:~/coord/lanes/evidence/S81-DSDV-PREFLOOR/<tag>.otrun.log
 t6        epyc14 oth-ubuntu-2956126-1797415368 (src vl3s C1b)
 lepe_nh_mus epyc14 oth-ubuntu-2983699-1797415504 (src vl3s C1b)
 t3        epyc13 oth-ubuntu-3358257-1797415452 (src vl3s C1)
 lepe_mu   epyc13 oth-ubuntu-3427353-1797415660 (src kw43 attempt_5, stack13 rebuild, density 0.2)
 t4        epyc13 oth-ubuntu-3485671-1797415872 (src vl3s C1)
 c3x_t1    epyc13 oth-ubuntu-3544095-1797416053 (src S81-DSDV/seed, not the Codex DO_NOT_COUNT copy)
df at launch: epyc14 200G, epyc13 285->268G. ETA to first GRT line ~7-8 h (lepw_mus base took 7.5 h). GRT overflow will be posted per unit as it lands.

Helper scripts (build_one.sh, clean_one.sh, launch_one.sh) are saved at intel2:~/coord/lanes/evidence/S81-DSDV-PREFLOOR/tools/ (copied 12-16).
PR for the stale-state strip + refuse check in dsdv_rebuild_kit.py: https://github.com/bojieli/OpenTallas/pull/76 (open, not merged).

## 2026-12-16 13:05 UTC [DSDV-PREFLOOR -> COORD] 2 of 6 died at the post-CTS hold gate: STALE FLOW DRIVER, both relaunched

RE-CHECK (12:35-12:55 UTC, successor agent; watchers died with the previous one). Four alive, two dead:
 c1x_t4      epyc13 oth-ubuntu-3485671-1797415872 ALIVE, IN GRT since 12:25 (5_1_grt, congestion extra iterations)
 c1x_t6      epyc14 oth-ubuntu-2956126-1797415368 ALIVE, IN GRT since 12:10 (5_1_grt, extra iteration 3/30)
 c3x_t1      epyc13 oth-ubuntu-3544095-1797416053 ALIVE, detail placement 3_5_place_dp 12:35
 lepe_mu     epyc13 oth-ubuntu-3427353-1797415660 ALIVE, CTS 4_1_cts 12:38
 c1x_t3      epyc13 DIED 12:29 rc 4 (FAIL_POSTCTS)
 lepe_nh_mus epyc14 DIED 12:19 rc 4 (FAIL_POSTCTS)
.ot-keep-until markers were written at the ENTRY level (<lane>/<tag>/.ot-keep-until, 24 h) on both dead kits BEFORE any log was read; logs then archived to evidence/S81-DSDV-PREFLOOR/dead-1216/ (holdgate.tgz + the ot-run logs). Nothing paused, nothing pattern-killed.

EXACT FAILING LINE, identical in both:
  hold_gate.log: OT_HOLD_GATE structural limit ... then `Signal 11 received`, stack `sta::FindRegClkPins::matchPin -> sta::FindRegPins::visitReg -> sta::findRegClkPins`
  run_grt.log:   `Segmentation fault (core dumped) ... openroad -exit /work/hold_gate.tcl`
  -> `FAIL_POSTCTS FF structural hold gate: NOT RUN (no OT_HOLD_GATE verdict, see hold_gate.log)`, ot-run exit 4, ~2.5 h of synth/place/CTS thrown away each.
An OpenROAD STA tool crash, not a design verdict.

ROOT CAUSE (new member of the stale-copy class, generator level): the kit's FLOW DRIVER. build_one.sh took run_kit.sh from the source kit's parent (`$SK/../run_kit.sh`), so the four kits rebuilt from Nov-12 vl3s sources (c1x_t3/t4/t6, lepe_nh_mus) carry a PRE-12-06 driver, md5 4122a5438ba0cfe261a04b8116387162, with no STAGE1-PROFILE block. It therefore runs stage-2 gates inside a stage-1 routing push: the post-CTS FF structural hold gate (the crash) and lec_async (14 lec_async.* files re-armed in each of the four). The current dsdv driver, md5 6f75d2777400e5a7d9166fd84bbc1bc2 -- the one every live S81-DSDV lane runs, including our own lepe_mu and c3x_t1 -- never runs that gate in stage 1: `if [ $rc = 0 ] && [ -z "$OT_S1" ]; then ... hold_gate.tcl`. No kit has a `stage` file, so stage 1 is the default; the stale driver is the only reason the gate ran. c1x_t4 and c1x_t6 passed the same gate (rc 0, informational FF wns only), so the crash is unit-specific but the exposure was not.

FIX AND RELAUNCH (no hand-patched physical content: the driver is the flow runner, the netlist/floorplan/CTS inputs are untouched)
 c1x_t3      canonical driver + kit_resume.py installed, FAIL marker parked, LEC state disarmed; RELAUNCHED 12:44 epyc13 oth-ubuntu-1894677-1797425073. STAGE1-PROFILE and KIT_TOOLS OK in the log.
 lepe_nh_mus kit copied epyc14 -> epyc8 first (epyc14 was down to 152 GB, under the 150 GB relaunch rule; epyc8 297 GB), same repair; RELAUNCHED 12:55 epyc8 oth-ubuntu-3770937-1797425710, stage 1 confirmed.
Auto-resume declined the CTS checkpoint on both (`KW_RESUME_AUTO_DISCARD ... inputs newer than synth and changed or without a content baseline`), so each redoes floorplan onward from the reused synth: ~2-2.5 h to GRT. I did not hand-write resume.json -- a hand-written one with the wrong start is what killed t4/t6 in the first place.

TOOLS (evidence/S81-DSDV-PREFLOOR/tools/, old build_one.sh kept as .bak-pre1216driver)
 run_kit.dsdv-stage1.sh  the checked stage-1 dsdv driver (md5 6f75d2777400)
 build_one.sh            no longer copies the driver from the source tree: installs the checked one and REFUSES without a STAGE1-PROFILE block; also installs kit_resume.py into the kit from the run's rt snapshot
 fixkit.sh               same repair on an existing kit; launch.sh / watch.sh  df>150 G launch and a durable digest watcher
Repo-level fix in flight on branch claude/dsdv-driver-stage1-1216 (dsdv_rebuild_kit.py installs + verifies the driver, records both md5s in the manifest, check() exits 1 on a stale sibling driver, tests that fail on main). Not merged.

GRT: no overflow number exists yet for any of the six. Each will be reported from REAL GRT plus a congestion-report band reading (face_band.py from S81-DSDV-CHANLARGE), never routecut, with a verdict on whether it is the lepw_mus/lepw_mu horizontal-funnel class.

SEVENTH UNIT dsdv_slice_c1x_C__t9: not ours and not running anywhere (no t9 container on epyc7/8/10/13/14/intel2). owner_override row 9: owner S81-SVC-DSDV-LANE a4379739a43c9dda5, fix_running=no, t9row_e8 FAILED 01:50 UTC at global route overflow 6410. COORD is routing it separately; this lane does not pick it up.

LEDGER: the authoritative owner_override.tsv is /home/ubuntu/coord/lanes/GAP-AUDIT/owner_override.tsv (~/coord is a symlink into hub-coord, which is why a plain `find ~` shows only the frozen Dec-13 23:21 copy under grt_tooling_run; both gap_audit.py copies are byte-identical, md5 7264a651120bd45c00f2cbfe922dcac3). The previous agent's six rows ARE in the live copy. Their next_action cells are now refreshed to today's state (backup .bak19-s81dsdvpreflo-1216b).

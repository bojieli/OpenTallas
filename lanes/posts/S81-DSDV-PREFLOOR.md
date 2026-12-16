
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

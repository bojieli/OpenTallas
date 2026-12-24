# Rules for per-core lanes (COORD 2026-11-05 19:xx). Read this fully before acting.

Project: OpenTallas, ASAP7 five-die closure at 833 ps (1.2 GHz). Dies are S81, HEAD (s81_head), QC (qwen_compute), KV (qwen_kvsys) and HBM. Your job: get ONE hard core signed off and counted.

Shell / git
- FIRST `cd /` in every shell. Your shell starts in the owner's checkout /home/ubuntu/OpenTallas. Never run git or edit files there; a hook blocks mutating git there.
- Work in your own clone or worktree on a fleet host, e.g. `git clone` the central repo intel2:/home/ubuntu/OpenTallas into scratch. Use git -C only on your own trees. No `git add -A`, no force-push, no stash. Commits end with "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>". Push branches named claude/<lane>-1105.
- Disk (COORD 11-06 12:2x): never make a fresh full repo copy (~50 GB each filled epyc4). Use `git clone --filter=blob:none --sparse` + `git sparse-checkout set <dirs you need>`, or a `git worktree add` off a clone you already own. Prefer `git worktree add` off a clone already on that host. A blob:none partial clone must use --sparse and set the sparse dirs BEFORE any checkout; a full checkout of a blob:none clone fetches blobs one by one and wrote 44 GB on epyc4 (12:5x). Delete your own clones/kits when you park unless they hold a result someone must collect.
- main changes only through ROOT-MERGE-46 (the current merge lane): post READY with branch@sha.
- OWNER 11-06 21:2x: "do not wait for them to merge before rebuild." Build any READY fix at once from its branch head on the host with the most free memory and disk (COORD 22:1x: epyc2 scratch3, intel1, intel2 first; epyc5/epyc6 scratch is nearly full, check df); re-sign on the main tag after the merge to count.
- Hosts: intel1, intel2 (= "localhost" in ot-run), epyc2, epyc4, epyc5, epyc6. Use `ssh -n -o ControlPath=none <host>`. ot-run lives on intel2: `~/.local/bin/ot-run` (--status, --hosts, --mem, --threads). Builds go through ot-run. Small probes may run directly in docker with a memory cap. No heavy jobs on localhost.
- Scratch: /srv/opentallas-scratch2/claude/<lane> on any host; root-disk scratch3 is also allowed.
- Kill only exact PIDs/containers you started. Never pkill -f. Never print keys. Never touch ~/.codex, ~/.claude (except your own job tmp), /archive, /home/ubuntu/closed_archive, Codex files or owner VMs. Never delete data you did not create.
- Timestamps: always $(date). Use python3 -I.

Method (OWNER rules)
- Use safe forms, not retries or knob tweaks. After 2 failed attempts on a form, RE-FORM to the conservative OpenROAD form: <=150k cells, util <=0.45, registered faces (in/out flops at the pins). Perf loss is OK.
- Adding cycles at core pins is cheap (compiler + token only). Use it freely, and declare it in the post as "PIN CYCLES".
- RTL changes must be proved: yosys equiv or lock-step bench vs the old RTL, with mutants caught. The kit LEC must be EQUIVALENT, so do not waive differs.
- Late-stage ECO (eco_loop on the routed DB) is OK for understood local near misses.
- Only sign-off blocks; pre-build checks are advisory. Sign-off = TT setup >= 0, FF hold >= 0, DRV/DRC clean, LEC EQUIVALENT. A hold miss that sits only on io ports is NEEDS_PARENT, which counts.
- Counting: the routed DB must be re-signed on a current flow tag (resign.py, PROVENANCE kind:resign with LEC EQUIVALENT). Then post READY-COUNT with the path.
- 2-h rule: a job with a flat log for 2 h is hung. Check that the CPU is busy before stopping it.
- Estimate before you build. If your estimate shows the form cannot close, say so and propose the next form.

Posting
- Append to ~/coord/lanes/COORD-REVIEW-QUEUE.md (branch coord/state) in this format: `- $(date '+%Y-%m-%d %H:%M') PST STATE|READY|READY-COUNT|ASK|RESULT|PARKED [<LANE> -> COORD, <die owner>] ...`, with [CHECKED host path] evidence for every claim.
- Commit with `timeout 280 ~/coord/bin/coord-commit.sh "<lane>: msg" lanes/COORD-REVIEW-QUEUE.md`, then verify on origin/coord/state.
- Post at least every ~60-90 min while builds run.
- ASK only on real forks, and always state a DEFAULT that applies after 30 min.
- Plain short English; no invented jargon.
- When done (counted, or parked with a clear next step), post PARKED/RESULT and return a short report.

## OWNER 19:3x: parallel safe-by-construction versions
For every failing core, run at least 2 versions at the same time: version A (the targeted fix) and version B (safe by construction). B means: registered input AND output faces (pin cycles OK); util <=0.45; <=150k cells (split if larger, proved by equiv/bench); short-reach placement (macro corridors / regions); a reset tree instead of one high-fanout reset. Build them in parallel via ot-run, never one after the other. The first to sign off wins; then stop only your own other containers. Name the kit dirs <core>_vA / <core>_vB so the counter sees both.

## OWNER 11-06 21:5x: conservative fixes + visual layout inspection (ALL lanes)
OWNER verbatim: "it is important to make conservative fixes and visually inspect the layout for all your subagents to remove congestion".
- Every failing core/type gets a CONSERVATIVE version IN PARALLEL with the targeted one:
  - registered faces (flop at every pin, fanout <=8 per face flop);
  - util <=0.40 for cores and <=0.35 for types;
  - <=100-150k cells;
  - signals <=M6;
  - memories on the edge with a fixed channel;
  - feedthrough flops every <=450 um;
  - +1 PIN CYCLE for setup-reach paths;
  - a pipelined local reset tree.
  Performance loss and extra cycles are accepted. Declare added cycles as PIN CYCLES.
- VISUAL CHECK at three points for EVERY build you launch:
  1. after placement (3_place);
  2. after GRT (congestion map);
  3. after route.
  At each point, render PNGs (cell density + GRT congestion/overflow heatmap + macro/pin layout) and LOOK at them with the Read tool on the image.
  - In your post, name every hotspot: location, layer, cause (macro channel, pin clump, station clump, long fanout).
  - Remove a hotspot by a structural change: move logic out of the corridor, spread pins, add a channel, lower util, split the block.
  - Never remove it with router knob retries.
  - Post [CHECKED host path.png] for each render.

### OWNER 11-06 22:0x: bad-smell checklist for every visual check (find AND fix)
OWNER verbatim: "the visual layout checks should also find the fix obvious bad smells in physical design, for example pins on opposite sides, congestions in pins, too narrow channels, long diverged clock paths, etc."
At every visual check (place / GRT / route), look for each smell below. In your post, write SMELLS: <list or none>, with [CHECKED path.png]. Fix each smell structurally before the next stage; never pass it on.
1. Pins on opposite sides: a signal enters on one face and its logic or partner pin sits on the far face, so the wire crosses the block. Fix: move the pins to the side of their logic or partner, mirror the block, or register at the face.
2. Pin clumps: many pins packed on a short edge, causing congestion at the pins. Fix: spread pins along the face (<=50% track use on the pin layer), use two layers, or put the bus over a longer edge.
3. Narrow channels: a gap between macros, or between a macro and the edge, too narrow for the wires that must pass. Fix: widen to the track budget, move the macro, or route around it.
4. Long or diverged clock paths: a clock entry far from its sinks, branches serving sinks far apart (launch and capture on separate long branches), or clock wires over macros. Fix: move the clock entry to the sink centroid, build a local tree per region, or register the crossing.
5. Long single-driver fanout: one driver feeding sinks spread more than 100 um apart. Fix: replicate or register the driver.
6. Crossing data flow: buses crossing each other or doubling back (spaghetti in the flight lines). Fix: reorder pins, block placement or lanes.
7. Logic far from its pins: flops sitting deep in the block, away from the pin they serve. Fix: register at the pin, add region constraints.
8. Density hotspots: local util >0.7 next to empty areas. Fix: spread the logic, add a blockage, or lower util.
9. Macros blocking the pin edge or the clock entry. Fix: move the macro so pins and the clock have a clear path.
10. Feedthrough wires crossing the block with no repeater or flop within 450 um.
Not on this list but obviously wrong? Fix it too.
- NEVER run git reset in the shared ~/coord (KW-FIX-25 11-06): it drops other lanes' commits before they push; 9 commits, 20 queue lines lost on 11-06. Just append, then coord-commit.sh, which merges origin itself.

## COORD 11-07 03:4x: why conservative forms still fail, and what conservative means from now on
Evidence: 82 failed forms from the last 30 h, plus views of opsa_rest, q2nf_qout, q3_vm_core, split3_ctl_rest_1c, n12, hd_spn. All numbers are targets, not gates: only sign-off blocks.
Settings like util 0.40 do not make a form safe. They were often met by making the die bigger, which adds distance and clock depth. Judge a form by what the placed DB shows.

1. COMPACT, NOT EMPTY (corrected 04:4x: low fill alone is not the fault; S81 leaf has real staged feed-through and fails on one macro pin bus, so check where the logic spreads and where overflow sits). Fill = cell area / die area. Seen: opsa 4%, rest_1c 5%, q3vm 6%, qout 14%, with logic in clumps and face flops on far edges. If fill is under about 25%, say why the outline is that large (slot, pin count, or habit) and shrink it, fold it, or split it. Wide buses: use more pin layers or tighter pin pitch, so pin count does not set the outline. Local 0.40 density stays.
2. BUDGET BY DISTANCE AND DEPTH. Before route, take far-pin-to-far-pin distance and stage count from the placed DB, and ps/um from your own routed paths. If a path cannot reach in one cycle, add a stage or a pin cycle along the long side. Pin cycles are cheap. Do not wait for sign-off to find this.
3. SHALLOW CLOCK. Contract target at the core: about 250 ps TT, FF reference 202.5 ps on HBM kits. Of 58 forms with the 202.5 ps reference, the 39 with FF insertion over 300 ps have median FF hold -144 ps; the 19 at or under 300 ps have median -10 ps. In 20 port-dominated forms, hold miss tracks (insertion - reference), correlation 0.93. Sink span sets depth, not flop count: opsa has 5.5k flops and 359 ps; n12 has 26k flops and 259 ps. Root the tree at the sink centroid, do not cross empty area, and keep it out of macro stacks. Read the post-CTS insertion and estimated hold before spending route time.
4. SPLIT HOLD BY WHERE IT STARTS. Read std_min_start in signoff/ff/corner.json. "port" = starts at an input port, the parent's obligation. "other" = any other start, the core's job. "reg" is only a 0/1 flag: it stays 1 when any register-launched path violates. Do not pad port-start misses. Fix "other" with hold ECO on those endpoints. Port-only + setup + DRV + LEC clean = LOCAL_PASS_NEEDS_PARENT, which counts. The in-core tap spread stays a real parent cost, so rule 3 still applies.
5. DRIVE AND WIRE, NOT JUST FANOUT. Fanout <=8 does not catch wire load. 49 of 74 distinct failed results have more than 100 slew violations; single gates reach 186-462 ps. Limit buffered wire length, resize drivers, and replicate high-fanout control in RTL per group.
6. MACROS: size channels from track demand, keep the clock spine outside stacks. Seen on bksel (red channels) and eng_rr_e (700 um double-back, 120 ps tap spread).
7. NAME THE CLASS BEFORE THE NEXT FORM. SPARSE (rules 1-3), DEPTH (logic stages, e.g. n12: no macros, 33 stages), CHANNEL (rule 6), or PORT-ONLY (rule 4, no rebuild). Post "CLASS: ..." with "SMELLS: ...".

## OWNER 11-07 05:1x: pin cycles and redesign, never retries (ALL LANES)
OWNER verbatim: "use pin cycles on the hard cores. never use more place and route retries. queue the untried cores now. move the cores of KV, QC and S81 to critical list. If no conversative forms are running or it is still failed, you should visually inspect the geometry and redesign"
- HARD CORE = PIN CYCLES FIRST. Add cycles at the pins for setup reach and depth, declared in the kit (added_rx_clk_PIN_cycles), proved by LEC/bench, reported for compiler and token rescheduling. Do not hold back to save cycles.
- NO RETRIES. No new place-and-route run of a form whose RTL, pin cycles, macros, outline or clock structure are unchanged: no seeds, knobs, density tweaks or repeat runs. Every new build's post names what changed and which measured problem it fixes. Running builds finish and are read.
- LATE ECO stays only for a real near miss: small, understood, local misses (a few endpoints, a few ps, a small slew count). A large or failing-again ECO is a redesign case.
- NO CONSERVATIVE FORM RUNNING, OR IT FAILED: render place, clock, congestion and route, Read the images, name the geometry problem, and redesign (pins, macro positions, outline/fold/split, clock root and spine, RTL stages). Post "GEOMETRY:" and "REDESIGN:" lines. Do not rebuild before that.

## OWNER 11-07 05:3x: late-stage fixes, one iteration, near misses only (ALL LANES)
OWNER, verbatim: "real near misses should still use late stage fixes, but do not use multiple iterations of late stage fixes and do not use it to fix large misses"
- One late-stage ECO iteration per routed form. If it does not sign off, no second iteration: GEOMETRY + REDESIGN, pin cycles first.
- Near miss, COORD's working numbers: setup/hold worse by no more than 30 ps on no more than 100 endpoints, no more than 20 slew violations, DRC under 50, and the cause understood and local. Above that = large miss: no ECO. Port-only hold needs no ECO; it goes to the parent.
- An iteration already running finishes and is read. Nothing starts after it.

## WAITER-STD-1600 11-20: wait with ot-wait, never pgrep -f
- Never wait with `while pgrep -f ...; do sleep; done`: the waiter matches itself and never ends (181 such shells on the fleet; the lepe proof7 exit 2 went unseen for 16 h). Run `export OT_LANE=<LANE>`, start ot-run (`&`) or ot-push-main, then `ot-wait otrun-$(hostname)-$!` (or `ot-wait <oth- unit>`, or `ot-wait <exact pid> --cmdline <text>`). It exits with the job rc (66 not found, 70 plain pid ended, 71 client killed, 124 timeout). ot-run and ot-push-main write ~/.local/state/ot-status/<name>.json and post DONE/DIED under your lane name themselves.
- FLOW-OPS-1300 item 14 (COORD 11-21): wait with `ot-wait UNIT` or `ot-run --status UNIT` in a run_in_background poll loop (`until ot-run --status U >/dev/null; r=$?; [ $r -ne 75 ] && [ $r -ne 76 ]; do sleep 300; done`; --status exit: job rc when done, 75 running, 76 queued, 71 died, 66 missing). On localhost/rtx-pro `ot-wait` forwards to intel2, where the records live.

## UNSIGNABLE-WATCHDOG 11-21 (FLOW-OPS-0900, COORD ruling; owner-approved cancel rule 11-20): the watchdog cancels
- tools/autopilot/noprog_watchdog.py (noprog.timer on intel2, every 15 min, rt/current) cancels a job that has run >3 h and is measured unable to sign: setup < -300 ps, setup repair flat while still worse than -42 ps, GRT overflow flat over 2 rounds, or a functional bug listed in lanes/UNSIGNABLE-FUNCTIONAL.tsv. Exempt: proofs / private-spec kits, ECOs, hold-only jobs, LEC, HBM.
- Flow: a NOTICE post to the owning lane (unit OT_LANE, else the lane in its /srv/opentallas-scratch*/claude/<lane>/ path, else COORD), then `ot-run --cancel <unit>` 30 min later unless that lane posts `KEEP <unit>` with the reason. Each cancel is recorded in lanes/CANCEL-UNSIGNABLE-1120.tsv and gets a CANCELLED post.
- Never auto-cancelled: s81 leaf t11 (decision: FABLE-FIX-S81-LEAF-R5) and QC slw_su_c (decision: QC-PLAN-R10).
- Pause: COORD commits lanes/UNSIGNABLE-WATCHDOG.off; deleting it resumes. The old NOPROG_UNSIGNABLE_MODE setting is no longer read.
- KILL-RULE-1224 (COORD 12-24): before ending any pid read `ps -o pid,ppid,comm,args -p PID` and end only the exact pid you started. Never end a pid whose comm is `systemd`, and never use the ppid of an orphaned process: on every host that is the user manager, and ending it kills all ot-run jobs of all lanes (epyc10, 12-24 12:38Z, about 30 jobs). No kills by name pattern.
- DISK-1224 (COORD 12-24): no new copies to epyc10 while its scratch2 is below 150 GB free.
- QC-PLAN-OF-RECORD-1224 (COORD 12-24, written by DIE-QC2): the QC die plan of record is now plan_qc_62730cdf.json, sha256 62730cdfa39f0fdadb0eaf02a9e0255d6e2e639776b3c5a99bf8f2469a1db3ff (was 8d92873b…dad60e). Same path on intel2, epyc8 and epyc10: /srv/opentallas-scratch2/claude/QC-PLAN-OF-RECORD/plan_qc_62730cdf.json (read-only, with .sha256). Change vs 8d92873b: 112 strap_r8pad_* ports added to count_straps in 26 types (all proven static, R8PAD-STATIC-PROOF-147.tsv in ~/coord/lanes/evidence/DIE-QC2-CANDIDATE9/), the grid-snapped rs_s0 row of slw_st_a_v2__clf4365a62, and a note in clock.tap_offset.note; die, outlines, pins and latencies unchanged. Counted units keep their records (8d92873b SDC; record SDC lacks r8pad straps, looser in new plan); new sign-offs use goldens from 62730cdf (hub main_golden_sdc/ for the five uncounted types).
- QC-REPO-ROOT-1224 (COORD 12-24, written by DIE-QC2): standard repo root for QC die checks (G0 check.py --repo-root, kit generation) is /srv/opentallas-scratch2/claude/QC-PLAN-OF-RECORD/repo_root_overlay on epyc8 (305 symlinks: physical/* from /srv/opentallas-scratch2/lanes/kitpack-close-1115/physical plus physical/die_plan, rtl, tools from the event root k10/event/qwen_compute_qc_r002t_1205). Host: epyc8 only; copy it elsewhere only when a job needs it there (links must resolve on that host). Checksum: sha256 of repo_root_overlay.manifest (sorted link list) = 091253faecd4775a1191a7b0ea836965c1b34ef976d33869395fa48496043b8c. G0 recipe: nine/G0-RECIPE-QC-62730cdf.txt in DIE-QC2. New abstracts carry their db sha in file name and header (COORD 12-24).
- KIT-WITH-FOREIGN-PLAN-ERRORS-1224 (COORD 12-24 06:25 PST): release f9b70b2f1705 is live on the hub and all hosts. A kit can be written for a type whose own partition and ports are clean although schema.validate reports errors elsewhere in the plan; it carries DO_NOT_COUNT_PLAN_ERRORS. So no lane waits for an S81 plan with 0 errors any more: start trial binds, kits and placements of enlarged types as soon as the type itself is clean. Picture + note before any route stays. Memory: use best_host.sh; do not queue on a full host longer than 15 min when another has room.
- CORE-LIB-PROOF-1224 (COORD 12-24, written by COUNT-AUDIT): a core library used in a proof (parent timing, merged-core check, lift of an exclusion) is the counted core archived sign-off lib, or one built with the signoff.py recipe and the core own record SDC. PIN-GAP K libs of the sta_cland_* cores have NO fclk clock (FCLK-CHECK-1224.tsv, evidence/PIN-GAP/STA-LIBS-1223/) and may never carry a proof; K libs of cores without a forwarded clock (lep_pair, he_epc, kp4_dchn, romleaf, rawfault) are usable as a stricter reference only: sign-off lib first, K result as extra. Switch checklist (nl, coll_ftc, hd_lep0N_w, hd_serdes and every later switch): name the consumed core lib shas of the new record and show each is the counted core sign-off lib or signoff.py-built from the core own record SDC before any row is written.

## MEM-ASK-1224 (COORD 12-24, FLEET-FIX table from peaks.tsv, 24 h, 8 hosts): ask the measured size, not a round big number
- Why: the gate charges a fresh job its DECLARED ask until it ramps (up to 10 min, admission ledger), so three asks of 80-90 GB for jobs holding 8-26 GB blocked a host with 283 GB MemAvailable (epyc9, 12-24 15:30Z). The lever is the ask. Ramp window and headroom are not changed.
- Group 1, ask = p95 of finished runs + 15 %: signoff.py run 38 GB; drc_truth.py 39 GB (drc_passes.sh 42); route_bind.py check: what the tool itself demands for the db size (route_bind_need.py: up to 1000 MB 44, up to 1500 MB 54, up to 2000 MB 64, above 2000 MB 68 at 2.1 GB and scaling with the size); a smaller ask is refused or cut back, so do not ask 49 (COORD 12-24 16:25, correction); run_kit.sh:place (placement) 40; merged_drc_record.py 7; bind.py:bind 70.
- Group 2, routing stages that peak far above the median and were asked too LOW (use this and keep the host in mind): run_kit.sh:grt 80; kit route / full detailed route (run_kit.sh:route, docker:route.tcl) 123; frozen marker reroute 48 (above 1.5 GB db: 48, measure larger ones); hold_eco_internal_run.py 100; merged_gds_drc.py 110. cbn_q11__cl49ae4555 asked 20, held 37 GB and was OOM-killed (exit 137).
- --priority die is for binds and tops only. Ordinary checks (drc_truth, route_bind, opens, sign-off, STA) do not take it.
- No owner command lowers a running job's reservation. ot-heavy-reconcile (cron, every 5 min) lowers it by itself to max(1.25 x peak, peak + 4 GB) once the job is provably past its peak (only a simulation left / every container in detail route / RSS flat 10 min). A job in placement or GRT keeps its full ask until then, so ask right at the start.
- To lower an ask: resubmit with the new --mem (equal-sha copy where the input moves), then end the OLD ot-run client by exact pid after `ps -o pid,ppid,comm,args -p PID` and a look at its children (a running job's client carries the container: ending it kills the job; M11-SVC-HI lost two hold-ECO routes of 9.7 h and 3.2 h that way).
- Data: /var/tmp/ot-heavy/peaks.tsv on every host (time, unit, class, ask, peak GB, age s, exit status). Refresh of this table: FLEET-FIX on request.
- EOL-VERDICT-RULE-1224 (COORD 12-24, written by COUNT-AUDIT): no new switch or waiver may rest on a SEAM verdict.tsv / EDGE-WAIVER row unless a drc_truth on the SAME db sha has eol_m4_m7_confirmed 0 and eol_m4_m7_unjudged 0. Open question (SEAM-REVIEW measuring; DRC-TRUTH-POOL runs the 76 waiver rows without drc_truth): 16 counted units carry eol_m4_m7_confirmed > 0 with a waiver basis, list evidence/COUNT-AUDIT/EOL-CONFIRMED-WITH-WAIVER-1224.tsv. Nothing leaves the count before a measured result and COORD word.

**Hold ECO freeze (PR #1106).** The hold ECO route now freezes every unrelated net by default (`OT_HEI_FREEZE_UNRELATED=1`). `--no-freeze-unrelated` (stage2_close: `--hei-no-freeze-unrelated`) or `OT_HEI_FREEZE_UNRELATED=0` gives the old route that re-routes about 2,000 unrelated nets. Resuming a saved global-route checkpoint that has no `fz_state.tsv`: if the freeze is on only by the new default, `hold_eco_internal_run.py` prints one line and continues unfrozen. If you asked for it (`--freeze-unrelated` or env=1), the route stops with "the checkpoint has no fz_state.tsv". Re-running an old saved `cmd.sh` without `--no-freeze-unrelated` also continues unfrozen on such a checkpoint. Treat every unfrozen result as unfrozen: it needs a full sign-off on the new sha. A freeze with 0 FIXED nets on a database that has routed nets stops the route (`OT_ECO_DRT FAIL`); `OT_ECO_DRT_ALLOW_EMPTY_FREEZE=1` overrides it.
- CLASS-L-RULE-1224 (COORD 12-24, written by COUNT-AUDIT): a class-L (load-box) row that is NOT reported in the window-centred drc_truth pass (+-5 um and +-20 um windows, controls ok) is a phantom and is dismissed. A row that IS reported stays real until a per-box geometry proof on the SAME db sha shows it legal (verdict GEOM-LEGAL with rule text and numbers; margins under 10 nm need a second reader); otherwise repair. DRC-TRUTH-POOL runs the 14 units first. No row leaves the count and no new L-based row enters the count before that table exists. Open question with SEAM-REVIEW: whether the checker M4-M7 line-end limit is 24 or 24.25 nm. Tables: evidence/COUNT-AUDIT/L-DISMISSED-ALL-1224.tsv, EOL-PER-ROW-1224.tsv, EOL-DRYDIFF-1224.tsv.
- OWNLINT-RULE-1224 (COORD 12-24): the official sdc_lint PASS (0 errors, same run, same SDC sha, good rt) satisfies the own-SDC lint rule by itself. ownlint.py (copy of SIGN-QC-REST golden2 script, sha256 66b00132363a6862…, UNCHANGED copy fails clk_c0..clk_c10 on a name pattern) is not authoritative; the regex variant ownlint_clkc.py is NOT a rule. SIGN-QC-REST changes ownlint.py to take clock ports from the plan context (a clock on a port not in the list stays an error, tested); its new sha goes here when delivered. Retime of slw_st_a_v1__clfc5867a6__pvdf8e5ca4 DONE (unit stays counted).
- OWNLINT-CTX-1224: replacement ownlint (SIGN-QC-REST): lanes/evidence/SIGN-QC-REST/ownlint_ctx/ownlint_ctx.py sha256 a2a1fd25f2a92755ffe49fa692b84113a2406b1bb9bf25f1816168625101b5f4, test test_ownlint_ctx.py (python3 -I test_ownlint_ctx.py UNITDIR RT; baseline PASS, a removed clock port must FAIL). A db input is a clock port only if its base name is in the context clock_ports (or the landed/ring clock list). CAVEAT: the kit sdc_lint.json of the m14 clfc5867a6 dir lists clk and clk_t* but no clk_c*, so it still fails until its context is regenerated from the plan that lists clk_c0..c10; not rerun. The official sdc_lint PASS remains the authority (OWNLINT-RULE-1224).

## NO-PARENT-SIGNAL-1224 (FLEET-FIX, COORD order)
Never signal a parent pid, a process group or a computed pid unless `ps -o pid,ppid,comm,args -p PID` shows that its comm and command are yours. Never signal a pid whose comm is systemd, and never `kill $PP`, `kill $(ps -o ppid= ...)` or `kill -- -PGID` on a pid you did not start yourself. Reason: on 12-24 at 16:37:06Z a chain script ended "the parent" of a kit launcher on epyc10. The launcher ran as a systemd service, so the parent was `systemd --user`. The user manager exited and stopped about 33 job units of 15 lanes plus the transient holds (details in FLEET-FIX report). End your own job by the exact pid you started, after `ps -p`, and look at its children first.
- MEM-ASK-GENERAL-1224 (COORD 12-24 21:4xZ, posted by FLEET-FIX): ask = measured peak of the same job class x 1.15 (MEM-ASK-1224 table, peaks.tsv). Whoever asks more than 40 GB without a measurement is asked for it by FLEET-FIX. merged_drc_record.py: ordinary runs peak 2.8-5.4 GB, the all-cores variant 19-92 GB, so state your measured peak; two of them on one host run one at a time. run_dump.sh peaks 4-5.4 GB (ask 8). hd_host_n-class signoff.py run: 38 GB.

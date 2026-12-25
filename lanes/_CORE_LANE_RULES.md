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
- PEAKS-TABLE-1224 (FLEET-FIX 12-24 21:5xZ, peaks.tsv of all 8 hosts, last 7 days, exit 0 only, classes with n >= 5; sorted by waste GB-hours = sum (ask - 1.15 x peak) x run seconds / 3600). Columns: class, n, peak p50 / p95 / max GB, ask p50 / p95 GB, waste GB (sum of ask - 1.15 x peak).
  run_kit.sh:place 251 14.7/38.1/151.2 48/72 8227 | svc_lo_dsdv_svc_rs__t* 5 28.6/29.6/29.6 96/128 380 | ot-heavy-exit:* (mixed) 372 9.7/73.5/186.9 36/102 10231 | route_bind.py:check 232 28.7/41.6/65.5 64/160 9130 | docker:route.tcl 229 36.5/62.0/77.4 64/110 5182 | run_kit.sh:cts 24 10.7/42.2/112.5 48/128 1031 | drc_passes.sh 341 30.2/37.5/50.3 42/64 3055 | run_kit.sh:route 38 59.4/133.6/157.0 48/144 255 | run_kit.sh:grt 49 37.2/75.2/80.2 64/96 1081 | dump_marks.py 205 29.2/35.6/38.7 64/80 5846 | rb.sh 15 38.9/49.9/49.9 70/160 763 | drc_truth.py 188 23.7/33.5/48.1 48/64 4785 | docker:drc.tcl 32 44.3/51.4/51.6 96/96 1412 | rt_launch_tree.sh 291 2.1/16.0/42.6 16/48 3709 | signoff.py:run 82 14.6/29.7/35.9 45/96 2777 | design_export.py:cut 144 16.4/41.8/107.2 42/79 3421 | bind.py:elab 23 17.7/37.1/40.6 120/320 3485 | merged_drc_record.py 25 22.9/37.9/39.9 70/70 1198 | merged_gds_drc.py:run 21 14.1/35.3/36.9 48/128 901 | geo_keep.py 116 29.3/34.6/36.4 44/64 1657 | bind.py:bind 213 58.6/61.8/71.6 64/150 2633.
  Reading: ask = p95 x 1.15 for classes whose max is near p95 (drc_passes 42, drc_truth 39, signoff 38, dump_marks 41, geo_keep 40, merged_drc 44, route_bind per db size); the wide classes (place, cts, route, grt, design_export, ot-heavy-exit mixed) need the per-size rule of their lane (S81-DIE-KIT / KV-DIE-KIT views measured 4.4-5.2 x db size). Largest waste: run_kit.sh:place (ask 48-72, p50 14.7), route_bind check (ask 64-160, p50 29), dump_marks/drc_truth (ask 48-80, p50 24-29), bind.py:elab (ask 120-320, p50 17.7).
- ASK-DEFAULTS-1224 (COORD 12-24 22:0xZ, posted by FLEET-FIX): default asks (GB) = p95 x 1.15, since the ask is also the container limit. A unit with its OWN measured peak uses that: peak x 1.15. place 44; cts 48; grt 48 (86 only for the big S81/KV ones); route.tcl 72; route_bind check 30 + 28 x db GB (db size in GB); drc_passes 44; drc_truth 40; dump 8-41 by db size (5.2 x db GB, min 8); signoff 35; bind 43; svc_lo place 40 (was 96-128); merged_drc 46; views: S81-DIE-KIT 13/17/17/21 by db size, KV-DIE-KIT max(7, ceil(5.2 x db GB)). A job killed for memory at the new ask gets +50 % ONCE, and its owner reports it to FLEET-FIX (list: lanes/evidence/ASK-KILLS-1224.tsv). Waiting jobs: resubmit with the smaller ask and end the OLD client by exact pid after `ps -o pid,ppid,comm,args -p PID`; running containers keep theirs.
- NO-WORKSTATION-CHECKOUT-1224 (COORD 12-24, posted by FLEET-FIX): on the workstation NO isolation worktrees (Agent isolation "worktree", EnterWorktree) and NO full checkout anywhere (two launches at 13:45/13:47 wrote ~45 GB each and took / to 0; lanes lost command output). For PRs use a SPARSE checkout (git worktree add --no-checkout, sparse-checkout set <dir>, checkout) from the shared TOOLFIX clone or another existing worktree, or work on a host. /dev/shm is almost full: use a host, not /dev/shm.
- DIE-PRIORITY-HOST-1224 (COORD 12-24, posted by FLEET-FIX): die-level work never waits (unchanged), but WHERE it starts is not free. A job submitted with --priority die goes to the host `~/coord/bin/best_host.sh <ask+20>` names (available memory >= ask + 20 GB), never to a host with available memory below ask + 20 GB while another host has it. If no host has it, start it on the host with the most available memory and tell FLEET-FIX in the same minute (host, ask, available). Why: the 12-24 earlyoom bursts on epyc8 (15:26) and epyc10 (04:23, 10:50) followed die/plan jobs that bypass the gate and were started at 45-87 GB available with asks of 64-100.
- PACKED-SEVERE-1224 (COORD 12-24, posted by TOOLFIX): PACKED-SEVERE (pack_check hot_bins >= 475 or vertical_hot_bins >= 1000) after placement or before the global route: no detailed route without COORD's explicit go; first spread the cluster. The check itself stays advisory (owner 12-06); the stop is this launch rule, not code. Why: W3 (cbf_q00_s2) was PACKED at 554/1190 and still ran 13.5 h of detailed route with no iteration under 390k violations.

## EPYC8-DIEKIT-1224 (FLEET-FIX, COORD order 14:54 PST 12-24)
The QC die kit on epyc8 (die_trial.py kit, pid 2737004, RSS 208 GB, ask 220, oom_score_adj -999 same as the block jobs) is running. No new job over 20 GB on epyc8 until it ends. Waiters there move to other hosts, the owner moves its own job (copy, sha check, start, end the old waiter by exact pid only after the replacement is admitted). Nothing running is ended for it without COORD.

## KV-PV-ROWS-1224 (KV-PV-REBUILD, from the v5e/v7 global-route measurements 12-24)
- BANK-WINDOW-1224: no bank of more than 100 bit sites in a window narrower than ~100 um, and no two 128-bit banks of different buses (twins) at the same x within ~30 um. v5e (R2e_v23x): o_vport_ES_1_out_v_hi_p_2/p_3 stage 3 sat 17 um apart at x=59.68 -> 97 % of the 5,191 phase-2 GRT overflow (max 21) in one spot x 60-100, y 420-470. Fix = separate the twins before the bind (v5eW moved p_3 stage 3 to x=200, legs 300 um), station order and cycle counts unchanged; run station_rows_check --strict and the twin scan (adjacent non-per_bit bank pairs <=30 um, both >=64 bit) before the bind. A hop budget of 405 um limits the spread; if the chain has no slack (v1n face banks, v7e ES_3 rows) an extra station (cycle change, COORD 12-24 allows it) is the fix. The scan alone does not prove a spot (v7 has 36 pairs and routed to overflow 151): judge by phase-2 overflow.
- ASBUILT-V23X-1224: every v23x-based (115-type) scoped bind needs --asbuilt .../plan_of_record/trial_asbuilt_q8_bridges_v5_R2e.json. asbuilt_C3_ROW6.json gives BIND_RC 2 SIDECAR_STALE ("lacks 22 of 115 types") and only fits the 93-type R2e_v1nC3 base.
- GRT-TWO-PASS-1224: 5_1_grt.log has two global-route passes (OT_GRT_CLOCK_FIRST). Phase 1 routes the clock nets only (usually reaches overflow 0 in 4 iterations); the line "OT_GRT_CLOCK_FIRST phase 1: N clock nets routed in S s; phase 2: M other nets, K clock runs reserved" separates them. Read the GRT-9132/GRT-9130 congestion iterations AFTER that line (phase 2), together with 5_1_grt.odb being present, before reporting any overflow or starting detailed route. (A phase-1 "0" was reported as v5e's result at 21:17 and corrected at 21:25.)

## BAND-FREESITES-1224 (S81-DSDV-LIVE, measured on lepw_mu t1 fail vs c1x t7fp pass, COORD ruling 12-24)
- BAND-FREESITES-1224: before 3_3, on the 2_4 db run PACK-1224/freesites.tcl (ODB, RECTS="name x0 y0 x1 y1;...", docker openroad, via ot-run). Free row-site um2 inside each landing band divided by the placer reserve need (cells x avg cell area; the 3_3 "reserve need" line) must be >= 1.0, otherwise the kit stops and the row gets a new band position clear of the PLACED macros. lepw_mu t1 xtier_i0: 196.7 um2 free / need 2385.2 = 0.08 (u_cap placed x34.7-371.6 y34.6-449.3 covers the band; rows only x4.3-32.6) -> 3_3 BAND FAIL; c1x t7fp xtier_i0: 4593.7 free / ~2385 = ~1.9 -> passed. Band height >= 25 um and need/area <= 0.33 (bandchk.py) are ADVISORY and not predictive; bandchk.py macro column removed because contents entries without lef (u_cap) are invisible to it.

## QC-PREBIND-CHECK-1225 (DIE-QC2, COORD ruling 12-25)
- QC-PREBIND-CHECK-1225: before every QC bind run evidence/RECIPES/qc_prebind_check.py PLAN (all TX/RX lane-depth groups of coll_regen in one pass; exit 1 on MISMATCH) and plan_gate_pre check with the CURRENT rt tools (gate tree with the rt schema, e.g. DIE-QC2/bind_s4r), seconds each; no bind starts on a MISMATCH or a gate FAIL (S4i3 bind failed on TX 23/24 and a stale-schema refusal after hours; S4i4 RX 30/31/30 would have failed next).
- BAND-FREESITES-1224 UPDATE (COORD 12-24): the gate is free row-site um2 per FLOP >= 0.34 (below 0.5 a warning), read from freesites.tcl (prints FLOPS <band> ... flops N free_um2_per_flop X, flops = DFF/latch/ICG cells named u_cland_<band>*). Measured: lepw xtier_i0 196.7/1663 = 0.118 FAIL; c1x t7fp xtier_i0 4593.7/1663 = 2.76 pass (placer line: 1661 flops); svc_lo t5 hbm_i0 5758.3/7308 = 0.79 pass (needed 3 rows, 2 fit). The earlier ratio free/reserve need >= 1.0 is superseded: use the per-flop number.

## FINISHED-PEAKS-TABLE-1224 (FLEET-FIX, COORD order 12-25 00:58Z)
Source: finished runs only (rc 0, since 12-10, all 8 hosts, `/var/tmp/ot-heavy/peaks.tsv`, peak from the ot-heavy end record). Steps still running are not used (their peak often comes at the end).
ask = max(16, ceil(1.2 x p90)) for an ordinary type; a die-level / S81 / dsdv / leaf / svc unit uses its OWN measured finished peak x 1.2 (class max below is the upper bound of all types mixed: the ledger has no type key). A memory kill still gets +50 % once (ASK-KILLS-1224.tsv).
class | n | median | p90 | max | median request | ASK (GB)
run_kit.sh:place | 317 | 15.3 | 29.1 | 151.2 | 48 | 35
run_kit.sh:cts | 35 | 11.7 | 26.3 | 112.5 | 64 | 32
run_kit.sh:grt | 103 | 31.7 | 44.6 | 80.2 | 61 | 54
run_kit.sh:route | 169 | 57.6 | 117.5 | 303.2 | 57 | 142
docker:route.tcl | 229 | 36.5 | 58.5 | 77.4 | 64 | 71
route_bind.py:check | 273 | 27.4 | 40.2 | 65.5 | 64 | 49
bind.py:bind | 223 | 58.7 | 60.5 | 106.0 | 64 | 73
drc_passes.sh | 342 | 30.2 | 36.1 | 50.3 | 42 | 44
drc_truth.py | 240 | 23.5 | 32.6 | 48.1 | 48 | 40
drc_truth_geo.py | 277 | 3.7 | 7.8 | 23.3 | 40 | 16
merged_drc_record.py | 133 | 11.0 | 25.5 | 77.5 | 70 | 31
signoff.py:run | 89 | 14.2 | 26.8 | 35.9 | 40 | 33
signoff.py:stage# | 37 | 30.1 | 47.2 | 57.9 | 97 | 57
stage#_close.py:run | 63 | 44.3 | 90.1 | 129.6 | 54 | 109
design_export.py:cut | 146 | 16.4 | 41.7 | 107.2 | 43 | 51
dump_marks.py | 205 | 29.2 | 34.5 | 38.7 | 64 | 42
geo_keep.py | 116 | 29.3 | 33.8 | 36.4 | 44 | 41
tiles.py:route | 92 | 15.1 | 19.2 | 36.2 | 32 | 24
render_review.sh | 306 | 19.4 | 42.4 | 86.0 | 19 | 51
bind.sh | 147 | 76.6 | 79.4 | 81.5 | 64 | 96
gbind.sh | 44 | 72.7 | 81.1 | 83.1 | 64 | 98
grt.sh | 33 | 9.1 | 50.9 | 52.9 | 24 | 62
docker:c.tcl | 99 | 33.2 | 82.4 | 91.3 | 40 | 99
docker:odb_short_scan.py | 88 | 10.8 | 14.0 | 29.6 | 32 | 17
odb_short_scan.py | 33 | 13.1 | 20.8 | 31.4 | 32 | 25
Over-asked now (finished class p90 x 1.2 vs usual request): run_kit.sh:place 35 (default 44-48), run_kit.sh:cts 32 (48), run_kit.sh:grt 54 (48-64, wide spread: big dies 80), drc_truth.py 40 (48), drc_truth_geo.py 16 (40), merged_drc_record.py 31 (46-70), signoff.py:run 33 (35-40).

route_bind check, FLEET-FIX 12-25 COORD: measured peak 43.5 GB for a 1.85 GB db (SIGN-QC-SLE cl1cbb7497 trim, ot-run MEM-GUARD lowered 82 -> 53): use ask 53 for a ~1.85 GB db until more finished runs; the 30+28 x db formula over-asks at this size.

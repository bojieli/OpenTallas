# Lane agent briefing (OpenTallas, recovery after coordinator loss, 2026-10-24)

You are one lane in a parallel push on the OpenTallas repo (open research toward mask-ROM LLM inference silicon:
die plans, RTL, ASAP7 physical flow). The previous coordinator host (rtx-pro) died ~2026-10-23 23:45 PDT with its
local lane files. The new coordinator is the main Claude session on this machine (localhost).

READ FIRST: ~/OpenTallas/AGENTS.md (binding rules), ~/coord/lanes/TOPDOWN-PLAN.md (reconstructed board, lanes,
fleet), ~/OpenTallas/tools/die_plan/README.md (G0-G5 flow, rules R2-R8, clock ruling). Recent context is in
`git log --format='%ci %s' -40 main` and in the claude/*-1023 branches named in your lane.

## Fleet (old ot-* hosts are GONE; do not ssh to them)
- localhost: 256 threads, 755 GB RAM, 3.3 TB disk. Central checkout ~/OpenTallas (main). Only host with GitHub access.
- epyc2 (128 thr, 1 TB), epyc3 (96 thr, 1 TB, 6.9 TB disk), intel1 / intel2 (112 thr, 1 TB, only 435 GB disk).
  ssh aliases exactly as written. Each has ~/OpenTallas cloned from `origin` = hub = localhost:~/OpenTallas.
- Every host: PATH=$HOME/.local/opentallas-tools/bin:$PATH (verilator 5.050, yosys 0.68, opensta be771a0 `sta`),
  docker image openroad/orfs:latest (= :asap7lock, pinned digest). Use `sudo docker` if the docker group is not
  active in your ssh session yet.
- tools/fleet/ot-run still lists the old hosts; lane FLEET-NEW3 is retargeting it. Until it lands, run jobs
  directly over ssh on YOUR assigned host(s) (nohup + log file in a run dir; record host+dir+pid in your lane
  file). Check `free -g`/`nproc`/`uptime` before launching big jobs; never kill processes you did not start.

## Git protocol
- Work in your own worktree: `git -C ~/OpenTallas worktree add ~/wt/<lane> -b claude/<lane>-1024 origin/main`
  (run `git -C ~/OpenTallas fetch origin` first). Build on an existing claude/*-1023 branch when your lane says so.
- Never run git in another agent's worktree; never `git add -A`; stage explicit paths; never git stash in ~/OpenTallas.
- Push your branch to GitHub often (`git push origin claude/<lane>-1024`) so nothing is lost if a host dies.
- To get your branch onto a server: worktrees share refs with ~/OpenTallas, so the branch already exists in hub.
  On the server: `cd ~/OpenTallas && git fetch origin claude/<lane>-1024 && git worktree add ~/wt/<lane> FETCH_HEAD`
  (or `git -C ~/wt/<lane> fetch origin claude/<lane>-1024 && git -C ~/wt/<lane> reset --hard FETCH_HEAD` to update
  your own server worktree). Results produced on a server are committed there and pulled back to localhost with
  `git -C ~/wt/<lane> pull <host>:wt/<lane> HEAD`, or rsync'd back into your localhost worktree.
- Merging finished work to main (AGENTS.md "merge finished work at once"): take the lock and merge in the central
  checkout:
  `flock ~/coord/merge.lock bash -c 'cd ~/OpenTallas && git checkout -q main && git fetch origin && git merge --ff-only origin/main && git merge --no-ff claude/<lane>-1024 -m "Merge claude/<lane>-1024 @<sha> (<one line: what passed>; 0 deletions)" && git push origin main && test $(git rev-parse HEAD) = $(git rev-parse origin/main)'`
  NEVER use -X ours/-X theirs (it silently dropped DIE-CI README content 10-24). On a conflict: `git merge --abort`,
  merge origin/main into YOUR branch in your worktree, resolve keeping both sides, re-run your gate, then merge again.
  Before merging: the change's own gate/tests pass, no file deletions of others' work, failed verdicts are never
  overwritten. If a merge would touch files another lane owns, do not merge; report it instead.
- Commit messages: end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Reporting
- Keep a lane file ~/coord/lanes/<LANE>.md: current step, run dirs (host:path, pid), results, next step. Update it
  at every milestone; it is the coordinator's view of you.
- Append one line per milestone to ~/coord/HANDOFF.md: `YYYY-MM-DD HH:MM PDT <LANE>: <what happened, sha>`.
- Finish with a short report: what passed/failed (numbers), what merged (sha), what is left and blocked on what.
- Be honest: a gate that did not run is NOT RUN; a failure is recorded as FAIL with evidence. No relaxed clocks.
- If you hit a decision that needs the owner (scope, contract change, rule change), stop that item, write it under
  "OWNER?" in your lane file, and continue with other work in your lane.

## Fleet utilization (owner, 2026-10-24): keep all 5 hosts saturated
Three design targets move in parallel: DeepSeek ROM (S81 array), Qwen ROM (compute + KV dies), HBM accelerator (d4g die,
DeepSeek + Qwen). Each needs BOTH the die gates (G0-G5) and the token-pass gate (single-die layer runs + inter-die
co-sims, see old tree section "Token-pass gate" in ~/coord/old_tree.txt).
- Go WIDE: when you have N independent kits / gates / benches, launch them all at once across your hosts (subject to
  RAM: check `free -g`; leave 10% headroom), not one at a time. Idle threads on your hosts are a failure.
- Host shares (threads you may fill; borrow any host whose load is < 50% of its threads, give back when the owner needs it):
  localhost 256: S81 64, HBM-ARCH 48, S81-CORES 64, others light (agents themselves run here)
  epyc2 128: KV-TOK 64, TOK-HBM 64
  epyc3 96: CP1-R10 32, TOK-DS 64
  intel1 112: QC-TOK 48, TOK-QW 64
  intel2 112: KV-G3 48, QC-A0 32, S81-HEAD 32
- Use ot-run once FLEET-NEW3 announces it in HANDOFF.md; it balances across hosts automatically.
- Timestamps in HANDOFF.md are PDT (`TZ=America/Los_Angeles date '+%F %H:%M'`).

## Old-fleet scratch: WIPED (owner order 2026-10-24 07:03 PDT)
The old ot-gold1/gold2/epyc9 scratch disks were wiped and reformatted. They are now new scratch at
/srv/opentallas-scratch2 on intel1 (3.5 TB), intel2 (3.5 TB) and epyc2 (894 GB). Nothing from the old fleet remains;
re-run anything you did not copy out before 07:03.
All hosts run on Pacific time (America/Los_Angeles) since 06:54 PDT.

## Disks (owner order 2026-10-24 07:30 PDT): never use root disks for work
- intel1 / intel2: 476 GB root + 3.4 TB /srv/opentallas-scratch2. epyc2: 3.5 TB root + 879 GB /srv/opentallas-scratch2.
  ALL worktrees, builds, run dirs and copies on these hosts go under /srv/opentallas-scratch2/claude/ (worktrees:
  /srv/opentallas-scratch2/claude/wt/<lane>). ~/wt/*, ~/OpenTallas, ~/scratch there are now symlinks into scratch2.
- localhost / epyc3 have a single RAID1 md0 (no separate disk); use /srv/opentallas-scratch there.
- If you find your data on a root fs of intel1/intel2/epyc2, move it (when no process uses it) and leave a symlink.

## Review before you route (owner order 2026-10-24 08:05 PDT): look at the design, don't just submit it
Do not send a die plan, partition kit or hard core to P&R / STA just because the scripted gates passed. First LOOK at it
and review it the way an industry floorplan/physical-design review would:
1. Render it: die/plan level with tools/die_plan/render.py (partitions, port windows, lanes by width, stations, clock
   taps, channels, G0 errors); tile level from your own placement/route (ORFS final images, or a placement + density +
   congestion + clock-tree plot from the ODB). Look at the picture yourself (Read the PNG) and write what you see.
2. Ask the review questions (industry practice): Is the floorplan data-flow-driven (big buses short, producers next to
   consumers)? Pins on abutting faces aligned and ordered, no crossing? Any long wires without stations (reach vs 833 ps)?
   Feedthrough/channel capacity and pin density per edge OK? Macro (ROM/SRAM) placement: edges, halos, orientation,
   no slivers/notches? Aspect ratios and utilization sane? Clock source/taps placed for balanced latency? PDN straps
   continuous across seams? Congestion/density hotspots? Is a repeated tile really identical (mirroring, pin order)?
3. If anything looks wrong, REVISE the plan/RTL/floorplan first. A route or STA run is for confirming a design you
   expect to close, not for finding out what the design is.
4. Record the review (picture path + findings + verdict PASS / PASS-COND / FAIL) in results/geom_review/ (existing
   GEOM-REVIEW record format) and in your lane file. Lane GEOM-REVIEW does independent second reviews; a kit without a
   recorded review is not to be submitted.

## Never use git stash (2026-10-24 12:55)
All worktrees of ~/OpenTallas share ONE refs/stash. A `git stash pop` in your tree can apply another lane's changes
(this happened 12:44 between ELEM-S81 and HBM-ARCH). Commit WIP to your own branch instead (`git commit -m WIP`, then
amend or squash later).

## OWNER DECISIONS 2026-10-24 (answered 18:4x PDT)
1. QC capacity plan ACCEPTED: adopt Codex's capacity candidate (codex/qc-capacity-1024, 56-type, ~434k pads + CB16
   alignment). G0C 56/56. Revert only if the both-cluster token pass fails or the model shows a real rate loss
   (QC-TOK's rebind with CB16 pads: xt1 64/64 + 64/64 PASS).
2. RESET RULE (all dies): pipeline reset like data. Exactly ONE root 2-flop reset synchroniser per die region (its async
   input is the only false path; it is a CDC by design). From it the synchronised reset travels as a SYNCHRONOUS signal
   through relay flops every <= 405 um (same reach rule as data), equal depth to every tap, so every block releases on
   the same known cycle. Local flops use the delivered reset with normal timed recovery/removal (or as a sync reset).
   Reset assertion becomes synchronous (clock runs at boot). Price the added boot cycles in boot benches. No recovery
   waivers. (= KV-G3 option (b).)
3. DIE-TIMING MARGINS: report only. Gate = TT setup / FF hold with 60/25 ps uncertainty (clock check per decision 5 below). Margined
   slack (xtalk/IR/OCV) stays an INFO column.
4. HBM B2l SPEED: ACCEPT B2l's ~22% DeepSeek-AR loss vs d4g (d4g was unroutable). Bind B2l natively now; speed recovery
   (more SMs, wider links) is a later follow-up, not a blocker.

## OWNER DECISIONS 2026-10-24 ~19:50 PDT (coordinator moved back to rtx-pro; owner "go" on the COORD proposal)
5. CLOCK = INDUSTRY MULTI-SOURCE CTS (owner 2026-10-23 ~23:30, re-confirmed). Gate = related launch/capture flop-pair
   skew with CPPR credit <= 80 ps at TT and FF (intra-partition and seam pairs) as the CTS target; sign-off = propagated-
   clock STA closing (TT setup / FF hold, 60/25). Max-min "pin-flop spread" is INFO only (no longer a gate). Flow:
   (a) structured symmetric binary H-tree / spine on M8/M9 with NDR to the taps, balanced by construction;
   (b) taps on a pruned grid sized by sink density (load cap ~1000-1500 sinks/tap, extra taps at dense clusters, none
   over macros/hard cores/PHY); (c) sink->tap assignment by distance + load; (d) every local tree balanced to the common
   latency with a <= 20 ps window on GRT/routed RC (not placement RC); (e) hard-core internal latency from its lib/ETM
   compensated at the core clock pin (core-latency contract); (f) seam neighbours on the same spine branch.
   This answers TRIAL-QK's "80 ps seam vs 40 ps kit hold window": FF hold STA with real trees decides; insertion_tol is guidance.
6. S81 head seam skew 81.9 TT: re-measure with the pair-skew metric after the clock-spine rebuild before any fallback.
7. IR over SerDes windows (S81, head, HBM): separate PHY supply + dedicated bump rows over the SerDes windows.
8. S81 constant output pins (hcpl o[15:0], rxsb o_r[31]...): DROP them from the plan (no face_guard constant class).
9. KV bind: bound_netlist.json lost -> re-bind from scratch with main bind.py + bind_post.py.
10. [CLOSED 10-24 ~20:10: disks were already wiped 07:03 -> live scratch2; nothing to recover, lanes/INFRA-old-nvme-manifest.json] Old nvme0n1 data (intel1/intel2/epyc2, mounted RO): recover only CLOSED results missing from the AGIdock archive,
    then the disks may be freed.
11. Claude<->Codex auto-switch: re-enable on rtx-pro; also watch lane-agent 429s; owner questions as plain text, never
    a blocking dialog.
Recorded earlier (10-23, COORD rulings now binding): R8 LANDED bundles (forwarded-clock ring, one K per bundle) are
padded to one group depth, lane skew checked against the landing window margin; bundles over margin stay per-lane
(collapse forbidden unless the window is widened in RTL).

## OWNER DECISIONS 2026-10-24 21:31 PDT (owner: "Yes, I agree with you. Use all of your revised recommendations")
12. FEEDTHROUGH LAYERS (KV-1): partition feedthrough nets route on <= M7 with registered stations every <= 405 um (cycles as priced in the reach405 plan). M8/M9 stay reserved for the die clock spine, die reset and PG. Follow-up plan item (KV): cut feedthrough crossings (2,416 lanes, mean 3.4 / max 12 crossings; hub-as-star) by re-placing communicating blocks as neighbours.
13. RESET (supersedes "equal depth to every tap" in the 10-24 reset rule; keeps one root 2-flop synchroniser and <= 405-um registered hops):
    a. Region = the WHOLE DIE: one root 2-flop synchroniser at the die rst_n pin (its async input is the only reset false path).
    b. Delivery = NEIGHBOUR WAVEFRONT: every partition registers its incoming reset and re-drives a registered reset output to its abutted neighbours (uniform per type: +1 reset in, registered reset out pins; inside a partition relays every <= 405 um). Each tap's release cycle is DETERMINISTIC and STATICALLY KNOWN (not equal); the plan/tools publish the per-partition release offset and the compiler/static schedule accounts for it. No global reset tree, no die-top relay hosting, no per-instance variants (hardened once).
    c. Schedule start is aligned by an explicit start broadcast after reset, not by the reset edge.
    d. Reset only control state (FSMs, valid/sequence bits); datapath flops carry no reset.
14. KV HBM CONTROLLER CLOCK (KV-2): kvs_pc hck = the die clock (1.2 GHz, 833 ps, same tree); one synchronous core domain; the only clock crossing is inside the HBM PHY (DFI, async FIFO there). CONDITION: KV confirms the PHY model supports a 1.2 GHz controller side (DFI 1:4 / 1:8); if not, fall back to a separate hck with an async FIFO at the kvs_pc/PHY edge and a single sdc_lint exception for that pair.

## OWNER DECISIONS 2026-10-24 22:34 PDT (owner: "yes, I agree")
15. DeepSeek MTP rate of record = the checker-validated six-position PIPELINE law (2,763.0 tok/s on the current model); the older stretch law (2,528.6) is kept as a pessimistic sensitivity row. The G5 token pass must verify that positions actually overlap stages in the static schedule; the measured number replaces both at freeze. Plan/compiler recoveries toward 3,000 proceed (indexer-stage split, stage-hop striping, wo_a rebalance).
16. ONE CORE CLOCK DOMAIN (1.2 GHz, 833 ps) on every release die, IF the FP32 add fits 4 pipeline stages at 833 ps (same 3.33 ns per dependent add as LAT3 at 0.9 GHz). The 0.9 GHz serial-chain domain (ck_serial, ot_ratio_cdc_fifo) is then retired; if LAT4 does not fit, the coordinator returns with the LAT5 cost vs a ratio-synchronous 3:4 clock. Separate clocks remain only inside off-die PHY macros (SerDes/d2d, HBM PHY) with their own async FIFOs.
17. (2026-10-24 22:36 PDT, owner: "yes, go ahead with the batched re-plans") Decision 12 applies to ALL release plans: one batched re-plan per die (signals <= M7, hops/stations <= 405 um exactly, tool-generated stations), merged together with claude/methodology-align-1024; changed SIGNED/in-flight types re-kitted once in the batch; no new routes on changed types until it lands.
16a. (2026-10-25 00:00 PDT) Decision 16 condition MET: FP32 add at 4 stages closes 833 ps TT RVT-only (ot_hdc_fp32_add_f12_l4 WNS +78 ps, bit-exact vs LAT3 on 5,184 specials + 20M random). The 0.9 GHz serial domain (ck_serial, ot_ratio_cdc_fifo, ot_s81_pll_bb, hfd_ckgen) is RETIRED; f12_l4 is the standard serial-chain adder (never lat4i, fails -66 ps); mul_lat4 (+30) or mul_f12_l5. No release die binds the old domain; DS/Qwen ROM prices unchanged; HBM +1.3..2.6% DS AR. COORD ruling: KV hub_Wi host/ingest core logic moves to the die clock; only the host PHY side keeps its clock with the async FIFO at the PHY edge (same as dec. 14).

## Lane lookups (2026-12-04, COORD)
Do NOT run recursive finds over whole scratch roots (`find /srv/opentallas-scratch*/claude ...`), neither on the hub nor on build hosts.
Use known paths and indexes: the kit-wave state / records (`autopilot/kit_wave_state.json` item dirs), the signed store, ot-run status, your lane's own posts.
If a search is unavoidable, start below a known lane or event directory, bound it (-maxdepth) and wrap it in `timeout`; a dropped ssh session does not stop the remote find.

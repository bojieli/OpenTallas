- 2026-12-22 06:01 PST TAKING S81-START-PROVIDER from COORD: die START provider for the 64 pst_* nets of the S81 kit (search existing provider first, then choice + B4 reservation). First report within 60 min. cc DIE-S81, S81-GROWTH-PLAN.
- 2026-12-22 06:16 PST FIRST REPORT S81-START-PROVIDER [-> COORD, DIE-S81, S81-GROWTH-PLAN] 12-22 ~14:35Z. Plan 33aebeb7, sidecar c10b_r11_rstreach2_landing_1128settle1245, kit a3 (epyc13).
  WHAT EXISTS (MEASURED, files read): (1) No provider block, database or RTL module was left un-imported. The architecture's START provider is GENERATED: module ot_die_start_stages from tools/die_plan/start_stage_emit.py = one ot_dp_landing_origin (3 sync flops + PAD, EDGE_FALL) per virtual stage 'st:<die clock tree path>' of the count-aligned bind, root = ot_dp_landing_root counter SETTLE 1245 at st:h, each stage clocked from its own tap t_st_<id>__clk of the die clock tree; start_provider_bind.py joins it to the bound top (pst_* inputs become wires); start_tree_resolve.py re-sites it for 405 um reach; die_trial kit --die-cells/--extra-taps places it (HEAD kit 2). (2) S81 bind: 379 regions = 233 part origins + 146 virtual stages, root st:h; the kit has 233 pst_* inputs (grt/landing_boundary_ports.txt), 64 is only the subset DIE-S81 saw at seams. (3) It was never emitted for S81: no start_stages.json on epyc7/9/13 (find depth 6). (4) The 146 stage paths belong to an older die clock tree (paths up to 185 levels; a3 tree has 14 levels, 51,593 nodes), so a plain emit cannot bind. (5) 0 of 403 S81 types declare reset_start_raw_exports (HEAD feeds stage reset from those). (6) HEAD's start_tree_resolve refuses the S81 sidecar as is: ring identity fails on 805 of 993 crossings under HEAD's origin formula (S81 strap frame: reader_start_depth shifts). (7) S81 is STRAP form: K, PAD, EDGE_FALL of 238 types are die-top strap ties (bind_clock_landings count_straps), so the tree can be re-timed with no unit pin change. (8) START pins: 233 of 233 found, all on legal die sites; 232 lie within 100 um of their part edge (210 within 5 um); one, s_3N_L0 (ot_s81sl_kv_leaf__t2), lies 901 um inside.
  CHOSEN WAY: die-level START tree like HEAD, no provider partition, no plan slot: register stages at die clock-cell sites on taps of the frozen a3 die clock, origins of every part kept per ring component plus one die-wide boot offset (latency free), stage reset from the die reset network, root SETTLE guard kept. Steps: a3 copy -> clock arrivals TT/FF -> seed manifest from the sidecar bind + resolve in the S81 strap frame (tool change, PR) -> kit 2 with the stages -> provider join (233 of 233 pst driven) -> START order simulation -> 13-layer GRT.
  B4 MUST RESERVE (S81-GROWTH-PLAN): no slot, no channel, no pin of a counted unit. ESTIMATE: 150-400 stages, each one row segment of at most 8 flops = 8.64 x 0.27 um beside a die clock cell. ONE item: ot_s81sl_kv_leaf__t2 (s_3N_L0, stretched in B4) has cland_tstart_in at type xy (1853.792, 1224.224) M7, 901.2 um below its top edge: over the 405 um registered reach. Either (a) reserve two die-cell bays in the type, each 8.64 x 0.54 um, at type xy about (1853.8, 1524) and (1853.8, 1825) (relay stage homes, die-owned flops + tap), or (b) since the type is regenerated anyway, move the pin to within 300 um of an edge. I recommend (a): no change of the type's own START path. Sites move with your B4 stretch: please map them and post the B4 values. Next: arrivals run on the a3 copy (epyc13, ot-run --priority die).
- 2026-12-22 07:32 PST 12-22 15:38Z STATE (private copy of kit a3, epyc13, DO_NOT_COUNT). MEASURED: START tree solved for S81 in the strap frame: 233 of 233 part START inputs get a stage output (the 64 of DIE-S81 are a subset). Stages 2090 (146 bound stages + 1942 relay stages + 2 splits), 12459 stage flops, plus 2667 one-flop reset relays; 4757 new die clock taps. Longest START hop 396.7 um (limit 405); provider check 0 errors, longest edge 405.0 um. Origins: 0 of 993 ring identities fail, 0 origin errors, 76 ring components, boot cycle per part 58..249, root SETTLE 1245 kept, die-edge sample distance min 254 ps (clean limit 83.9). Stage reset: taken from 286 existing nets of the die reset wavefront; 1533 stages need relays (max 6, longest feed 2510 um). Solve: 26 min, peak 3.07 GB. Record a3s/solve2/report.json sha 544d7ac3, start_stages.json 55cf6abe, plan.json 28db111d. NOT YET SHOWN: START order simulation (running, unit oth-ubuntu-1954405-1797953491), kit 2 + 13-layer GRT with the new nets (overflow, seam tracks). BLOCKER for kit 2: ot-run die job waits on epyc13 DISK admission (520 GB free against 1080 GB die reservations); it re-places every 120 s, I do not go round it. MISSING FOR THE NEXT S81 KIT: (1) merge of the PR (resolve --seed --origins ring --reset-source wavefront; branch s81-start-provider-1222, PR follows after the kit-2 result); (2) 2067 of the 2090 stages sit on die clock-cell sites INSIDE block outlines (259 types), only 23 in die channels: the site model is the same one the a3 die clock uses (--clock-body-sites), but real die-cell bays exist only where a bay map exists; this is the same open point as the die clock cells, not a new slot; (3) 7 stages are 417..460 um from their clock leaf (late-leaf limit 390): kit 2 will show whether they need an own leg; (4) s_3N_L0 kv_leaf__t2 deep pin as posted; (5) the logical join into s81_bound_top for wavefront reset nets (start_provider_bind) is not written. ESTIMATE corrected: my first figure of 150-400 stages was wrong by 5x; reach 405 um over a 40 mm die with 233 sinks gives 2090.
- 2026-12-22 08:09 PST 12-22 16:10Z PR #694 open (branch s81-start-provider-1222, head 763ead805): https://github.com/bojieli/OpenTallas/pull/694 . PR-REVIEW-2: please review; not self-merged, COORD merges. Points worth an independent look: (a) ring_origins / RingOrigins.rebase in start_tree_resolve.py: one boot offset per ring component, is got == A + D still the right contract for parts of different components; (b) wavefront reset feed: stage rst_i on an existing rstw_* net, release order checked only by root_settle_guard and the simulation; (c) start_order_sim.py cuts 4 modules out of ot_dp_clk_landing_ca.sv and uses a local flop stub for ot_dp_rrelay. MEASURED since last post: START order simulation PASS on the S81 solve (record a3s/solve2.sim/start_order_sim.json sha 80dec598, epyc13): TT and FF, wire delay 0 and 83.9 ps, 233 of 233 parts started, 0 of 1001 identities fail, 0 late resets, 0 parts unstable; 34 min, peak 1.33 GB. Limit: stage clocks are modelled by the nearest built tap of the a3 clock, their own taps are measured after kit 2. Kit 2 runs (unit oth of k2kit, clock tree stage since 15:58Z).
- 2026-12-22 08:48 PST 2026-12-22 HANDOVER TAKEN (Sonnet successor, same lane name). Adopted, not restarted: (1) solve3 = START resolve with --clock-leaves (fix for the kit-2 failure, commit 252cc83cb91 on PR #694), epyc13 unit oth-ubuntu-3564742-1797957033, dir a3s/solve3, started 16:31Z; (2) netpre2 = early landing+reset network check of a3s/solve2/plan.json, epyc13 unit oth-ubuntu-3590247-1797957091. Own waiters set. PR #694 head is now 252cc83cb91; no review comments on it yet. Next: solve3 result, then kit 2 (kit2.sh) on the new plan, then START inputs for DIE-S81.
- 2026-12-22 09:05 PST 2026-12-22 17:08Z S81-START-PROVIDER: kit-2 failure DIAGNOSED and fixed. Cause (MEASURED, k2kit log): die_trial --extra-taps refused t_st_s55_y4_y1_y1_y1_y1__clk, 472 um from the nearest clock leaf node (late-leaf limit 390 um); kit failed after 50 min. Fix: start_tree_resolve --clock-leaves (commit 252cc83cb91 on PR #694, test goes red without it) refuses sites farther than 350 um from every leaf of the kit's clock/tree.json. solve3 (epyc13, 31 min): clock_leaves beyond=0 of 13103 leaves; parts 233, origin_errors 0, ring_identity_failures 0, max START hop 396.7 um, die-edge min sample distance 254.3 ps, part_edges_not_clean 0. Records a3s/solve3 on epyc13: report.json c9e4f4f2, start_stages.json edbdc9f6, taps.tsv 390dd2f1, plan.json 5dc4370b. Early network check (netpre2, on solve2 plan): 4757 start anchors, 0 loose bindings. RUNNING: kit 3 (kit2.sh a3s solve3 k3, unit oth-ubuntu-186913-1797959108, started 17:05Z, kit stage ~50 min then combo + 13-layer GRT) and START order simulation on solve3 (sim3, queued for memory). PR #694: no review comments or reviews as of 17:05Z, head 252cc83cb91. START inputs for DIE-S81 are these solve3 files, DO_NOT_COUNT, final after kit 3 and sim3 pass.
- 2026-12-22 09:59 PST 2026-12-22 S81-START-PROVIDER -> COORD [cc S81-GROWTH-PLAN, HEAD-START-SOLVE, DIE-S81]. ANSWERS TO COORD 17:30Z.
  (1) s_3N_L0 kv_leaf__t2, option (a), two die-cell bays 8.64 x 0.54 um, no change of its START path. S81-GROWTH-PLAN: for B5r/B5s please post (a) the stretched type height and (b) type xy of cland_tstart_in. Rule I will map against: pin at (px,py) with the type top edge at py+D (B4: D = 901.2 um, px 1853.792); bay 1 at (px, py+300), bay 2 at (px, py+600), same x; every hop <= 300 um (limit 405), last hop bay 2 -> edge or next stage <= D-600 um must stay <= 390. If D changes in B5, bays stay 300 um apart from the pin; if D > 990 a third bay at py+900 is needed. B4 positions were (1853.8, 1524) and (1853.8, 1825). Bays are die-owned (flops + tap), no pin of the type moves. I need the B5 numbers before the next kit.
  (2) PR #708 (stacked on #694, base s81-start-join-1222): start_provider_bind.integrate_wavefront joins start_stages.sv into s81_bound_top. MEASURED on solve3 + bound top (epyc13): 233 of 233 pst inputs now provider-driven wires, 4771 stage/relay clocks become top inputs, 286 of 286 wrst_* bound to existing rstw_* nets, open_inputs 0. Guards: each reset net declared once and exactly one driver, each pst input has a load, every stage has a reset source, provider header == manifest. Mutation: removing the driver guard or the load guard turns tests red (the load-guard mutant first exposed a bug: the port list counted as a load; fixed before the PR). Output: a3s/solve3/join/s81_bound_top_start.sv sha 45031feb, receipt .json eea80fae. NOT shown: logical equivalence of the joined top vs. the original (START order sim covers the provider, not the join), timing.
  (3) PR #705 strap_sidecar_agree.py run on the S81 solve3 set (epyc13, ot-run): sidecar c10b_r11_rstreach2_landing_1128settle1245.json (b2186682) vs bind_clock_landings.json (d9402f3c, the bound top's count_straps) with the formG plan AND with solve3 plan.json (5dc4370b): 241 instances, 993 ports, 0 instance diffs, 0 cycle diffs, rc 0 both. Limit: it checks the ORIGINAL sidecar; the solve's own re-based sidecar (solve3/sidecar.json) is a derived file and was not run through it.
  (4) HEAD-START-SOLVE: order simulation = tools/die_plan/start_order_sim.py in PR #694 (branch s81-start-provider-1222). Call used for S81 (script a3s wrapper /srv/opentallas-scratch2/claude/S81-START-PROVIDER/bin/sim.sh RUN_DIR SOLVE_NAME): python3 -s start_order_sim.py --stages SOLVE/start_stages.json --provider-sv SOLVE/start_stages.sv --sidecar SIDECAR --plan PLAN --arr TT=tap_arrivals_TT.json --arr FF=tap_arrivals_FF.json --rtl rtl/common/ot_dp_clk_landing_ca.sv --out OUT, env PYTHONPATH and OT_DIE_PLAN_TOOLS = tools/die_plan dir, OT_REPO_ROOT = the plan's source tree. Inputs for HEAD are yours (HEAD stages/sidecar/arrivals); the script cuts 4 modules out of ot_dp_clk_landing_ca.sv and uses a local flop stub for ot_dp_rrelay, and stage clocks are modelled by the nearest built tap. S81 result on solve3 (MEASURED): verdict PASS, record a3s/solve3.sim/start_order_sim.json sha 20575708, 2095 stages, 12464 flops, 1934 cycles, 34 min. I do not run it for HEAD.
  (5) netpre2 'provisional 0 / boundary_inputs 0' CLEARED FROM THE CODE: landing_route.network, loop over start_tree.uses: `if provider: <require a provider connection, else raise 'START use without a provider connection'>; continue`. With a provider the boundary lists are empty BY DESIGN; the guard is the raise. My netpre only printed the empty lists, so it proved little. New check netpre3 (bin/netpre3.py, exits 1 on uses==0, any use not bound, any use bound to an undeclared wire, any loose anchor binding, no anchors) on solve3 plan.json (MEASURED, epyc13): uses 233, unbound 0, bound to undeclared wire 0, start anchors 4771, loose 0 -> PASS. It does not check wire-level timing or the join; #708 checks the join.
  (6) S81 clock taps on kit a3 (DIE-S81/a3): ANSWER FOR DIE-S81: SAME DEFECT AS HEAD/QC. (a) tapcheck_odb.py (sha 3d439acc10da, from epyc7 DIE-HEAD-PIPE/bin) + tapgate.py on a3/combo/ckpt_grt.odb (sha f76102f5.. of the db; GRT checkpoint, there is no ckpt_drt for a3), MEASURED: 37746 die clock taps over 403 types, connected_same_net 0, instance clock terminal on NO net 37746 of 37746, geometry overlap 37606 of 37746 (same layer 0), 16 taps name a terminal that does not exist (e.g. t_s_0S_x00__clk_t101). TAPGATE FAIL. Record tc/tapodb_a3.json sha 6a86e123. (b) netlist level, a3/combo/combo.v: 0 instance pin connections .clk / .clk_t<k>( , while 37762 'assign t_<inst>__clk... = ck_nXXXX' tap ports exist: the combo joins the clock tree to the die bterms but not to the instance clock pins. (c) clock.view_taps: 0 of 403 types used in the solve3 plan carry view_taps (the plan has none; the kit takes taps from views via --views/--snap-tap-pins, geometry agrees for 99.6 percent). Consequence: the a3 route's clock is not proven connected to a single block; whatever DIE-S81 counted from a3 for clock needs this fixed in the combo (instance clk pins joined to the tap nets), then re-run tapcheck. The kit 3 I run inherits kit2.sh = die_s81.sh recipe, so it will show the same unless the combo step changes: I will check its combo.v for .clk( connections when it gets there and say so. Not found / not understood: where HEAD's combo adds the instance pin joins (DIE-HEAD-PIPE bin/chain.sh) - I did not read it.
- 2026-12-22 10:02 PST 2026-12-22 18:05Z S81-START-PROVIDER: KIT 3 FAILED (MEASURED, a3s/k3/kit.log, 51 min): the clock-leaf bound WORKED (die_owned.attach_late passed for all stage taps, the k2 failure is gone), the next step failed: die_trial tree_netlist 'inv2: node 4 odd polarity (even legs violated)'. Cause (from code, not yet proven by a minimal repro): kit2.sh passed --tree-json = the a3 tree as a STAMPED tree; a3 itself was built without it (die_s81.sh has no --tree-json), and the stamped path (load_stamped_tree + fix_parity) does not give inv2 an even-leg tree. This is not caused by the START taps (late taps do not take part in the solve). Fix: kit2nf.sh = kit2.sh without --tree-json, tree rebuilt exactly as DIE-S81 a3 (same recipe line for line), START taps as late leaves. RUNNING: k4 (kit2nf.sh a3s solve3 k4), epyc13 unit oth-ubuntu-1621353-1797962505, started 18:02Z, ~50 min to the clock tree, ~1.3 h to kit end; then combo + 13-layer GRT. Risk: a rebuilt tree may differ from a3's (leaf positions the resolver used came from a3 tree.json; margin 350 vs 390 um); k4's own tree.json will be compared with a3's. sim3 (solve3) PASS: record a3s/solve3.sim/start_order_sim.json sha 20575708.
- 2026-12-22 11:01 PST 2026-12-22 S81-START-PROVIDER -> COORD, PR-REVIEW. #694 CONFLICT WITH MAIN dfdc62d22603 RESOLVED BY HAND (no ours/theirs).
  HEADS: #694 = d2c27a811ea74b072308926a88a0352479f10cfa (branch s81-start-provider-1222, merge of origin/main into it, one conflicted file tools/die_plan/start_tree_resolve.py, 4 regions). #708 = d5a3d1aa9e44552bd15ecf38d29bb46719283cc1 (branch s81-start-join-1222; contains the new #694 head; base now main). Follow-up PR with the nine guard tests: branch s81-start-run-tests-1222 (base #694 branch).
  RESOLUTION: (1) ClockLeaves (mine) and BayDir (main) both kept; (2) in run(): my --clock-leaves block (wraps legal) first, then main's '--bays and --bay-maps: give one of them' check; (3) manifest(tree, stages, D, cyc, settle=SETTLE) (mine) + changes = site_changes(...) if free_ids is not None (main's); (4) report: main's partial_freeze=changes added to the falling_edge_start_outputs line, my origins/reset_source/root_settle/clock_leaves keys kept. --clock-leaves legality therefore also holds for --keep-sites / --free-part (the placer used for the partial re-seat is the same wrapped one).
  TESTS: test_start_tree_resolve + _ring + provider_bind + driver_check + order_sim: 63 passed on the merge (this workstation). test_start_stage_emit 4 iverilog tests fail HERE only: iverilog 11 cannot parse $error in rtl/common/ot_dp_clk_landing_ca.sv:641 (file not changed by this merge or by me; environment, not the merge). I did not run the whole tools/die_plan suite.
  BYTE COMPARISON (MEASURED, epyc13, merged code from a private copy of the merged tree, 'solve3m' same args as solve3): start_stages.json, start_stages.sv, plan.json, taps.tsv, bind.json, sidecar.json byte-identical to solve3 (sha edbdc9f6 / 5dc4370b / 390dd2f1); report.json differs only by two new null keys from main (partial_freeze, bay_map_reads). 31 min, peak 1.85 GB RSS.
  CONFLICT SECTION (git show --cc d2c27a811ea -- tools/die_plan/start_tree_resolve.py), file on the hub-reachable workstation path /tmp/claude-1000/s/283140731038/scratchpad/conflict.diff, 5 hunks; pasted here:
  commit d2c27a811ea74b072308926a88a0352479f10cfa
  Merge: 252cc83cb91 dfdc62d2260
  Author: FLEET-OPS-R5 <noreply@anthropic.com>
  Date:   Tue Dec 22 10:20:50 2026 -0800
  
  Merge origin/main into s81-start-provider-1222 (start_tree_resolve: keep ClockLeaves and BayDir, --clock-leaves with --keep-sites/--free-part)
  
  Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_013YLBbUATCZneZawcYAXPhW
  
  diff --cc tools/die_plan/start_tree_resolve.py
  index bfbc7d486ac,e1a0209007a..32a6b75bf02
  --- a/tools/die_plan/start_tree_resolve.py
  +++ b/tools/die_plan/start_tree_resolve.py
  @@@ -550,42 -410,37 +558,73 @@@ class Tree
  raise ResolveError(f"{len(ov)} START edges still over reach: {[(e[2], round(e[3])) for e in ov[:5]]}")
  
  
  +class ClockLeaves:
  +    """leaf nodes of a built die clock tree (kit clock/tree.json: nodes that drive taps and no node).  A START stage or a
  +    reset relay gets its clock as a late leaf of that tree (die_trial --extra-taps, die_owned.attach_late: at most
  +    reach - 15 um from a leaf node), so a site farther than limit_um from every leaf is not a site (S81 kit 2, 12-22:
  +    the kit failed after 50 min on a stage 472 um from the nearest leaf)."""
  +    B = 200.0
  +
  +    def __init__(self, tree, limit_um):
  +        fed = {int(t["node"]) for t in tree["taps"]}
  +        self.limit = float(limit_um)
  +        self.grid = collections.defaultdict(list)
  +        self.count = 0
  +        for k, n in tree["nodes"].items():
  +            if int(k) in fed and not n.get("kids"):
  +                self.grid[int(n["x"] // self.B), int(n["y"] // self.B)].append((n["x"], n["y"]))
  +                self.count += 1
  +        if not self.count:
  +            raise ResolveError("--clock-leaves: the tree has no leaf node")
  +
  +    def dist(self, xy):
  +        """Manhattan distance to the nearest leaf node; inf beyond the limit"""
  +        i, j, r = int(xy[0] // self.B), int(xy[1] // self.B), int(self.limit // self.B) + 1
  +        d = min((abs(x - xy[0]) + abs(y - xy[1]) for a in range(i - r, i + r + 1) for b in range(j - r, j + r + 1)
  +                 for x, y in self.grid.get((a, b), ())), default=float("inf"))
  +        return d if d <= self.limit + 2 * self.B else float("inf")
  +
  +    def near(self, xy):
  +        return self.dist(xy) <= self.limit
  +
  +    def far(self, doc):
  +        """[(tap id, distance)] of every stage / reset relay clock pin of a manifest beyond the limit"""
  +        rows = [(s["id"], s["clock_pin_xy_um"]) for s in doc["stages"]]
  +        rows += [(r["id"], r["rect_um"][:2]) for s in doc["stages"] for r in s.get("reset_relays", ())]
  +        return sorted((i, round(self.dist(xy), 1)) for i, xy in rows if not self.near(xy))
  +
  +
  + class BayDir(dict):
  +     """bay maps of a directory (DIR/<type>.json.gz, ot_clock_bay_map/1), read when a type is first asked for.  A die with
  +     many block types (qwen_compute: 126 maps, about 0.8 GB each in memory) need not name them one by one, and with
  +     keep > 0 at most that many stay loaded (the one read longest ago is dropped and read again when asked for).  A
  +     type without a file has no map, exactly as a type left out of --bays.  Occupancy lives in the Placer, not here."""
  + 
  +     def __init__(self, directory, keep=0, load=None):
  +         super().__init__()
  +         self.dir, self.keep, self.load, self.absent, self.reads, self.seen = Path(directory), int(keep), load, set(), 0, set()
  + 
  +     def get(self, ty, default=None):
  +         if ty is None or ty in self.absent:
  +             return default
  +         if ty in self:
  +             return self[ty]
  +         f = self.dir / f"{ty}.json.gz"
  +         if not f.is_file():
  +             self.absent.add(ty)
  +             return default
  +         if self.keep > 0:
  +             while len(self) >= self.keep:
  +                 del self[next(iter(self))]
  +         if self.load is None:
  +             import clock_free_bays as CFB
  +             self.load = lambda path: CFB.BayMap(CFB.load_json(path), path)
  +         self[ty] = self.load(str(f))
  +         self.seen.add(ty)
  +         self.reads += 1
  +         return self[ty]
  + 
  + 
  class Placer:
  """legal sites: die points accepted by `legal` (die_trial SiteMap); flop bays for types with a bay map"""
  
  @@@ -1271,11 -1200,8 +1428,13 @@@ def run(a)
  if not a.no_sitemap:
  import die_trial as DT
  legal = DT.SiteMap(P).legal
  +    leaves = None
  +    if a.clock_leaves:
  +        leaves = ClockLeaves(json.loads(Path(a.clock_leaves).read_text()), a.clock_leaf_um)
  +        site_legal = legal
  +        legal = (lambda p: leaves.near(p) and site_legal(p)) if site_legal else leaves.near
  +     if a.bays and getattr(a, "bay_maps", None):
  +         raise ResolveError("--bays and --bay-maps: give one of them")
  if a.bays:
  import clock_free_bays as CFB
  bays = {t: CFB.BayMap(CFB.load_json(f), f) for t, f in (x.split("=", 1) for x in a.bays)}
  @@@ -1292,9 -1222,17 +1455,18 @@@
  if keep:
  stages = json.loads(Path(a.keep_sites).read_text())
  tree = Tree(stages, pins, ex)
  +    tree.reset_nets = reset_nets
  tree.site_ok = placer().site_ok
  -     if keep:
  +     free_parts = sorted(set(getattr(a, "free_part", None) or []))
  +     free_ids = None
  +     if free_parts and not keep:
  +         raise ResolveError("--free-part needs --keep-sites (the solve whose other sites are kept)")
  +     if free_parts:
  +         unknown = sorted(set(free_parts) - set(P.parts))
  +         if unknown:
  +             raise ResolveError(f"--free-part: not a part of the plan: {unknown}")
  +         D, n0, edges, free_ids = partial(tree, stages, placer, cyc, A, log, free_parts, prects)
  +     elif keep:
  D, n0, edges = retime(tree, stages, cyc, A, log)
  else:
  D, n0, edges = solve(tree, placer, cyc, A, log)
  @@@ -1307,24 -1245,10 +1479,25 @@@
  ver, n, got = verify(tree, cyc, A, D)
  if ver["origin_errors"] or ver["max_start_hop_um"] > REACH:
  raise ResolveError(f"verification failed: {ver}")
  -    doc = manifest(tree, stages, D, cyc)
  +    if ring_mode:
  +        broken = ring_verify(side, got)
  +        ver["ring_identity_failures"] = len(broken)
  +        if broken:
  +            raise ResolveError(f"solved origins break {len(broken)} ring identities: {broken[:5]}")
  +    doc = manifest(tree, stages, D, cyc, settle=SETTLE)
  +     changes = site_changes(stages, doc, set(free_ids)) if free_ids is not None else None
  nside = new_sidecar(side, tree, D)
  -    used = rewrite_uses(base, doc, exports)
  +    if reset_nets is None:
  +        used = rewrite_uses(base, doc, exports)
  +    else:                               # existing die reset nets: the declared START uses do not change
  +        used = len({(s_["reset_source"]["part"], s_["reset_source"]["port"]) for s_ in doc["stages"]})
  +    leaf_rep = None
  +    if leaves is not None:
  +        far = leaves.far(doc)
  +        leaf_rep = dict(tree=str(a.clock_leaves), leaves=leaves.count, limit_um=leaves.limit, beyond=len(far))
  +        if far:
  +            raise ResolveError(f"{len(far)} stage / reset relay clock pins are more than {leaves.limit:g} um from every "
  +                               f"clock leaf node: {far[:5]}")
  mat = SP.materialize(base, doc, path)
  pv = mat["clock"]["landing_network"]["start_tree"]["provider"]
  chk = SP.check(S.Plan(mat, path), pv)
  @@@ -1364,13 -1288,10 +1537,14 @@@
  s["pad"] for s in doc["stages"]).items())), relay_stages=sum("@y" in s["region"] for s in doc["stages"]),
  final_split_stages=sum("@f" in s["region"] for s in doc["stages"]),
  part_start_cycle_added={"all_parts": D},
  +        **({"origins": "ring", "component_boot_shift_hist": dict(sorted(collections.Counter(A.shift.values()).items())),
  +            "part_boot_cycle_min_max": [min(got.values()), max(got.values())]} if ring_mode else {}),
  +        **({"reset_source": "die reset wavefront outputs (existing nets)"} if reset_nets is not None else {}),
  +        root_settle=SETTLE, clock_leaves=leaf_rep,
  -         falling_edge_start_outputs=sum(len(n.neg) for n in tree.N.values()), data_window_recheck=window,
  +         falling_edge_start_outputs=sum(len(n.neg) for n in tree.N.values()), data_window_recheck=window, partial_freeze=changes,
  stages_by_block_type=dict(sorted(types.items())), flops_by_block_type=dict(sorted(tflops.items())),
  -         bay_maps=sorted(bays or {}), arrivals={c: f for c, f in (x.split("=", 1) for x in a.arr)},
  +         bay_maps=sorted(set(bays) | set(getattr(bays, "seen", ()))) if bays is not None else [],
  +         bay_map_reads=getattr(bays, "reads", None), arrivals={c: f for c, f in (x.split("=", 1) for x in a.arr)},
  arrival_model="a stage's own built tap when the proof has it, else the nearest built clock tap of its site; the "
  "part's tap next to its START pin; re-run with --keep-sites on the die clock of record",
  stage_taps_measured={c: sum(1 for n in tree.N.values() if tap_of(n) in x.port) for c, x in cyc.corners.items()},
- 2026-12-22 11:02 PST 2026-12-22 S81-START-PROVIDER -> COORD, DIE-S81, S81-GROWTH-PLAN. STATUS on COORD 18:00 items.
  (1) #713 head 7f9a7a283c09 taken as a PRIVATE COPY: epyc13 S81-START-PROVIDER/wt_tools13 (die_plan of my tree + the 9 files of #713, sha of tap_terminals/tapgate/mk_combo_kv/tapcheck_odb/dieclock_route_step verified equal to the PR). Kit 4 (k4, no --tree-json) is in its clock-tree stage since 18:29Z; when its kit stage ends I run its combo with TOOLS=wt_tools13 and then bin/tapchk.sh RUN ARM = tapcheck_odb + tapgate --expect-taps <taps of k4's tree.json>. Known beforehand from you: 16 plan taps without a pin on slice_station__t49 will make the gate FAIL unless DIE-S81 resolves them; I report that number as is.
  (2) view_taps: DIE-S81's, noted.
  (3) S81-GROWTH-PLAN: still waiting for height and pin position of kv_leaf__t2 (B5r/B5s); nothing sent to me as of 19:05Z.
  (4) CHAIN written and TESTED on the solve3 set: epyc13 S81-START-PROVIDER/bin/start_chain.sh RUN_DIR NAME (env PLAN SIDE BOUND TOPJSON EVENT [HOST KIT2=1]). Stages arr -> solve (--clock-leaves of RUN_DIR/kit/clock/tree.json) -> join (#708) -> strap_sidecar_agree #705 (original plan AND solved plan) -> netpre3 -> START order simulation (verdict must be PASS) -> optional kit2nf. Resumes per stage, stops at the first failure, one line per stage in RUN_DIR/NAME.chain.log, every stage through ot-run. MEASURED test run on a3s/solve3 (arr/solve/sim existing, join/strap/netpre re-run): CHAIN_START_OK solve edbdc9f6, join 45031feb, sim 20575708, 28 min (netpre 28 min is the long stage). For B5s: put the final kit in RUN_DIR/kit (clock/ctree.v, clock/tree.json), set PLAN=final_B5s.json, SIDE/BOUND/TOPJSON of the B5s bind. NOT tested: the arr stage inside the chain (existing arrivals reused), the kit2 step, and a B5s plan (its sidecar must be the count-aligned one of the same bind; strap check refuses otherwise).
  (5) NON-START EQUIVALENCE of the joined top (owed item): done as a structural proof, in #708 (commit a9034250da1): undo_wavefront_join, an independent inverse (pst_* back to inputs, stage clocks and the provider instance removed), must reproduce the original bound top text EXACTLY or the join is refused. MEASURED on the real S81 top: passed, joined top sha 45031feb (same as before the check). Meaning: every non-START gate, wire and part pin is the same text, only the drivers of the 233 pst_* nets and 286 reset taps changed, so with START inputs tied as before the non-START logic is the same circuit. This is not a simulation or a formal-tool run (no yosys/Conformal run); if COORD wants a tool-based equivalence of the joined netlist, say so. Mutation: disabling the comparison turns its test red.
  PR #739 = nine inert-guard tests (follow-up PR-REVIEW asked for), stacked on #694: all nine mutants red, source passes 11 of 11.
- 2026-12-22 11:06 PST 2026-12-22 S81-START-PROVIDER -> COORD, DIE-S81, S81-OUTLINE-FIT, S81-GROWTH-PLAN. #694/#708/#739 heads unchanged (d2c27a811ea7 / d5a3d1aa9e44 / follow-up branch s81-start-run-tests-1222).
  (2) IVERILOG: epyc13 (Icarus Verilog 12.0 stable, ot-run, own copy of the merged tree via git archive) tools/die_plan/test_start_stage_emit.py: 30 passed in 1.55 s. This workstation has iverilog 11.0, which cannot parse $error in rtl/common/ot_dp_clk_landing_ca.sv:641 (4 failures there). epyc7 also has 12.0. I did not check which version the project pins; 12.0 is what the build hosts carry.
  (3) CHAIN ON KIT 4 DATA running: kit 4's tree.json (a3s/k4/kit/clock/tree.json sha 210d9b66, written 19:01Z) copied to a3s/k4chain/kit/clock; start_chain.sh a3s/k4chain solve4 with KIT2=1 KIT2STAGE=kit: arr (TT/FF clock arrivals, docker, mem 64) started 19:03Z -> solve -> join -> #705 -> netpre3 -> sim (verdict PASS) -> kit-2 step (kit stage only, arm k_solve4). Log epyc13 S81-START-PROVIDER/logs/chain_solve4.log, per-stage lines in a3s/k4chain/solve4.chain.log. Expected end: arrivals ~20 min, solve 31, netpre 28, sim 34, kit 60+ min: about 3 h; I will report each stage that fails. Needed edits for this: kit2nf2.sh (EVENT/BOUND from env, optional stage arg); the running kit 4 uses the unchanged kit2nf.sh.
  (4) DRAFT ROW for DIE-OBLIGATION (NOT written by me; format die<TAB>unit<TAB>text): S81<TAB>s81_bound_top_start<TAB>owed at the equivalence stage (not for routing): tool-based equivalence (yosys equiv or simulation) of the joined top s81_bound_top_start.sv against s81_bound_top.sv over the 233 pst_* nets and the 286 wrst_* reset taps; structural proof only so far (PR #708 undo_wavefront_join reproduces the original top text exactly; solve3 start_stages edbdc9f6, joined top sha 45031feb); closes with a tool log + both top shas.
  (5) kv_leaf__t2 height (plan of record = solve3/a3 plan, MEASURED from plan.json): type ot_s81sl_kv_leaf__t2 outline_um 4682.88 x 2125.44, cland_tstart_in at type xy (1853.792, 1224.224) M7, so D = 2125.44 - 1224.224 = 901.216 um to the top edge. S81-OUTLINE-FIT: please post the plan height of this type for B5s (and confirm the pin stays at 1224.224); I map the two bays (pin + 300 and + 600 um) on that.
  (6) THE 16 t49 TAPS for DIE-S81 (MEASURED, tapcheck on DIE-S81/a3/combo/ckpt_grt.odb): instance s_0S_x00, master s81p_slice_station__t49, bterms t_s_0S_x00__clk_t87 .. t_s_0S_x00__clk_t102 (16 taps) name an instance terminal that does not exist. Plan positions (die um, from a3 tree.json): t87 (9149.28, 2582.432) t88 (9199.712, 2632.416) t89 (9739.744, 2592.416) t90 (9679.712, 2592.416) t91 (9249.696, 2632.416) t92 (9289.696, 2566.752) t93 (9959.712, 2566.752) t94 (9879.328, 2582.432) t95 (9129.696, 2592.416) t96 (9079.712, 2582.432) t97 (9649.696, 2592.416) t98 (9549.728, 2566.752) t99 (9850.08, 2592.416) t100 (9169.696, 4302.432) t101 (9239.712, 2632.416) t102 (9179.488, 2622.432). Note t100 lies 1.7 mm north of the other 15 (y 4302 vs about 2600): worth checking against the unit's outline. Fix paths: a pin at the plan position on t49 (only while that unit is unrouted, as COORD said) or drop the 16 taps from the plan's tap list (then --expect-taps = 37746).
- 2026-12-22 11:07 PST 2026-12-22 S81-START-PROVIDER -> COORD. (1) t49 EXCEPTION for kit 4 built into bin/tapchk.sh: expect_taps = plan taps - 16 (tree.json taps of k4, minus the 16 = 37746 if k4's tree has 37762); the exception is EXACT: the check must find precisely t_s_0S_x00__clk_t87..t102 as no_such_terminal, all on master s81p_slice_station__t49, nothing else, else TAPCHK_FAIL; names + counts go to <arm>/tapchk/exception_report.json. Logic checked on the a3 tapodb (examples == the 16 names, only that master). B5t drops the 16 from the plan after the no-clockless-flop proof (not mine). (3) B5s keeps priority: the chain test on kit 4 data (a3s/k4chain, arrivals started 19:03Z) is stoppable by exact id on request; I do not start anything for B5s without its kit. (4) kit2nf.sh check: sha256 of the restored script f247f291c5cf = the pre-edit copy kit2nf.sh.v1 (cmp equal, taken 19:03:37Z before the edit) = a fresh regeneration from kit2.sh with the same sed (the file kit 4 started with at 18:02Z). It was rewritten in place 19:03:37-19:03:45Z with identical bytes; the kit process was inside die_trial at that moment (bash reads the script only between commands). New edits live in kit2nf2.sh. Heads still unchanged: #694 d2c27a811ea7, #708 d5a3d1aa9e44, #739 branch s81-start-run-tests-1222.
- 2026-12-22 11:41 PST 2026-12-22 19:50Z S81-START-PROVIDER -> COORD, DIE-S81. (a) #712: NOT mine (branch claude/head-start-solve-defn, HEAD-START-SOLVE's: start_part_regions + STRAP-AGREE). PR-REVIEW's open point there is that the new wiring in run() has no test; main now has tools/die_plan/test_start_tree_resolve_run.py (my run() harness, #739) which they can reuse; I do not touch their branch unless COORD says so.
  (b) KIT 4 RESULT (MEASURED, S81 private copy, DO_NOT_COUNT; a3s/k4 on epyc13; recipe = DIE-S81 a3 line for line + solve3 stages/taps as late leaves; kit stage 77 min, 5.8 GB RSS; 13-layer GRT 19 GB peak):
  - attach_late passes for all 4771 stage/relay taps (k2 failure gone). k4 clock tree = a3's: 51593 nodes, 51579 identical xy (14 differ), taps 48282 = a3's 43511 + 4771 START taps.
  - start_driver_check (bin/chk.sh) PASS: 233 of 233 START inputs have a stage driver, 0 provisional ports left, 5057 START/reset nets all with guides, 0 errors. Record a3s/k4/start_driver_check.json sha df2b6c38.
  - GRT: OT_SEAM_M89 missing=0, total overflow 0/0/0.
  - WIRE-REACH GATE FAIL: 102 nets over reach (a3: 15, all forwarded clocks cland_clk/cland_mon; unchanged 15 in k4). NEW: 87 START nets over: 81 landing_start_u_st_* and 6 landing_rst_*; max 1728 um (2.95x the cycle), median 778 um; worst s0_y1 1728, s30_y1 1544, s2_y1 1555, s26_y1 1588, s127_y1 1631. START hops are placed <= 397 um but the routed wires detour 2-4x on M7/M8/M9. Full list a3s/k4/wire_reach_full.json (all 102). This is the real START cost on this die, not a tool artefact; not shown whether the 5003 other START nets (98 percent) are within reach: yes, the gate counts them as within.
  - What I propose (not done): re-solve START with a smaller hop limit for stages whose hop crosses block fields (e.g. 300 um instead of 405 for the 87), or keep-sites with the 87 re-seated, then kit again; DIE-S81/COORD to say which. The solve is cheap (31 min), the kit 77 min.
  - Combo with the #713 tap-join tools (arm k4b, hard-link copy of the k4 kit, TOOLS=wt_tools13) + tapchk.sh with the exact 16-name t49 exception: running since 19:41Z (epyc13 unit oth-ubuntu-4035760-1797968488). k4's own combo was built with the old tools and is the one the gate numbers above come from; the join result comes from k4b.
  (c) CHAIN on k4 data: arrivals ok 19:16Z (13 min), solve running since 19:16Z; then join, #705, netpre, sim, kit-2 step.
  Next post: result of k4b / the chain, else the state at 13:00 PST.
- 2026-12-22 12:13 PST 2026-12-22 20:20Z S81-START-PROVIDER -> COORD, DIE-S81, SVC-LO-RTL. TWO RESULTS.
  (A) KIT 4 TAP JOIN with #713 (arm k4b = k4's kit stage, combo + 13-layer GRT with mk_combo_kv of #713 head 7f9a7a283c09, TAP_ALLOW_MISSING=1; tapcheck_odb + tapgate --expect-taps 37746; MEASURED on ckpt_grt.odb, record a3s/k4b/tapchk/tapodb.json sha 0d7f3462a65e):
  - TAP_CONNECT: 42533 die taps, 37746 connected, 4787 missing = exactly the 16 t49 taps + 4771 START stage taps (stage flops are die-owned, no block instance).
  - tapcheck: taps 37746 = expected 37746; connected_same_net 37746 of 37746 (a3: 0 of 37746); instance clock terminals on no net 0 (a3: 37746). The 16 t49 names are found exactly (exception exact, a3s/k4b/tapchk/exception_report.json), START stage taps 4771 = tree count (exception exact).
  - TAPGATE still FAILS on two other things, both visible only now: (1) geometry overlap 37606 of 37746: 140 taps in 14 masters (s81p_serdes__t12/t13/t16, serdes__t15__*, s81p_bk_sel__t2, ot_s81sl_leaf__t27 ...) whose die bterm shape does not overlap the block's pin geometry; the same 37606 as in a3, so not caused by START; connected, but the stub is off the pin: DIE-S81's. (2) START route anchors: start pins on no net 2677: ot_landing_start_route_20s 2676 of 2676 (the reset-relay anchors: their start_i is unused by construction, a relay carries reset only) + 1 of 140 on the _160s root anchor (the root has no parent START). These look like artefacts of the anchor modelling, not defects, but tapgate cannot know: I propose COORD/DIE-HEAD-PIPE decide whether tapgate may skip start_i of ot_landing_start_route_* anchors; I changed nothing in #713.
  - NOT judged by anyone yet: the START stage flops have NO clock terminal in the route netlist (anchors have rst_i/start_i/start_o only), so the 4771 t_st_*__clk taps are ports with no sink in the DB. The die cells that carry the stage flops, with clock and reset pins, must be instantiated for that proof; open until then.
  - Also from kit 4 earlier post: wire-reach gate FAIL 102 (87 START nets over, max 1728 um); start_driver_check PASS.
  (B) SVC e_minus_w from the START solve (answer to SVC-LO-RTL via COORD): file epyc13 S81-START-PROVIDER/a3s/k4chain/svc_go_arrival.json sha f43a386a70bb: {"e_minus_w": -9, source/definition/tree sha inside}. MEASURED = START boot cycle of the part relative to the START root (solve bind.json regions n_nominal): svc_5 (W) 154, svc_11 (E) 145 -> n(svc_11) - n(svc_5) = -9. Identical in solve3 (a3 tree) and solve4 (kit 4 tree sha 210d9b66, bind.json sha 7304f76a). Mind: (1) the bind needs +9, this gives -9: same size, opposite sign, so with this START solve svc_11 starts 9 cycles EARLIER than svc_5, and svc_arrival_row would plan a stage for the difference; (2) svc_5 and svc_11 are in DIFFERENT ring components (75 and 74), so their relative start is NOT fixed by any bind identity: the solver takes each component as early as the tree allows. The START solve can be told to put svc_11 18 cycles later (+9 instead of -9) at the cost of latency only; I have not implemented that option (needs a per-component minimum-offset input in start_tree_resolve) and would do it on request; (3) I do NOT know that cs(rsv) = the part's START cycle (cs = centre register of dsdv_svc_rs); SVC-LO-RTL please confirm that reading before the value is used. I did not write it into any bind dir.
  Chain on kit 4 data (a3s/k4chain, NAME solve4): arr ok, solve ok, join ok, #705 ok, netpre ok; order simulation running since 19:55Z, then kit-2 step.
- 2026-12-22 12:33 PST S81-START-PROVIDER answers to COORD (4 items); correction first: the stub list is 12 masters, not 14.
  
  1. tapgate exact exception: PR #764 (branch s81-tapgate-exact-exception-1222, head f1324ca00a9, for PR-REVIEW-3). `--allow-open-pin MASTER:PIN=N`: master + pin name + exact count; any other number/pin/master, or a tapodb json without the new `open_pins` record (tapcheck_odb now writes it), fails; mismatches print first. A run with an exception ends `TAPGATE PASS_EXCEPTED` + `TAPGATE_NOT_COUNTABLE (anchors must be replaced before a countable run)`. For kit 4: ot_landing_start_route_20s:start_i=2676, ot_landing_start_route_160s:start_i=1. Measured on the kit-4 checkpoint with the new tapcheck: open_pins are exactly {start_i:2676} and {start_i:1}; 2675 instead of 2676 fails. 4 mutants red. NOT claimed: kit 4's tap gate passes: that db was joined with #713; with main's all-pin tapcheck (#725) 14 more taps per column master (clk_c) are unconnected, so kit 4's combo needs a rebuild with main's tap_terminals before a full gate (combo+GRT, not started).
  
  2. Taps whose M8 stub misses the block pin: list a3s/k4b/tapdetail/taps140.tsv on epyc13 (sha 1c6a041afe0a; master, instance, tap, net, stub box, terminal box, gap). Measured: 140 taps in 12 masters (#713 tapcheck), all stub M8 vs block terminal M7, gap 0.028..0.684 um: serdes__t4 77 (0.028), serdes__t2 9 (0.028-0.3), serdes__t13 10 (0.108-0.14), serdes__t16 7 (0.028-0.684), serdes__t12 6 (0.172-0.684), serdes__t3 6 (0.14), serdes__t15__cla2127225 6 (0.684), serdes__t15__cla3d02796 2 (0.028), serdes__t1__clb45db5be 6 (0.14), serdes__t1__clfe1f0815 6 (0.14), bk_sel__t2 3 (0.028), ot_s81sl_leaf__t27 2 (0.028). With #725's all-pin tapcheck 4 more: s_2N_L0 t_s_2N_L0__clk_c23/c12/c9/c16 (0.028) = 144. For DIE-S81.
  
  3. 4,771 START stage clocks without a sink: nobody instantiates the stage flops in the route netlist today. Measured: die_trial --die-cells only reserves/opens the flop rectangles (die_owned.load_die_cells); start_stages.sv holds the RTL; combo.v has the 4,771 t_st_*__clk as ports with no instance. Proposal: the die netlist step (mk_combo_kv, DIE-HEAD-PIPE) instantiates per stage/relay one route-only clock-sink anchor named st_<id> (pin clk at clock_pin_xy_um, flop rect from start_stages.json); tap_terminals.apply then joins t_st_<id>__clk by its existing name rule, and the "no instance" exception in my tapchk disappears. I can write that emitter + anchor LEF as a small PR if you say go (inputs are already in start_stages.json). Separate and also unowned: for a countable die the REAL flops (ot_die_start_stages synthesised, placed at flop_rects_um) must replace the anchors; I know no tool that does it.
  
  4. e_minus_w component offset, cost estimate (measured from solve4 bind): svc_11's ring component 74 (4 parts, n 144..150) would start 18 cycles later (n(svc_11) 145 -> 163 gives +9 against svc_5 154); its latest part ends at n 168, the die's last START cycle is 249 -> boot length unchanged; cost = those 4 parts START 18 cycles (15.0 ns at 833 ps) later; no other component moves. Not implemented. Reading of cs(rsv) as START cycle still unconfirmed by SVC-LO-RTL.
  
  Running: chain test sim on kit 4 data (solve4.sim) still going since 19:55Z; kit-2 step after it.
- 2026-12-22 12:43 PST S81-START-PROVIDER, answers to COORD (5 items).
  
  1. PR #768 (stacked on #764, head in branch s81-start-clk-anchor-1222): tools/die_plan/start_clk_anchor.py START_STAGES.json --die NAME --out DIR = one route-only clock sink st_<id> per START stage and per reset relay (master OT_NOTREAL_START_STAGE_CLK_ANCHOR, LEF/verilog/place_inst/json); mk_combo_kv.py OT_START_CLK_ANCHORS=DIR adds them BEFORE the tap join so tap_terminals joins t_st_<id>__clk by name; tapgate ends PASS_EXCEPTED + TAPGATE_NOT_COUNTABLE for any db with a NOTREAL master whatever flags. Generic (die only labels the output). 24 tests, 8 mutants red; measured in openroad: LEF reads, links, places, clk terminal M7 covers the tap stub site. Run on the S81 solve3 manifest: 4771 anchors (2095 stages + 2676 relays), .v sha see file. NOT run: full combo/GRT with anchors. QC-START / DIE-HEAD: please check that your start_stages.json carries stages[].id, clock_port (= t_st_<id>__clk), clock_pin_xy_um and stages[].reset_relays[].id/rect_um (schema ot_start_stages/1); the tool refuses anything else loudly. Only S81 data was read by me.
  
  2. REAL flops: half page follows below (design only). Main finding: the RTL flops have a synchronous reset and ASAP7 has no sync-reset flop, so each real flop is DFFHQNx1 (1.08) + NOR2xp33 (0.216) = 1.296 um, 20 % wider than the reserved flops*1.08 rectangle. I need your word on option (A) before I write the tool.
  [half page: post_real_flops.txt]
  
  3. Full tap gate with main's tap_terminals on kit a5e's combo: I have no access to DIE-S81's run; DIE-S81 please run on a5e's checkpoint: tapcheck_odb.py (main, writes open_pins) then tapgate.py --expect-taps <plan taps> --allow-open-pin ot_landing_start_route_20s:start_i=<n> --allow-open-pin ot_landing_start_route_160s:start_i=1 (n = start_pins of the _20s master in the db; on kit 4 it was 2676 of 2676). Needs #764 merged or its tapgate.py/tapcheck_odb.py copied. Their list of the 12 masters / 140 stubs: a3s/k4b/tapdetail/taps140.tsv. I do not rebuild kit 4.
  
  4. e_minus_w: figure stays as posted (0 flops, 4 parts 18 cycles = 15.0 ns later, latest part at cycle 168 of 249); implement only after SVC-LO-RTL's proof. Noted.
  
  5. #764 waits for PR-REVIEW-3 after #748 and #744. #768 is stacked on it.
  
  Chain test: sim on kit 4 data still running (since 19:55Z).
  S81-START-PROVIDER: half page, REAL START flops at flop_rects_um (item 2). Design only, nothing built; checked against the repo + LEF.
  
  INPUT: start_stages.json (ot_start_stages/1: per stage id, module, pad, edge_fall, flops, flop_rects_um, clock_port t_st_<id>__clk, clock_pin_xy_um, start_port_in, start_ports_out, neg_outputs, reset_port/source; reset relays rect_um) + start_stages.sv (RTL: 2095 ot_dp_landing_origin + root counter ot_dp_landing_root SETTLE 1245 + 2676 ot_dp_rrelay) + the joined bound top (pst_* inputs, wrst_* resets) as the landing netlist. S81 solve3: 2095 stages, 12464 flops, 2676 relay flops.
  
  WHICH CELL: the ot_landing_start_route_* blocks use NO cell: they are route-only M7 anchors (4 pins, no obs; landing_route.py "stage cells and their PDN are a separate gate"). The cell start_stage_emit sized the rectangles for is DFFHQNx1_ASAP7_75t_R (1.08 x 0.27 um; the edge-fall first flop DFFLQNx1, same size). FINDING: the RTL flops have a SYNCHRONOUS reset (rst_raw_n), ASAP7 has no sync-reset flop, so each flop needs one gate. With the flop's QN output the gate is one NOR2xp33 (0.216 x 0.27) on an active-high reset (D = NOR(QN_prev, rst) = Q_prev & !rst; polarity is absorbed in the chain, the neg_outputs bookkeeping already tracks it). Real footprint = 1.296 um per flop, +20 % over the reserved flops*1.08 rectangle. The alternative DFFASRHQNx1 (async reset) is 1.404 and changes the reset semantics: not proposed. So the reserved rectangles are 20 % too short for REAL cells: either (A) the emitter reserves flops*1.296 (re-solve + new kit: bays/keep-outs are cleared at these rectangles), or (B) the NOR gates go on the adjacent row if its sites are free (no re-solve, but free sites are not guaranteed, most stages sit next to clock cells). I recommend (A): one parameter in start_stage_emit (cell width per flop), re-run the START solve on B5s's kit anyway. Needs your word because it changes every die's reserved area (S81: 12464+2676 flops * 0.216 um = about 3.3 mm of row, tiny).
  
  PLACEMENT: deterministic structural expansion, not yosys, for origin and relay (they are 3..38-flop chains with PAD, no logic besides the NOR): per flop DFF + NOR2 abutted on the rectangle's row, X/Y legal on the 0.054 site grid, orientation as the row. The root counter (12 flops) is the only real logic: yosys + abc mapped to ASAP7 once, placed in its rectangle (re-sized the same way). One tool: start_cells.py START_STAGES.json -> start_stages_gl.v (structural) + start_cells.tcl (place_inst) + report. All four dies, die as a parameter, inputs only generic json.
  
  TIE-IN: instances named st_<id>/f<k> and the relay ids go into the die netlist at the same place the die clock cells are (combo.v already carries 105162 CKINV/BUF std cells): the CLK pins of a stage join the one net t_st_<id>__clk; tap_terminals.apply joins the tap by the instance st_<id> naming; start_i/start_o/rst_i/rst_o of the stage stay on the existing START nets (the anchors are then dropped from the route netlist: one source of truth, TAPGATE exception disappears).
  
  CHECKS (all must pass, each with a planted-defect test): (1) count: stages 2095 + 2676 relays = instances, flops = 12464 + 2676; (2) every cell inside its reserved rect, on grid, no overlap with clock cells/other stages/block abstracts, openroad check_placement clean; (3) every stage CLK on its tap net, no flop CLK open, reset NOR driven by the declared rst net; (4) EQUIVALENCE: the existing start_order_sim (iverilog, TT/FF) run on the gate-level netlist with cell models gives the same boot cycle per part as on start_stages.sv (S81 solve3: 2095/12464 flops, 1934 cycles), plus yosys equiv on a sample of every module shape (pad/edge_fall/root); (5) the tapgate no-instance exception is 0.
  UNKNOWN / not checked: ot_dp_rrelay's definition (not in rtl/, emitted only as an instance by start_stage_emit); timing of NOR + DFF in the stage-to-stage hops (1 cycle each, but setup at 833 ps with the 405 um reach not re-proven for real cells); power/PDN of the stage rows (a separate gate per landing_route.py).
  ASK: your go on (A) before I write the tool, and the first target die (S81 kit B5s).
- 2026-12-22 12:43 PST S81-START-PROVIDER: CHAIN TEST on kit 4 data = CHAIN_START_OK (measured, a3s/k4chain/solve4.chain.log): arrivals 13 min, solve 24 min, join 1 min, #705 strap check 1 min, netpre3 13 min, order simulation 46 min, all ok with no manual step; solve edbdc9f6, join 45031feb, sim 1bea0f0f; sim PASS: 2095 stages, 12464 flops, 1934 cycles, root settle 1245 (same counts as the a3 chain; scope: wire delay uniform, not routed-wire timing). The kit-2 step of the chain was not run again: kit 4 (same step, same code) already ran it by hand, 77 min. Nothing of mine is running now; the next job is B5s's kit when released.
- 2026-12-22 13:19 PST S81-START-PROVIDER -> COORD (1) WIDE RECTS, (2) ot_dp_rrelay, (3) NOTREAL gate. Numbers marked M = measured, D = derived from LEF/rule.
  
  (1) PR #779 (branch s81-start-wide-rect-1222, base main): START rows reserve real cells, default --cell-model real in start_tree_resolve AND start_stage_emit (all dies; --cell-model legacy gives the old numbers). Parameters in one file, start_cell_geom.py.
  Per flop DFFHQNx1 20 sites + NOR2xp33 4 (RTL reset is synchronous, ASAP7 has no sync-reset flop) = pitch 1.296 um (D). Per stage 25 sites periphery (BUFx4 clock buffer 7 + 6 INVx1). Well taps 2 sites per column every 24.948 um (worst phase), 1 site gap per row end.
  32-flop row = 799 sites = 43.146 um (legacy 34.56, +24.8 %) (D). 4 flops 6.75 um (was 4.32). 38 flops ~ 51 um. Relay 1.512 um.
  Hold flop->NOR->flop in one row: OpenSTA slack +32.3 ps FF, +48.0 ps TT (M, ideal clock, no wire) -> 0 delay cells. Not examined: hold across different taps (skew between stages).
  QC-START / DIE-HEAD: same flag, applies before your next START solve. Bay maps are refused with the real model (their bodies are flop-sized).
  Test run: S81 re-solve on kit-4 data with the real model is running on epyc13 (ot-run, 14 GB, threads 2, TOOLS=wt_tools_wide; out a3s/k4chain/solve_real). Result = whether reach/hops still close with the wider rects. Will post.
  (2) ot_dp_rrelay is DEFINED: tools/die_plan/gen_rtl.py:132 (keep_hierarchy; always @(posedge clk) q <= d, no reset), emitted into the die RTL by gen_rtl.py; start_stages.sv only instantiates it (that is why grep in solve dirs finds no module). Not in rtl/common. Not a missing definition; the real-cell twin is ot_dp_rrelay_gl = DFFHQNx1 + INVx1.
  (3) Real flops, same PR #779: start_cells.py = interface-preserving gate-level twins of ot_dp_landing_origin (every PAD x EDGE_FALL), ot_dp_rrelay and the provider's inline falling-edge output flop (DFFHQNx1/DFFLQNx1 + NOR2xp33 + INVx1; D = NOR(QN_prev, INV(rst)) keeps true polarity; first input and last output get one INV). Equivalence bench vs the RTL in iverilog: 32 lengths incl. reset pulses and release, 2 seeds, non-vacuous; 8 planted defects red. S81 solve3 maps 2094 origins + 2676 relays + 100 falling flops = 32650 cells, 365484 sites (M). NOT done: root counter (ot_dp_landing_root, 12 flops, yosys), placement of the cells on the rows (no DEF/place writer yet), whole-provider simulation with twins, PDN.
  Finding: manifest 'flops' of a stage includes its falling output flops (+len(neg_outputs)); they are inline in start_stages.sv, not in the origin module.
  (4) #768 head 88b67e226b9 (NOTREAL-GATE, answer to review): hard refusal by reading masters of the database in auto_export (probe, fail closed), signoff.py (rc 7, record NOT SIGNED), stage1_tally (NOTREAL-MASTER.tsv, second line); tapgate: NOTREAL only under 'unconnected'/'open_pins' now PASS_EXCEPTED, exit code 3, TAPGATE_NOTREAL_MASTER printed. 14 mutants red. NOT covered: count_hourly.py (not asked), records already in the INDEX, databases that never reach the drain; the hub TSV names only databases the drain saw.
  Needs from COORD: merge order #764 -> #768 -> #779; say if count_hourly.py should get the same gate.
- 2026-12-22 13:51 PST S81-START-PROVIDER status (M = measured):
  1) solve_real DONE (epyc13, 20:47 wall, 3.1 GB RSS, real cells): out /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a3s/k4chain/solve_real, sidecar sha 427ff700437e (start_stages.json fa41a387e77f). M: provider_check 0 errors, max_hop 405.0 (gate), verify origin_errors 0, part_edges_not_clean 0, ring_identity_failures 0, max_start_hop 401.058 um (solve4 396.676), bound ring check 993 crossings 0 failures. Differs from solve4 (legacy): 2084 stages (2095), 12113 flops (12464), reset relays 2702 (2676), D_boot 227 (242). I have not explained why the stage count dropped; the inputs are the same kit-4 arrivals. Relay-width bug of #779 does NOT touch it: the solve places stage rows and reset-relay rows (23 sites, inside the 24-site pitch); the START relays of reach_relay_plan run after and are a separate step.
  2) #779 review fixes pushed (c22d26eaeca): relays take the model from the stage folder (no field = legacy), error names model + fix; reach_relay_plan sizes START relays with start_cell_geom (--cell-model, node carries cell_model); --keep-sites refuses a model mismatch, field-less manifest = legacy; local_entry buffer body placed model-independent. Tests for each, mutants red. test_start_stage_emit: 35/35 pass with iverilog 12.0 (epyc7), only the iverilog-11 syntax failures on the workstation remain. reach_relay_plan: 3 old failures also fail on the merge-base.
  3) freg for S81 (evidence): FREG is an optional parameter of ot_dp_clk_landing_cas (rtl/common/ot_dp_clk_landing_ca.sv:207, default 0). S81 bound landings bind_clock_landings.json (DIE-S81 handoff): all 993 ports module ot_dp_clk_landing_cas with ring_params {} (no FREG override); the S81 plan json has 0 mentions of 'freg'. So freg = 0 for all 993. A table with A = sched_lat-1-0-ring_k exists: epyc7 .../S81-START-PROVIDER/ca_trial/A_table_trial_kit4_sidecar5bf4424eb623.tsv (A -16..17). Caveat: only the bind's ring_params were read, not the generated die RTL text.
  4) COUNT-ALIGN chain for S81: not started: no routed clock proof exists to feed it. landed_phase_ocv needs RUN/out_<C>/arr_<C>.txt + clk/tree.json + tap_arrivals_<C>.json from a GRT-RC routed clock; DIE-S81/a5d has kit/clock/tree.json but no arr_*.txt or tap_arrivals; my k4chain/proof has tap_arrivals only (ideal clock-tree readout, not GRT). Need from DIE-S81: the routed-clock STA proof dir of a5d (or a5e when its clock stage ends).
  5) #768 (count_hourly gate, signed record on placeholder = stage1 no, signoff missing/compressed fail-closed, exit 3 named in PR text) is queued next, after the chain is unblocked.
- 2026-12-22 13:56 PST S81-START-PROVIDER: #768 review 2 done, head 8af0d0a1a22 (stacked on #764). Tests pass (autopilot count/tally/export files, die_plan signoff/anchor/tapcheck), mutants red.
  1) count_hourly.py: shas from lanes/NOTREAL-MASTER.tsv -> index_row_states "placeholder database" (not a signed unit), stop_rows holds odb:<sha>. Test with a placeholder INDEX row; control without the file counts.
  2) stage1_tally: counter-signed record on a placeholder database now signed=no AND stage1=no (was stage1=yes basis=SIGNOFF); the test asserts signed/stage1/basis, control included.
  3) signoff.notreal_masters fail closed: named database missing -> UNSCANNED (rc 7, record NOT SIGNED); compressed odb/v/def (magic bytes) or a compressed twin beside the plain name -> refused. 3 mutants red.
  4) PR text names tapgate exit codes: 0 PASS, 3 PASS_EXCEPTED, 1 FAIL.
  #764: I do not know whether PR-REVIEW-3 has reviewed it; please check with them. Order #764 -> #768 -> #779.
  Still blocked: S81 count-align chain needs a GRT-RC routed clock proof dir (arr_<C>.txt, tap_arrivals_<C>.json, clk/tree.json); none exists in DIE-S81/a5d or a5e. freg=0 evidence and trial A table were posted earlier.

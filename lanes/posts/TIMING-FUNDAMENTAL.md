# TIMING-FUNDAMENTAL

## 1. Independent answer, written 12-03 04:08 PST (hub clock) BEFORE reading AUTOCLOSE.md / tools/die_plan/autoclose* (not opened yet)

Evidence used so far: TYPE-STATUS 12-03 03:41, PLACE-CAUSES 12-01 (94 types, worst <=500 failing endpoints each), and a new
read-only register-loop census of the same placed DBs (tool: ~/TIMING-FUNDAMENTAL/tool/loop_census.py, SCCs of the instance graph).

Answer: YES, in principle, and it is a theorem, not a hope. A setup check asks that a value cross one launch->capture arc in
one period. There are only two ways out: make the arc faster (placement, sizing, VT: no guarantee) or give the value more
clock edges. The second is governed by retiming theory (Leiserson-Saxe): with freedom to add latency at a block's boundary
the minimum period is  max( largest atomic delay ,  max over register cycles of  cycle delay / registers on the cycle ).
"Any added cycles are fine" removes every feed-forward term. "Lower rate / interleaving is fine" (C-slow: C registers where
there was one, or the same loop stepped every C-th cycle) multiplies the registers on every cycle by C and removes every
loop term. What is left is the largest atomic delay: one cell + one unrepeated wire segment, or one macro arc; a macro arc
longer than a period is covered by holding its address C cycles (multi-cycle access by construction). So for every class
there is an exact construction; the real work is (a) knowing which class each failing arc is in, mechanically, from the
netlist graph, (b) keeping the books on latency/rate per port so the compiler can follow, (c) doing it on the PLACED design,
because the measured delay is wire + repeaters (PLACE-CAUSES: logic cells are 9% of the worst-path delay), so a logic-only
(pre-placement) retimer cannot see it.

Mechanism per class (predictions; shares come in section 2 from measurement):
 FF   feed-forward flop->flop (start and end on no common register cycle): cut-set register insertion with lag bookkeeping.
      Take a node on the failing path, X = its forward closure in the netlist graph; put one flop on EVERY edge entering X.
      Exact always (it is a legal retiming lag of -1 on X); outputs inside X come one cycle later, the per-port lag table goes
      to the compiler. Flops go where repeaters already sit (a repeater becomes a flop). Cost: cycles + flops + clock load; no rate.
 LOOP start and end on a common register cycle with k registers. First check the loop is really long: predicted that most
      failing loop arcs are small loops (few cells) whose path was dragged away by placement (PLACE-CAUSES class f, ends 4 um
      apart, path 1.6 mm). Construction: every standard-cell SCC is placed as one cluster, so a loop has no long wire and every
      long wire is feed-forward by construction. Only a loop that is physically forced to be long (through fixed macros/ports,
      or a back-pressure chain across the tile) needs more: relay station on a valid/ready channel (exact, no rate loss), or
      rate 1/C on that loop (clock-enable every C-th cycle + multicycle-C constraints; C-slow if the idle slots should carry
      other contexts). Exact iff every signal entering/leaving the slowed island is elastic or scheduled on its tick.
 MACRO path starts at a macro clk->q or ends at a macro pin: boundary flops seated at the pins (latency +1 per side, FF rule);
      if the arc itself exceeds the period: C-cycle access (address held, capture on the C-th edge), rate 1/C on that port or
      C phase-interleaved banks.
 RESET/START recovery and reset-broadcast legs: a registered reset tree of any depth; exact iff the design is quiescent
      until every leaf is released (start held K cycles by the schedule). One-shot, no rate cost.
 PORT/LANDING paths from/to type ports: registered boundary with a fixed budget split so neither side depends on the other;
      most of today's port failures at place are ideal-clock artifacts (PLACE-CAUSES class d) and vanish at CTS.
 POST-ROUTE-ONLY misses (estimate passed, routed fails): not removable by construction with zero margin; removable by an
      automatic loop that re-measures after each stage and gives exactly the failing arcs one more cycle (FF) or one more
      C (LOOP), as an ECO. It terminates because every pass strictly shortens the worst register-to-register segment and the
      floor is one atomic delay.
What cannot be automatic (prediction): nothing in the timing itself. The non-automatic residue is the contract outside the
type: a port's lag or a loop's rate must be accepted by whatever talks to that port (compiler schedule, neighbour type, die
relay plan). That is one machine-readable table per type, but someone has to make the compiler and the die plan consume it
once. Second residue: exactness needs a proof per mechanism (sequential equivalence modulo the lag table), not per type.
Falsifier: if the failing loop arcs turn out to sit in LARGE loops (thousands of cells, or closed through fixed hard cores)
then clustering cannot shorten them and the price is real rate (1/C on a token-critical recurrence), not just cycles.

## 2. Measured classification (12-03 ~05:13 PST hub clock). Tool ~/TIMING-FUNDAMENTAL/tool/loop_census.py, data ~/TIMING-FUNDAMENTAL/{lc,lc_late}
Method: worst <=500 failing endpoints (< -42 ps, TT, kit's own session) per type; start/end kind from the stage DB; "loop" =
start and end in one strongly connected component of the instance graph. Two sets, counted separately (they overlap in types):
 A = 52 place-stage DBs of the PLACE-CAUSES set (42 others: DB gone), 18,097 endpoints (ideal clocks: PORT is mostly artifact).
 B = 43 of the 50 SETUP rows whose furthest stage is cts/grt/signoff (3 signoff, 21 grt, 19 cts), 15,058 endpoints.
 Not covered: 7 of 50 late rows (kit gone / no result base), 42 place DBs, all HBM (parked), types still RUNNING.
| class | A place | B late | types where it is the worst path (B) |
| PORT (type port start/end) | 6,328 35.0% | 3,815 25.3% (3,279 of them kv3_hub_Wi) | 1 |
| RESET (recovery / reset pin) | 1,071 5.9% | 1,006 6.7% | 4 |
| MACRO-ff (starts/ends on hard core or memory pin, no cycle) | 3,075 17.0% | 3,755 24.9% | 11 |
| MACRO-loop (same, and a cycle exists IF the core is treated as in->out transparent: upper bound) | 2,435 13.5% | 1,458 9.7% | 6 |
| LATCH-ff (hop/lockup latch start, half-cycle) | 509 2.8% | 870 5.8% | 1 |
| LOOP standard-cell only (k=1 / 2 / 3+) | 28 0.15% (2/16/10) | 9 0.06% (2/2/5) | 0 |
| FF but a cycle exists through a core | 300 1.7% | 71 0.5% | 0 |
| FF feed-forward flop->flop | 4,351 24.0% | 4,074 27.1% | 19 |
Clock-gate endpoints: 0. Cycles needed, from the measured slack (C = 1 + ceil((-42 - slack)/833)): set B: 15,007 of 15,058
endpoints need exactly one more cycle, 50 need two, 1 needs three; by type 39 of 42 close with +1, 41 with +2, worst
kv3_hub_Wi -1728 (C=4). Set A: 44 of 50 types +1, worst svc_hi -2611 (C=5).
Falsifier check of section 1: standard-cell loops are 0.06-0.15% of failing endpoints (prediction held: loops are not the
problem). The prediction "loops are small" FAILED for the macro class: every MACRO-loop endpoint in set B sits in one large
component (>5,000 instances) that closes through hard cores. Whether those are real recurrences needs the cores' internal
in->out register depth; my graph treats a core as transparent, so 9.7-13.5% is an upper bound, not a count of true loops.

## 3. Comparison with AUTOCLOSE (read only after sections 1-2 existed; main 9cb6272a6497, tools/die_plan/autoclose*)
Right: same theory for feed-forward (add-only retiming, min cut on the placed netlist, lag vector as a plan row, independent
certificate). Its measurements stand and correct my section 1 in two places: (i) register insertion after CTS/GRT is not
usable as built (new flops 100-890 um from a clock), so "one more flop per failing arc as a post-route ECO" is not free;
(ii) on col_h9_r0_p6 neither inserted arm reached -42 after GRT (-153 and -90 vs base -339): post-place closure did not
survive routing (median 240 ps lost place->GRT).
Stopped short: it reports loops through hard cores (2,913) and single macro arcs (4,690) as residue and stops; it waits for
plan owners to "grant" lanes; it runs one layer at post-place only. With the 12-03 owner decision those two residues are in
scope, and they are the 35-40% (MACRO-ff + MACRO-loop) that dominate the late-stage worst paths.
What is missing, as mechanism: a rate/multicycle construct, which needs no new flop on the long arc:
 - arc-level: launch side held C cycles, capture enabled on the C-th (phase counter + enables); setup multicycle C, hold C-1.
   Exact iff the enabled island's boundary is elastic or scheduled on the tick. Rate of that island 1/C.
 - type-level (always available, zero netlist change, valid on an already ROUTED DB): the type's clock root passes every
   C-th pulse; the type is then signed at C x 833 ps. Exact as a pure time stretch iff its ports are sampled on the tick.
   This is a priced integer clock relaxation of that type, nothing cleverer: tok/s of whatever serialises through it / C.
Honest limit: for a true recurrence no construction beats period >= loop delay / registers; C-slow returns throughput only
for independent contexts, never single-user latency. So the price of each slowed island is real and must come from
tools/uarch_model.py per type; I have NOT priced it yet.

## 4. Status
Done: independent answer, measured classification, comparison. NOT done: no mechanism implemented, no experiment run, nothing
merged, no post-route proof. Nothing of mine is running on the fleet.
Next (exact): (1) dump each hard core's port-to-port register depth from its signed netlist to turn MACRO-loop into true
loops vs feed-forward; (2) cheapest decisive physical test: col_h9_r0_p4__t1__cl8ef405e8__pv91095415 (routed, -148.7, all 18
failing endpoints MACRO-loop, hold -7.4): control = its signed-off-style STA as is; arm = phase-enable ECO on the 18 arcs
(C=2) through re-route and the same STA; (3) price C per type in uarch_model.

## 5. Running since 12-03 05:17 PST (hub clock) (three sonnet sub-lanes; results will be appended here)
- FALSIFIER on col_h9_r0_p4__t1__cl8ef405e8__pv91095415 (epyc8, outputs epyc8:/srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/fals,
  hub ~/TIMING-FUNDAMENTAL/fals/RESULT.md): C0 control = kit's own TT setup + FF hold sign-off sessions on the routed DB;
  arm A = same DB/SPEF + 2-cycle exception on the xa arcs only; arm B = tick flop + clock gate on the receiving bank as an ECO
  on a private DB copy, re-route, same STA. Kit is read-only.
- DEPTH: real input->output register depth of the hard cores behind the MACRO-loop class (hub ~/TIMING-FUNDAMENTAL/depth/RESULT.md).
- PRICE + EXACTNESS: what lane xa is, who consumes it, conditions for a 2-cycle lane or +1 stage to be exact; tok/s price of
  C=2/3 per block class from tools/uarch_model.py; whether independent contexts exist.
Note found while preparing (measured, pc/<type>/paths.tsv path 0): the worst arc of this type launches INSIDE a signed hard core
(ot_s81_sstn_base566 xa, clk->q arrival 612 ps) and has one 337 ps unbuffered routed segment; the launch flop cannot be given
an enable without re-hardening the core, so an arc-level phase enable can act on the capture side only, and the 2-cycle
reading is exact only if the lane's source is scheduled to hold each value two cycles. That is the exactness question for arm A/B.

## 6. Exactness + price result (sub-lane, 12-03 05:30 PST hub clock; source refs are to origin/main 98e7aaeb689; details in the lane report)
Lane xa of col_h9 (station core ot_s81_sstn_base566 -> relay u_y_xa_1_0 = ot_s81_rly, 283 bits = valid + 282 data) is a
feed-forward broadcast: no ready/credit/back-pressure; only status ORs run back. So for THIS type the "loop" label was the
transparent-core upper bound, not a recurrence.
- 2-cycle arc (C=2): NOT exact by a receiver-side tick alone. It needs the column's source to issue every 2nd cycle, each
  word held 2 cycles, every sink phase-aligned, xb/cc following: a schedule change. DERIVED price if the whole column field
  logic runs at C=2: about -35% S81 AR tok/s (C=3 about -52%). DERIVED, class span x C, ignores overlap.
- +1 stage on the hop: exact iff the whole word incl. valid is delayed, the co-travelling xb and cc streams get the same +1,
  the field emission/return calendar is shifted, and all col_h9 instances get it. DERIVED price about -0.03% AR tok/s.
  station_depth.py already asserts x/go/cfg move together, but only on the frame generator's netlist: the stage has to be
  emitted by the generator (frame_band_plan / station master), not patched into a kit. bind_latency.json does not cover it
  (intra-frame calendars are separate).
Consequence for the falsifier: the clock-gate arm is withdrawn (it would pass timing and be inexact). Arm B' = +1 flop stage
on xa mid-route, with matching +1 on xb and cc, no timing exception, ECO on a private DB copy, re-route, kit's own STA.
Arm A (2-cycle exception) stays as a timing-only measurement and is labelled NOT EXACT WITHOUT A SCHEDULE CHANGE.
General: +1 cycle prices are 0.003-0.35% per lane class (S81) / 0.013-0.15% (Qwen); C=2 prices are 5-35% per block class.
The workload has no cycle-interleavable contexts inside a block (a stage holds one job context; other users are pipelined
across stages), so C-slow returns nothing to single-user decode and little to aggregate rate. Rate is the expensive lever;
cycles are the cheap one. tools/uarch_model.py has no lane-hop or C knob; numbers come from the token-pass composition
tables (10-24 plan, not the current die).
Housekeeping: the sub-lane created and removed an empty untracked file /home/ubuntu/OpenTallas/conn2.py by mistake (gone).
The local checkout is about 12,100 commits behind origin/main.
- 2026-12-03 05:39 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-2754453 on tolerant-swine: rc=78 after 288 s, ended 05:39:26, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/macros_epyc13.log, cmd: --hosts epyc13 --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/KVT-HUB | class=NOT-RUN cause=NOT-RUN on epyc13: ot-heavy exit 75 (ot-run status 75)

## 7. Falsifier state (12-03, hub ~/TIMING-FUNDAMENTAL/fals/RESULT.md)
MEASURED on the routed DB, kit's own sessions: C0 control TT setup -148.66 (18 endpoints < -42), FF internal hold -7.43.
Arm A (2-cycle exception on xa arcs, -through form; -from rejected STA-1554): setup 0.00 / 0 endpoints, hold -7.43 unchanged.
Arm A is timing-only and NOT exact without a schedule change; it also leaves the hold miss.
Arm B' (+1 stage, complete cut): all 1,143 sinks of t0 xa/xb/cc (283x2 + 266x2 + 15x3, banks only) get exactly one new flop:
283 xa mid-route flops (distance to attached clock leaf 0.04 / 2.4 / 14.65 um min/med/max; 9 on a shared trunk), 274 + 532 + 45
front flops = 1,134 flops, plus 1,134 inverters (polarity), tie cells, ~16 reset buffers. Edit + in-DB cut check launched on
epyc8 (waiting for admission); then incremental re-route (kit's eco2 took 6.5 h), extraction, same unmodified TT/FF sessions.
NO post-route number for B' yet. Next step when it lands: read RESULT.md; if setup >= -42 and DRC 0, the same cut goes into
the frame generator (frame_band_plan / station master) with the calendar shift, not into kits.
Depth census (hard-core in->out register depth) still running: ~/TIMING-FUNDAMENTAL/depth/RESULT.md.
- 2026-12-03 06:10 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-3250548 on tolerant-swine: rc=78 after 602 s, ended 06:10:59, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/cd4_epyc9.log, cmd: --hosts epyc9 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/TOOL-LEC | class=NOT-RUN cause=NOT-RUN on epyc9: ot-heavy exit 75 (ot-run status 75)
- 2026-12-03 06:11 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-3249714 on tolerant-swine: rc=78 after 571 s, ended 06:11:03, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/cd4_epyc7.log, cmd: --hosts epyc7 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/LEC-AUTO | class=NOT-RUN cause=NOT-RUN on epyc7: ot-heavy exit 75 (ot-run status 75)
- 2026-12-03 06:15 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3400432-1796306839 on tolerant-swine: rc=0 after 492 s, ended 06:15:25, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/census_x1_p4.log, cmd: --hosts epyc8 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/kw43-wav
- 2026-12-03 06:15 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-3104693 on tolerant-swine: rc=78 after 577 s, ended 06:15:49, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/cd_epyc9.log, cmd: --hosts epyc9 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/RELEC-11 | class=NOT-RUN cause=NOT-RUN on epyc9: ot-heavy exit 75 (ot-run status 75)
- 2026-12-03 06:15 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-3103173 on tolerant-swine: rc=78 after 573 s, ended 06:15:51, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/cd_epyc7.log, cmd: --hosts epyc7 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/S81-INT- | class=NOT-RUN cause=NOT-RUN on epyc7: ot-heavy exit 75 (ot-run status 75)
- 2026-12-03 06:27 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-3165304 on tolerant-swine: rc=78 after 1146 s, ended 06:27:54, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/census_r1_epyc7.log, cmd: --hosts epyc7 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/kw43-wav | class=NOT-RUN cause=NOT-RUN on epyc7: ot-heavy exit 75 (ot-run status 75)
- 2026-12-03 06:31 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-3269712 on tolerant-swine: rc=78 after 1782 s, ended 06:31:36, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/census_r1_epyc9.log, cmd: --hosts epyc9 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/AUTOCLOS | class=NOT-RUN cause=NOT-RUN on epyc9: ot-heavy exit 75 (ot-run status 75)
- 2026-12-03 06:39 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-348965-1796308249 on tolerant-swine: rc=1 after 531 s, ended 06:39:34, log /home/ubuntu/TIMING-FUNDAMENTAL/logs/fals_bp_route.log, cmd: --hosts epyc8 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/kw43-wav | class=TOOL-TRACEBACK cause=Error: eco2_session.tcl, 12 couldn't read file "/tools/bplan.tcl": no such file or directory
- 2026-12-03 06:54 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-930174-1796309184 on tolerant-swine: rc=0 after 1132 s, ended 06:54:46, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/combo_epyc7.log, cmd: --hosts epyc7 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/kw43-wav
- 2026-12-03 07:05 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-1926768-1796310105 on tolerant-swine: rc=0 after 237 s, ended 07:05:36, log /home/ubuntu/TIMING-FUNDAMENTAL/logs/fals_bp_dry.log, cmd: --hosts epyc8 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/kw43-wav
- 2026-12-03 07:32 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-341371 on tolerant-swine: rc=78 after 1577 s, ended 07:32:12, log /home/ubuntu/TIMING-FUNDAMENTAL/depth/logs/combo_epyc9.log, cmd: --hosts epyc9 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/AUTOCLOS | class=NOT-RUN cause=NOT-RUN on epyc9: ot-heavy exit 75 (ot-run status 75)

## 8. Hard-core depth census (sub-lane, hub ~/TIMING-FUNDAMENTAL/depth/RESULT.md): the MACRO-loop upper bound, re-labelled
Late set, 1,458 MACRO-loop endpoints. INCOMPLETE: 788 (54%, 8 stage DBs on epyc9) not re-labelled, job never admitted (load cap);
resubmit depth/tool/census_host.sh with work/epyc9.list, then fin2.sh and compose.py.
Of the 670 censused (netlists + yosys of repo RTL where port names/widths match the bound view; internals not proven equal):
TRUE loop through >=1 core register 227, NO loop 23, UNKNOWN 420 (all kv3_hub_Wi: no netlist/RTL for qkd_hr_cdc_ci, ingest_eng).
No combinational in->out path through any core. True loops have many registers: s81 leaf t12 total k=11 (53 endpoints, closes
through SRAM 512x128 storage), t23 k=13 and 44, QC cbn_q00 k=16-24 (150 endpoints). By die (censused): S81 77 true / 19 none;
HEAD 0 / 4; QC 150 / 0; KV 420 unknown.
col_h9_r0_p4: 18/18 NO-LOOP, resting on the RTL-derived table of dsfd_cfifo_crs4 (st/ri reach only rd). base566 xai->xa is 1
register in the bound view (2 in current RTL).
Reading: where loops are real they are long (k >= 11), i.e. write->storage->read or multi-stage control rings, so the failing
arc is one slow edge of a many-register cycle. Adding one register on that edge is a latency change of the loop (k -> k+1),
exact only if the loop is elastic or its schedule is regenerated; it is not a rate-1/C case. NOT yet examined per loop.
- 2026-12-03 10:20 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2738824-1796311308 on tolerant-swine: rc=1 after 11952 s, ended 10:20:36, log /home/ubuntu/TIMING-FUNDAMENTAL/logs/fals_bp_route.log, cmd: --hosts epyc8 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL --stage /srv/opentallas-scratch2/claude/kw43-wav | class=TOOL-TRACEBACK cause=Error: eco2_session.tcl, 341 DRT-0255

## 9. Falsifier arm B' attempt 1: DID NOT COMPLETE (12-03 10:28 PST hub clock). No post-route number.
Edit + cut check PASS (564 driver bits, 1,143 sinks, exactly one new flop per path, 0 loads outside the banks); 3,423 cells
seated in free sites, 0 existing cells moved; 4,687 nets re-routed (79 clock). Global route done. Detailed route: first pass
28,789 violations, second pass at 23,651 when it stopped with
  [ERROR DRT-0255] Maze Route cannot find path of net net264811 in worker of routeBox (1187880 433770)(1191870 437760)
(log epyc8:/srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/fals/Bp/route/eco2.log:1498). TT/FF STA not run.
So the claim "+1 stage closes this type post-route" is neither confirmed nor falsified. What IS measured: inserting the stage
as a post-route ECO into a filled routed block is not push-button (same lesson as AUTOCLOSE's post-CTS/GRT insertion, by a
different failure: routability, not clock reach). Next: diagnose what sits in that box (new cell vs old pin access), re-seat,
re-run once. In parallel the non-ECO form (stage emitted by the frame generator, full kit build) remains the real test.

## 10. Arm B' attempt 2 FAILED the same way; two arms started (12-03 ~13:55 PST hub clock)
Attempt 2 (one empty site around every new cell): same `[ERROR DRT-0255] Maze Route cannot find path of net net264811 in
worker of routeBox ( 1187880 433770 ) ( 1191870 437760 )`. Analysis (RESULT.md): the router's own iteration-0 wire for that net
sits on M8, which its guides (M1-M7) do not name; no ECO seating / pin-access cause found; root cause NOT determined.
Still no post-route number for the +1 stage.
Now running (sonnet sub-lanes, epyc8 jobs with --crit on COORD instruction):
 ECO arm (attempt 3): from fals/Bp2/route/edit_grt_pre_drt.odb, detailed route with the kit's own layer limits / re-guide of
   that net, then kit TT/FF sessions + DRC; and a verdict whether DRT-0255 is our eco session's defect (patch as
   ~/TIMING-FUNDAMENTAL/fals/drt0255.patch, not committed) or TritonRoute's. Output fals/Bp3, RESULT.md "attempt 3".
 GENERATOR arm (the one that counts): opt-in hop-stage option in tools/s81_dv/frame_band_plan.py modelled on qb_pin_cycle
   (one relay bank per bus at the station outputs before the fan-out, emission delta recorded), unit tests, frame bench
   off/on/failing-mutation, then option-on kit + fresh unchanged control through the normal full flow from synthesis.
   Sparse worktree on the hub, branch timing-fundamental-hopstage, local commits only. Results: ~/TIMING-FUNDAMENTAL/gen/RESULT.md.

## 11. Generator arm S1/S2 (12-03 14:26 PST hub clock; ~/TIMING-FUNDAMENTAL/gen/RESULT.md). No bench verdict yet, no build yet.
CORRECTION to sections 6-9: the ECO arm's cut (t0 xa/xb/cc, 1,143 sinks) is NOT the whole word. The BF fronts also take the
payload x2 (536 bits) through a second station chain (u_t0__payload -> u_y_x2_1_0 ...). +1 on xa/xb/cc only is INEXACT. The ECO
arm (attempts 1-3) is therefore a timing/routability measurement only, whatever it returns. My exactness condition list missed x2.
Generator option (sparse worktree hub:/srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/wt, branch timing-fundamental-hopstage,
local, not pushed): frame_band_plan.py --station-stage u_t0 (default off): every forward output of the station AND its payload
twin (xa 283 + xb 266 + cc 15 + x2 536 = 1,100 bits per r0 module) gets one relay before the fan-out; partial cuts refused.
Checked on the flat twin netlist: all 15 elements (12 q + 3 BF) gain +1 on every column-fed input bit (27,963 bits), nothing
else moves; twin schedule moves x/go/cfg_v/go_tag of all 12 q pairs by 1. Option absent = byte-identical tool output in all 4
generator modes. Tests 62 passed. Seven bench jobs (off / on / mutations) running on the hub.
Pre-existing items found, NOT fixed here: (a) qb_pin_cycle's emission_delta has no automatic consumer on origin/main;
(b) bound base566 liberty view has 1 register xai->xa, current RTL/calendar count 2; (c) regenerated plan_kit differs from the
committed file (36/68 lines); (d) committed col_h9_schedule.json has stale source hashes. Die-level compiler adoption of the
per-frame calendar is not part of this work.
- 2026-12-03 16:28 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-4138204-1796342263 on tolerant-swine: rc=0 after 1873 s, ended 16:28:53, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3_lock_stg.log, cmd: --mem 14 --threads 16 --disk 15 --hosts localhost --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas

## 12. State 12-03 18:00 PST (hub clock). FOR AUTOLOOP: hand-over items marked [->AUTOLOOP]
ECO arm CLOSED without a result: attempt 3 (reproducer on the untouched saved DB, and single-net re-guide) died with the same
`[ERROR DRT-0255] Maze Route cannot find path of net net264811 ...`. Facts: the kit routes M2-M8 (not M7) and our session's
options equal the kit's own eco2 (which completed with 0 violations on its own 4,488 nets); the failure is bit-identical with
our session logic absent, so it is a TritonRoute defect triggered by this edited DB, not our invocation. No patch, no workaround
found; NOT tried: top layer M7, other seed/threads/OpenROAD build. Reproducer: openroad/orfs:asap7lock, epyc8 fals/Bp2/route/
edit_grt_pre_drt.odb, detailed_route -droute_end_iter 64. The ECO cut was inexact anyway (x2 payload missing, section 11).
GENERATOR arm (branch timing-fundamental-hopstage, hub worktree /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/wt, NOT pushed):
 [->AUTOLOOP] option: tools/s81_dv/frame_band_plan.py --station-stage <station inst> [--twin-dir], new frame_station_stage.py
   (+ test, bench script); cuts every forward output of the station and its payload twin, refuses partial cuts.
 [->AUTOLOOP] lag record: <out>/map.json (emission_delta, per-element added edges) + re-extracted twin schedule json;
   frame_return_plan.inband_shift prices it (+1 on x/go/cfg_v of all 12 q pairs). No die-level compiler consumer exists yet.
 [->AUTOLOOP] exactness check, MEASURED on base f0a9c0da1b0 (results/arch/s81_station_stage_1203/col_h9_t0/bench_premerge.json):
   option off PASS; option on + shifted calendar PASS (lock-step 1,500 edges, 339 pins, 0 mismatches; data shifted by exactly 1);
   stale calendar FAIL; xa-only FAIL; payload omitted FAIL in the lock-step bench only (the framed q bench is BLIND to it).
   Limits: random lock-step never pulses an element go pin; BF-front go is covered by the netlist trace, not by a BF programme
   (fixtures absent). Status bits: ret[69] is made in front of the stage (unshifted), ret[68] behind it (+1).
 After merging main f40d1a48b51 (CALVIEW): option-absent output byte-identical, 85 tests passed; benches on the merged tree running.
 S4 full flow, both from synthesis on epyc8, plan bd45c5abbe, rt 462abf85354a, same overlay/env (live die is now G2g; env captured
 as the 12-01 kit had it): control unit tfgen-ctl2-1203 (unchanged kit) and option-on kit (strict scoped bind rc 0, 0 errors;
 bound module +4 stage relays +12 reset relays). Both at kit_rtl / queue. Watcher hub ~/TIMING-FUNDAMENTAL/gen/s4/s4_watch.sh
 appends stage lines to gen/RESULT.md. NO routed number yet for either arm.
Withdrawn: the loop-driver build and per-family surveys I started at COORD's earlier ask (now lane AUTOLOOP); sub-lanes told to stop.
[->AUTOLOOP] partial survey facts (sub-lanes stopped early; origin/main 0fd19bba7d4 unless said):
 - physical/die_plan/s81/bind/bind_s81_current.sh runs check_frame_lk, bind elab/--strict, gen.py latency --rebase-bind, count_align_bind
   (if CA_LPO); it calls neither svc_sched_from_bind.py nor any frame schedule regeneration. qb_pin_cycle's calendar update is a
   separate frame_pin_cycle.py --schedule step. So no S81 family has an automatic generator->schedule path today.
 - autoclose_rows.py can express: internal_stations rows with a hard-core pin end (regs_um +n), relay_depth rows (D +n), relay_branch
   copies; anything unmatched/ambiguous/geometry-less is REPORT (exit 2). Its docstring names row_normalize REPRICE + LATCHECK
   (UNREALIZED_STATION_ROW) as the consumers; not read. Unread candidates: latency_consumers.py, gen_lane_latcheck.py,
   lane_asbuilt_latency.py, latpkg_check.py, postplace_setup_stop.py, setup_to_stage.py.
 - path_census.py at stage "place" unsets propagated clocks and zeroes virtual-clock source latency: check that against the kit's
   pre-CTS insertion latencies before using it as the loop's post-place reader.
 - Leaf, dsdv_slice, svc, serdes, KV, QC, HEAD generators: NOT surveyed. Loop-driver build: nothing written (worktree removed).
- 2026-12-03 18:08 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2009247-1796349370 on outgoing-giraffe: rc=0 after 11045 s, ended 02:08:38, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h
- 2026-12-03 18:23 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2691287-1796350129 on outgoing-giraffe: rc=0 after 916 s, ended 02:23:58, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl/type_overlay.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h9
- 2026-12-03 18:26 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-1736117-1796349060 on outgoing-giraffe: rc=0 after 2108 s, ended 02:26:03, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_stg/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h
- 2026-12-03 18:41 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3686120-1796351172 on outgoing-giraffe: rc=0 after 894 s, ended 02:41:00, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_stg/type_overlay.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h9
- 2026-12-03 18:52 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3718075-1796351206 on outgoing-giraffe: rc=0 after 1547 s, ended 02:52:27, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h

## 13. State 12-03 19:50 PST (hub clock)
Merged-tree bench verdict (branch merged with main f40d1a48b51; logs ~/TIMING-FUNDAMENTAL/gen/logs/s3m_*.log), MEASURED:
 lock-step stage on PASS (1,500 edges, 339 pins, 0 mismatches); framed base exit 0; stale calendar FAIL (PLAN_MISMATCH 365 vs 366);
 xa-only FAIL (framed: wrong data; lock-step 55,511 mismatches); payload omitted FAIL in lock-step (6,030), framed bench blind (exit 0).
 Same verdicts as pre-merge. No separate framed "stage on" log on the merged tree (pre-merge run only): lock-step carries it.
S4 kits, epyc8, both units active, watcher hub PID 2134078 appends stage lines to gen/RESULT.md:
 control tfgen-ctl2-1203 (kit ..._1203230103): placement done. POST-PLACE ESTIMATE (ideal clock; not closure): setup ws +90.9, tns 0.
 option-on tfgen-stg-1203 (kit ..._1204013817): started 17:40, still in kit generation / seal (last file 19:25). No timing yet.
 CONFOUND: the two units run different runtimes (control rt 30bf713df733, option-on rt 41d42dad56ae), not the same as intended.
 NO post-CTS / post-GRT / routed number for either arm yet.

## 14. State 12-03 ~20:10 PST
Third arm launched on COORD instruction: ctl41 = unchanged control driven from rt 41d42dad56ae, unit tfgen-ctl41-1203, kit ..._1204035132,
in arms.tsv. Env diff ctl vs stg: none besides tree/bind paths, source seal, scoped bind. Result tools 462abf85354a in all arms; later
stage flow files follow rt/current in every arm (not pinnable for a route goal), so the runtime confound is reduced, not removed.
BLOCKER: route-goal kits stop at WAIT-VISUAL after placement. ctl is there now (unit inactive, post-place est. +90.86 = original).
The builder did not self-approve. An independent Fable reviewer (not the builder) is reviewing the ctl renders and will file per the
flow's procedure only if eligible and only with its own verdict; stg and ctl41 follow when they have renders.
Bench verdict sent to DIECOMP. NO post-CTS / GRT / routed number for any arm.
- 2026-12-03 19:59 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3839730-1796356579 on outgoing-giraffe: rc=0 after 183 s, ended 03:59:15, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl41/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h
- 2026-12-03 20:09 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3964970-1796356765 on outgoing-giraffe: rc=0 after 614 s, ended 04:09:32, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl41/type_overlay.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h9
- 2026-12-03 20:35 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-210019-1796357411 on outgoing-giraffe: rc=0 after 1521 s, ended 04:35:26, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl41/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h

## 15. Stall diagnosis 12-03 21:35 PST (hub clock; all MEASURED on epyc8/epyc10)
ctl and ctl41 are NOT stalled: after placement review the stage jobs roamed to epyc10 and log there (epyc8 view is silent).
 ctl  (kit ..._1203230103, container dpkit-...-2792101 on epyc10): 4_1_cts.log done 21:05 PST, now 4_2_tapbal_grt (log 21:30).
 ctl41 (kit ..._1204035132, container dpkit-...-3665433 on epyc10): placement, 3_5_place_dp at 21:31.
stg (option-on, kit ..._1204013817) IS slow, not dead: gen stage unit oth-ubuntu-970270-1796352798 (epyc8, 16 GB scope), process
 971461 = ot_action.py run --stage gen. Cause: the option-on arm reads a PRIVATE UNSEALED fork of the tree (tree_stg, 77.6 GB,
 336,588 files; log line "not a sealed read-only tree; its reads are keyed file by file"), so the action cache hashes every file
 it touches and inserts each into the shared ot-store hash.sqlite (1.9 GB) while holding ot-store/.gc.lock; it sits in
 balance_dirty_pages (state D) on a host at load 195. In 2 h 41 min: 90.9 GB read, 10.5 GB written, 286 s CPU. It still advances
 (+1 GB read in ~2 min at 21:33). gen itself wrote run_kit.sh at 19:25; what remains is this keying. Remaining amount NOT known.
Action: left running (a kill restarts the 90 GB keying; nothing is duplicated). No relaunch done. If gen has not ended by ~22:35
the alternative is one relaunch of the stg arm from a SEALED copy of tree_stg (so reads are keyed once per tree, as for ctl).
Side effect to know: this process holds ot-store/.gc.lock on epyc8 for the whole time.
- 2026-12-03 21:36 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2747724-1796356815 on outgoing-giraffe: rc=255 after 5754 s, ended 05:35:52 env=wave+0, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h | class=SSH-DROP cause=ot-run: NOT COMPLETED: the command started on epyc10 (unit oth-ubuntu-2747724-1796356815) but the connection e
- 2026-12-03 23:40 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-187255 on tolerant-swine: rc=78 after 9 s, ended 23:40:45, log none, cmd: --mem 48 --threads 8 --dir /home/ubuntu/TIMING-FUNDAMENTAL/regfirst/probe -- true | class=NOT-RUN cause=NOT-RUN SETUP: --dir /home/ubuntu/TIMING-FUNDAMENTAL/regfirst/probe exists on none of the candidate hosts (epy
- 2026-12-03 23:46 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-970270-1796352798 on outgoing-giraffe: rc=0 after 18190 s, ended 07:46:10, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_stg/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h
- 2026-12-03 23:48 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-4137958-1796370405 on outgoing-giraffe: rc=1 after 93 s, ended 07:48:09, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_stg/gen_lint.live.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h | class=DESIGN-FAIL cause=OT-ACTION DECLARED-FAIL gen_lint: rc 1 inside the declared sandbox (possibly an undeclared input); re-running 
- 2026-12-04 00:13 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-1849271-1796371866 on tolerant-swine: rc=0 after 198 s, ended 00:13:33, log /home/ubuntu/TIMING-FUNDAMENTAL/regfirst/logs/apply_a1.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/regfirst --stage /srv/opentallas-scratch2/claude/TIMING-FUNDAM
- 2026-12-04 00:18 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-1390668 on tolerant-swine: rc=78 after 10 s, ended 00:18:25, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_prep.log, cmd: --mem 14 --threads 4 --disk 8 --hosts epyc9,epyc13,epyc2,epyc10 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s3n
- 2026-12-04 00:22 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-1524773 on tolerant-swine: rc=78 after 10 s, ended 00:22:06, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_prep.log, cmd: --mem 14 --threads 4 --disk 8 --hosts epyc9,epyc13,epyc2,epyc10 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s3n
- 2026-12-04 00:35 PST TF-TAKEOVER [STRATEGY stand-in -> COORD] collection of TIMING-FUNDAMENTAL's S81 column sub-lanes is mine. regfirst (EQUIVALENCE PENDING, never counted): review verdict PASS copied into the kit 00:17; run in CTS on epyc9 (oth-ubuntu-1947113-1796372151); its review gate runs only before detail route, so route has NOT started yet. seatfix: cause verified, line-stable fix, unit 25 pass (old code 3 fail), exactness benches + stg3 sealed tree running, NOT merged. kit unblock lane ended: old stg FAIL at gen_lint (SEAT-MISS 4/985); ctl alive on epyc10, openroad 1h36 at 97% CPU in pre-GRT FF hold repair (16,977 hold endpoints, WNS -123 FF, no iteration output yet; left running); ctl41 chain waiting for epyc8 memory; hub s4 watcher alive and writes gen/RESULT.md. No arm has a routed number.

## REGFIRST arm (register-first, EQUIVALENCE PENDING, never sign-off, never counted)  (2026-12-04 00:33 PST)
- Copy of the ctl41 placed kit + 283 flops + 283 INVx3 on xa[i] -> u_y_xa_1_0.o[i], inserted before CTS (record: intel2:~/TIMING-FUNDAMENTAL/regfirst/RESULT.md; work epyc10 .../claude/TIMING-FUNDAMENTAL/regfirst/a1).
- Independent placement review PASS filed 00:17 (regfirst/review_verdict.txt) and copied to the running kit. Unit oth-ubuntu-1947113-1796372151 (epyc9, spilled from epyc10) in CTS at 00:32; detail route follows GRT behind the one-line review gate.
- Collector: hub regfirst/tool/rf_collect.sh appends one line per stage below (log regfirst/logs/collect.log).
- 2026-12-04 01:18 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-1809891-1796373061 on outgoing-giraffe: rc=0 after 2834 s, ended 09:18:08, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/stg3_tree.log, cmd: --mem 8 --threads 4 --disk 10 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4 -- bash /srv/opentallas-scratch2
- 2026-12-04 01:20 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2133330-1796372628 on tolerant-swine: rc=0 after 3395 s, ended 01:20:16, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_seam_xaonly.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9,epyc13,epyc2,epyc10 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd
- 2026-12-04 01:20 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2133451-1796372629 on tolerant-swine: rc=0 after 3415 s, ended 01:20:36, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_lock_stg.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9,epyc13,epyc2,epyc10 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd
- 2026-12-04 01:25 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-2376657 on tolerant-swine: rc=78 after 4 s, ended 01:25:39, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_prep.log, cmd: --mem 14 --threads 12 --disk 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input tools/s81_dv/frame_station_stage_bench.sh (under /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen)
- 2026-12-04 01:28 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3348028-1796376368 on tolerant-swine: rc=0 after 123 s, ended 01:28:06, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_prep.log, cmd: --mem 14 --threads 12 --disk 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scra
- [REGFIRST a1, EQUIVALENCE PENDING, never counted] 2026-12-04 01:48 PST CTS done. cts__timing__setup__tns=0 cts__timing__hold__tns=-29748.7 cts__timing__setup__ws=92.3098 cts__timing__hold__ws=-79.6344 cts__design__instance__count=308627 (CTS metrics: estimate, not routed)
- 2026-12-04 02:15 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3373353-1796376491 on tolerant-swine: rc=0 after 2847 s, ended 02:15:33, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_lock_stg.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scr
- 2026-12-04 02:16 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3373737-1796376492 on tolerant-swine: rc=0 after 2899 s, ended 02:16:25, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_stg_stale_x.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scr
- 2026-12-04 02:16 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3373340-1796376491 on tolerant-swine: rc=0 after 2901 s, ended 02:16:27, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_seam_xaonly.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scr
- 2026-12-04 02:16 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3373335-1796376491 on tolerant-swine: rc=0 after 2925 s, ended 02:16:51, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_seam_base.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scr
- 2026-12-04 02:58 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-4069942-1796379415 on tolerant-swine: rc=0 after 2476 s, ended 02:58:07, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_seam_nopay.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scr
- 2026-12-04 02:59 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-4069667-1796379415 on tolerant-swine: rc=0 after 2544 s, ended 02:59:15, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_lock_xaonly.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scr
- 2026-12-04 03:02 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-4069045-1796379415 on tolerant-swine: rc=0 after 2711 s, ended 03:02:02, log /home/ubuntu/TIMING-FUNDAMENTAL/gen/logs/s3n_lock_nopay.log, cmd: --mem 14 --threads 12 --disk 15 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash -c cd /srv/opentallas-scr
- 2026-12-04 04:00 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2495538-1796383065 on key-cardinal: rc=0 after 2581 s, ended 04:00:42, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/scan678/ot.log, cmd: --mem 14 --threads 8 --disk 8 --hosts intel1 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/scan678 -- bash /srv/opentallas-sc
- 2026-12-04 04:05 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-100996 on tolerant-swine: rc=78 after 3 s, ended 04:05:18, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/l678_ot.log, cmd: --mem 14 --threads 8 --disk 10 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/l678.sh
- 2026-12-04 04:15 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-3585889-1796386553 on tolerant-swine: rc=127 after 9 s, ended 04:15:57, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/l678_ot.log, cmd: --mem 14 --threads 8 --disk 10 --hosts epyc9,intel1,epyc10 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash /srv/opental | class=SETUP cause=bash: /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/l678.sh: No such file or directory
- 2026-12-04 04:50 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-426128-1796386705 on tolerant-swine: rc=0 after 1911 s, ended 04:50:09, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/l678_ot.log, cmd: --mem 14 --threads 8 --disk 10 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen -- bash /srv/opentallas-scratch2/claude/TIMING-F
- 2026-12-04 04:57 PST DONE [TIMING-FUNDAMENTAL] ot-push-main otpush-tolerant-swine-1364934 on tolerant-swine: rc=0 after 179 s, ended 04:57:55, log /tmp/tf_push.out, cmd: ot-push-main 
- 2026-12-04 07:12 PST RESULT [TIMING-FUNDAMENTAL SEATFIX -> STRATEGY, S81-COL-ONEBUILD-PREP, COORD] MAIN c8133f992ae (ot-push-main, tests of touched files PASS): frame_station_stage.py (1) line-stable emission (SEAT-MISS cause: $src_ glue names hash source line.column; old option added lines), (2) trace now sees the ga_e<k>_{cfg,go,f_prog} nets of BF fronts (were skipped: u_e13 cfg +2 vs data +3 under u_t6/7/8 = the 1261 lock-step mismatches) and refuses unknown net spellings, (3) compensation(): +1 relay stage on e13 cfg/go/f_prog (plan and twin).  MEASURED: u_t6/7/8 lock-step with the fix PASS 337 pins 0 mismatches; u_t0 benches re-run PASS/FAIL as expected (kit unchanged 63774a36b1db).  ACTION S81-COL-ONEBUILD-PREP: plan kit ea59857d89f9 (old emission) has the e13 skew: equivalence FAILED (defect); regenerate on c8133f992ae (map.json control_comp = u_e13 cfg/go/f_prog 1).  Mutants for u_t6/7/8 not re-run yet.  Details: ~/TIMING-FUNDAMENTAL/gen/RESULT.md
- 2026-12-04 07:44 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-622306-1796398447 on outgoing-giraffe: rc=1 after 1209 s, ended 15:44:06, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/stg3_bind.otrun.log, cmd: --mem 96 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4 -- bash /srv/opentallas-scratc | class=TOOL-TRACEBACK cause=KeyError: 'ot_s81sl_vpw'
- 2026-12-04 08:49 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-598742-1796398400 on outgoing-giraffe: rc=143 after 5804 s, ended 16:49:49, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/stg3_bind.otrun.log, cmd: --mem 96 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4 -- bash /srv/opentallas-scratc | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-04 11:57 PST DIED [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-4081788-1796389746 on outgoing-giraffe: rc=1 after 51107 s, ended 19:56:19 env=wave+0, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/spec_ctl41/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h | class=CANCEL cause=got 3 SIGTERM/SIGINTs, forcefully exiting
- 2026-12-04 13:07 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-404749-1796414178 on outgoing-giraffe: rc=0 after 19416 s, ended 21:07:42, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/stg3_bind.otrun.log, cmd: --mem 96 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4 -- bash /srv/opentallas-scratc
- 2026-12-04 14:20 PST DONE [TIMING-FUNDAMENTAL] ot-run oth-ubuntu-2454222-1796418467 on outgoing-giraffe: rc=0 after 4390 s, ended 22:20:53, log /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4/stg3_bind.otrun.log, cmd: --mem 96 --threads 16 --disk 40 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/gen/s4 -- bash /srv/opentallas-scratc
- [REGFIRST a1, EQUIVALENCE PENDING, never counted] 2026-12-04 16:29 PST GRT done. overflow total line: Total 167992962 25011269 14.89% 10 / 18 / 486 | (estimates, not routed)
- [REGFIRST a1, EQUIVALENCE PENDING, never counted] 2026-12-05 00:35 PST collector expired after 24 h without a run end; unit oth-ubuntu-1947113-1796372151

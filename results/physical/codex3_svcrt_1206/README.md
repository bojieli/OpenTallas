# S81 service row t4 closure

Target `svc_hi_dsdv_svc_rs__t4` at 833 ps. The corrected ROM headers incorporate the three +2 pad changes. The strict bind receipt used by the generator reports zero misaligned nodes and zero torn words. That receipt separately carries `ROOT_GO_UNPROVEN`. The physical run tracks the corrected RTL. The readiness receipt carries the separate whole-die result.

## Corrected t4 build

The corrected wrapper and generated macro inputs match the SVC-ARRIVAL input receipt. Epyc13 synthesis `oth-ubuntu-2023659-1796547048` exited 0 with 253,126 standard cells, 27 macros, and 15,149 port bits. The native port binding, face guard, and register fanout checks passed.

Native physical continuation is epyc13 `oth-ubuntu-2831392-1796548857` in `/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/synth`. Its PG checks passed 8,767 pins, 29,282 rows, and 1,210 macro supply-pin shapes across all 27 macros. Full global placement wrote `3_3_place_gp.odb` and moved into resize. Epyc8 holds a checksum-verified floorplan and IO-placement backup under `CODEX3-SVCRT/t4/checkpoint-backup/base`.

At global placement, before resize, TT setup WNS was **ESTIMATE −33,411.40 ps** using placement RC and ideal clocks. The reported path traversed a flop output with 1,054 loads and an inverter output with 541 loads. Raw hold was **ESTIMATE −40.88 ps** from input `arst_n`. The predecessor's **ESTIMATE −40.369 ps** came from its original pre-correction kit after legal placement and ECO.

## Clock and sign-off evidence

The original t4 clock contract has 162 keyed entries. Only 52 names match the 116-name CW6 t4 handoff, with 49 matching values. The lane's private contract uses the plan's 141 ps type-wide window at 833 ps. The native generator replay reproduced the original SDC before replacing the keyed entries and regenerating the corresponding IO shifts. The private clock-contract preflight and native SDC lint passed.

The final sign-off witness records the routed tap sites and per-sink active-edge arrivals in both TT and FF from the native final ODB and SPEF. It verifies the exact golden SDC hash for both sessions and checks for duplicate sinks and mismatched tap coverage. These tile measurements qualify the local propagated clocks under the type-wide interface budget. Site-specific parent arrival measurement remains separate.

The two predecessor CTS runs both stopped at the same missing unique active clock edge on `g_setap_0 d_q[138]` after subtree balancing. They never wrote a completed `4_cts` stage. The guarded report showed **ESTIMATE −247.02 ps** setup WNS before the post-CTS hooks, using placement RC. The corrected synthesis database has a unique rising clock arc at that same pin. The corrected CTS run saves the reset and clock-subtree checkpoints and has a fresh-process native hook replay if the error recurs.

EXTRACTED TT setup, internal FF hold, router DRC, fresh DRC, all-layer shorts, merged DRC, and routed export are pending. Equivalence is PENDING.

## Sibling handoff

SVC-ARRIVAL's corrected probe bind passed across the 23 sibling types, epyc8 `oth-ubuntu-1465898-1796549995`. Its canonical whole-die readiness gate is epyc8 `oth-ubuntu-2483402-1796551628`. The earlier 24-type run refused the scope of the repriced event. This lane stopped its own redundant scoped gate by exact unit after the canonical gate took ownership. No plan, queue, or family configuration was changed.

## Stock-reset CTS candidate

Epyc9 `oth-ubuntu-2633427-1796558929` reused the exact corrected legal ODB and SDC from the epyc8 backup. Its sole physical hook change omits the optional T2 reset topology search. It retains native registered reset taps, post-CTS reset removal, and native timing and geometry gates. The registered reset leaf check passed 713 sinks, with a maximum hop of 299.943 µm against 300 µm.

The stock-reset candidate completed native CTS, including the hook that stopped both predecessor builds. The exact pre- and post-subtree checkpoints remain available in `epyc9:/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/stock-reset/synth/kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base`. Post-CTS power binding checked 1,030,412 PG terminals with zero opens.

Post-hook TT setup WNS is **ESTIMATE −351.17 ps**, TNS **ESTIMATE −72,804.2 ps**, with propagated clocks and placement RC. The native CTS raw hold estimate is −231.44 ps. Multi-scene repair is active before GRT. Detailed routing and EXTRACTED timing remain pending.

The primary candidate on epyc13 `oth-ubuntu-2831392-1796548857` completed the T2 reset search and advanced into native CTS. The sibling whole-die gate on epyc8 `oth-ubuntu-2483402-1796551628` returned NOT-READY because strict bind refused to emit with fewer than two workers. SVC-ARRIVAL started its retry on epyc10 `oth-ubuntu-1587649-1796567135` with a 300 GiB lease.

## Owner 12-06 restart

Detailed routing and export run first. On epyc9, `oth-ubuntu-2912110-1796570357` branches from the completed stock-reset CTS database. It runs the native pin-access, GRT, DRT, and antenna steps directly. It retains the kit routing layers and PG reservation hooks. Optional pre-GRT timing work, GRT timing and slew repair, and max-wire insertion are omitted in this candidate. The stage-1 export contains the exact `5_2_route.odb`, DEF, netlist, abstract LEF, SDC, and router JSON with SHA-256 hashes. The inherited native repair paths continue in parallel.

The stage-2 runner takes the stage-1 export as input, checks its hashes, produces the final filled ODB and SPEF, and runs fresh TT and FF with the pinned flat-window SDC and real tap arrivals. The geometry audit uses the exact final ODB. The latest owner rule makes fresh DRC and arrival advisory for credit. Router DRC, all-layer routing shorts, extracted TT and internal FF timing, and merged GDS coverage determine the corresponding credit tiers. The whole-die readiness run is advisory for launching the sibling kits. SVC-ARRIVAL owns its sibling-kit runs.

The second route-first attempt is epyc13 `oth-ubuntu-1414905-1796572516` under `CODEX3-SVCRT/t4/route-first-t2`. It takes the completed `4_1_before_tap_balance.odb/sdc` from the T2 reset and native clock-subtree build. The primary T2 run continues tap balancing in parallel. This attempt carries its own checkpoint provenance and route export.

## Stock-reset route recovery

The first stock-reset route-first run on epyc9 ended at data GRT congestion iteration 6 with make error 247 and no routed checkpoint. The native stock-reset timing-repair run also ended after its OpenROAD child was killed. The recovery takes the checksum-pinned stock CTS ODB and SDC from the first route-first fork, and uses one global route for clocks and data. The original T2 subtree route-first attempt continues independently.

The recovery runner is staged in `epyc10:/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/route-first-flat`. It uses fleet memory admission and keeps each input and route receipt on scratch.

The epyc13 T2 subtree run ended at the final GRT congestion iteration with make error 241 before writing a completed global-route checkpoint. The extra route-first recovery on epyc8 `oth-ubuntu-2550825-1796580335` uses the **completed** native T2 CTS ODB/SDC and checks their hashes across the transfer. Its single-pass coarse mode uses one congestion iteration and defers the GRT clock-leaf ECO. The native detailed router and routed export still determine stage-1 credit.

## Owner overflow stop and next iterations

The completed T2 CTS database cleared the original active-edge blocker. The epyc13 native arm later hit a memory kill in optional pre-GRT timing repair. Its last completed TT setup WNS was **ESTIMATE −351.17 ps** with propagated clocks and placement RC.

The owner stopped both old-input route attempts for congestion. Epyc8 `oth-ubuntu-2550825-1796580335` reported 157,035 in the native GRT layer-table overflow column and reached 80% of DRT optimization iteration 0 with 101,542 intermediate violations. Epyc10 `oth-ubuntu-1143043-1796576886` reported 15,793 in the native GRT layer-table overflow column and stopped before the canonical GRT checkpoint write. Router DRC and the detailed-route exports are pending. The two same-input recovery runs also stopped. Their resume scripts document the historical work. The owner retired these guide databases and assigned the next floorplan iteration to SVC-WIDEN.

SVC-WIDEN generated two larger private t4 floorplans. Both four-type bind runs emitted t4 RTL and topology, and each recorded three collector reset-alias errors in neighboring service types. A t4-only strict result remains pending. ATTEND separately tried M2 through M9, obtained zero final total overflow in a PG-stripped GRT discriminator, and launched the real route with die PG track obstructions in epyc8 `oth-ubuntu-3481275-1796619657`. That job is active in native GRT. EXTRACTED timing and all physical sign-off checks are pending.

The real M9 GRT run returned 617 total layer-table overflow with die PG reservations and 395,276 routed nets. OpenROAD rejected the residual and saved a failed-stage ODB. Native guide census unit `oth-ubuntu-1239205-1796624698` found 5,400,480 serialized dbGuide objects across the same 395,276 nets. A separate exact post-GRT replay kept the guide census and grid, removed 2,728 temporary M5–M7 obstructions, preserved 70 M9 obstructions, and verified zero open PG terminals out of 1,030,772. The recovered ODB SHA-256 is `7890bb6289bfe785ae061415eea87aaa0d591caa75184be8ffc034c2075201fc`. Epyc8 `oth-ubuntu-1650724-1796625172` exited 0. The native detail continuation accepts the observed residual in OpenROAD's existing congestion switch and uses the recovered ODB and exact CTS SDC. DRT export and EXTRACTED timing remain pending.

Native DRT completed 265,305 pin-access groups with zero inaccessible standard-cell or macro pins and then rejected the persisted guide flag with DRT-0352. The launcher emitted a misleading readiness marker through its failure path. The run produced neither a 5_2 ODB nor the required final DRC field, and the incomplete files are isolated under `export.failed-2148816`. The updated runner requires a successful native process, complete export files, and a final router DRC field before marking readiness. The guide replay preserves each net, box, layer, via, terminal and jumper flag, and guide order while restoring the handoff equivalent of OpenROAD's GRT congestion-acceptance option. The measured global overflow remains 617. Qualification of the replay and the native detail export are pending.

## 12-07 owner consolidation

The checked guide replay finished with an identical 5,400,480-guide census on epyc8 and epyc13. Both accepted ODBs had SHA-256 `71d42632b1d5d045e3f94f23981cbc7a69fc7eb7e4535bb2eeca940d5609d9c8`. The epyc8 retry `oth-ubuntu-1118085-1796629350` loaded the guides, completed 265,305 pin-access groups and track assignment, and reached 60% of the initial native DRT optimization pass with 62,949 intermediate violations after 1h32m23s. The native final router count and routed export were still pending.

The owner superseded M9-only and die-growth arms and consolidated S81 block work under S81-BLOCKS. The planned metal stack keeps M1–M9, adds horizontal M10, vertical M11 and horizontal M12, and reserves thick M13/M14 for die resources and long wires. The lane stopped its M9 DRT unit for the handoff. S81-BLOCKS owns the next routed example, and AUTO-CLOSE2 owns timing. EXTRACTED TT/FF, physical sign-off, and the 23 sibling replications remain pending.

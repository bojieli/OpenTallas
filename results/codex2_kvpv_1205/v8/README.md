# Native v8e clock and floor checks

Use the durable working directory `epyc10:/srv/opentallas-scratch2/claude/CODEX2-KVPV/v8`. The unchanged predecessor inputs are in `/srv/opentallas-scratch3/claude/CODEX-J`. The local candidate stays on scratch.

`repair.py` aligns the ft0 input landing with its existing edge clock. Native `reach_rules.py fix --rules 4 --types '^kv3_pv_v8e$'` replaces three output tap assignments. `plan_diff.json` records the seven scalar field changes. `source_latency.json` compares the generated TT source-port latency windows. Route extraction and receiving-ring phase measurements remain outstanding.

`audit.py` checks the generated port locations, Verilog assignments, generated-clock SDC and placement export Tcl against their declared sources. `full/clock_audit.json` records the 833 ps kit. The source hop lengths for ft1, ft2 and the east vport output fell to 83.98, 86.28 and 36.29 µm. The unchanged ft5 hop measures 257.24 µm. All eleven million bytes of generated bound RTL compare equal after the three assignments and two corresponding export-only input declarations are accounted for.

`full/views.json` contains the stock and installed SHA-256 values for all three exact-obstruction macro LEFs. `guarded_exact_vias.tcl` reserves the six measured child V5 shapes per pair. `full/preflight.json` records a passing native blocking preflight. `full/macro_audit.json` resolves the seven generated delay SRAMs directly from native generation evidence. Across 18 placed macros, 54,025 pin shapes landed on-grid and all measured channels met 10.8 µm. Eight pair clock entries lie within the paired logic blocks and need physical via-access verification.

`early/kitrtl/bind_report_type.json` records the genuine per-type stream release. The full-die PRE invoked with its automatic baseline refused. Its marker is in `full/bind/PLAN_GATE_PRE_REFUSED.txt`. The passing kit preflight and the streamed type proof are static results. GRT overflow, detailed-router violations, fresh DRC, all-layer short count, TT setup, FF internal hold, routed export and functional equivalence require downstream measurements.

The subsequent strict bind completed with zero errors and the native PRE stamp passed. Its all-errors receipt and stamp are in `valid/`. The standalone scoped trial in `full/target-pre.json` used an unfinished bind. A repeat with the completed bind is tracked separately in the lane post.

The epyc8 physical kit uses the live wave's generated environment, the recorded four A/B settings and the issued native private spec. Its binding preflight passed with zero issues. `wave/synth_receipt.json` identifies the actual synthesis ODB, netlist and source of each forwarder BUFx2. Port binding passed for 11,325 bits. All 58,491 registers fit the fanout-64 limit. The native face guard reports 1,059 land_slot advisory failures.

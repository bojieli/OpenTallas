# S81 service row t4 closure

Target `svc_hi_dsdv_svc_rs__t4` at 833 ps. The corrected ROM headers incorporate the three +2 pad changes. The strict bind receipt used by the generator reports zero misaligned nodes and zero torn words. That receipt separately carries `ROOT_GO_UNPROVEN`. The physical run tracks the corrected RTL and the release row must use its own readiness receipt.

The fresh synthesis input was checked against the SVC-ARRIVAL generation receipt, including the corrected bound wrapper, SDC, macro LEFs and libraries, and the four site-pack files. Synthesis launched on epyc13 in `oth-ubuntu-2023659-1796547048` under `/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/synth`. The first epyc13 attempt stopped at provenance check before launching placement. The private spec and the full logic macro views are being staged for continuation.

The original guarded precursor on epyc8 `oth-ubuntu-2971473-1796527963` produced a CTS placement-RC ESTIMATE of setup WNS -247.02 ps. Its post-CTS report identifies an asynchronous recovery path. This is evidence from the pre-correction kit. It does not establish routed timing for either input.

EXTRACTED TT setup, internal FF hold, router DRC, fresh DRC, all-layer shorts, merged DRC and routed export are pending for the corrected row. Equivalence is PENDING.

The corrected synthesis snapshot has 253,126 standard cells, 27 macros and 15,149 port bits. The native port binding, face guard and register fanout checks pass. The admitted contract run reports zero issues.

The current t4 kit has 162 named tap-window entries. The CW6 t4 handoff has 116 names, 52 of which overlap the current table. This establishes a provenance gap, with only 49 matching values across those 52 names. A private SDC overlay uses the existing 141 ps type-wide window and regeneration of the corresponding IO shifts. The final audit records local per-tap clock arrivals and tap sites from the same routed ODB and SPEF in each corner. External timing qualification requires site-bound clock evidence for the corrected tap inventory.

The clock-contract preflight and the native SDC lint passed after the unkeyed SDC, plan window, and lint context were aligned. The corrected route chain is running under epyc13 `oth-ubuntu-2831392-1796548857`. Floorplan PG checks passed with 8,767 checked pins, 29,282 checked rows and 1,210 connected macro supply-pin shapes over 27 macros. Epyc8 `oth-ubuntu-1506039-1796550055` is replaying the scoped row gate in a lane-owned hardlinked fork. The source-pinned arrival component independently passed adoption with zero misaligned nodes and zero torn words.

SVC-ARRIVAL's canonical all-24 row gate `oth-ubuntu-1688048-1796550368` on epyc8 superseded the scoped replay. The lane's own scoped unit `oth-ubuntu-1506039-1796550055` was stopped by exact fleet unit after the corrected plan and headers had been staged and G0 had started. The canonical gate and the SVC-ARRIVAL non-t4 bind continue independently. The older −40.369 ps placement estimate applies to the pre-correction database.

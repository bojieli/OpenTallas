# S81 service row t4 closure

Target `svc_hi_dsdv_svc_rs__t4` at 833 ps. The corrected ROM headers incorporate the three +2 pad changes. The strict bind receipt used by the generator reports zero misaligned nodes and zero torn words. That receipt separately carries `ROOT_GO_UNPROVEN`. The physical run tracks the corrected RTL and the release row must use its own readiness receipt.

The fresh synthesis input was checked against the SVC-ARRIVAL generation receipt, including the corrected bound wrapper, SDC, macro LEFs and libraries, and the four site-pack files. Synthesis launched on epyc13 in `oth-ubuntu-2023659-1796547048` under `/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/synth`. The first epyc13 attempt stopped at provenance check before launching placement. The private spec and the full logic macro views are being staged for continuation.

The original guarded precursor on epyc8 `oth-ubuntu-2971473-1796527963` produced a CTS placement-RC ESTIMATE of setup WNS -247.02 ps. Its post-CTS report identifies an asynchronous recovery path. This is evidence from the pre-correction kit. It does not establish routed timing for either input.

EXTRACTED TT setup, internal FF hold, router DRC, fresh DRC, all-layer shorts, merged DRC and routed export are pending for the corrected row. Equivalence is PENDING.

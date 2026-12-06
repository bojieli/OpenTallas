# KV even tile ec physical ECO

The sign-off clock is 833 ps. The CORRIDOR2 macro views are e0 3161c991cebe, e2 ad774f5d732e, and e6 4372cc780702.

- ec3-eco changes four RVT buffers on the extracted path from ac_drcf_480 to the head3 e0 q_data_in[201] D pin.
- ec7-eco changes just place41539 from BUFx3 to BUFx12f on the same path after the inherited ec7 clock retaps. Its pre-DRT hook retains the detailed-route seed outside the explicitly reopened incident nets.

Each resize script checks the source masters, preserves A/Y connectivity, legalizes placement, verifies PG connectivity, and updates the global guides before detail route. The durable input and output checkpoints are in /srv/opentallas-scratch2/claude/CODEX3-KVEC on epyc13. The sign-off wrapper attaches the merged DRC result and binds fresh source-port timing rows to the ODB, SPEF, SDC, and native STA logs.

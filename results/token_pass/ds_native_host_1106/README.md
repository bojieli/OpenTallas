# Frozen native HOST-to-first-dispatch successor

Source tools/s81/native_host_link_tb.py patches the retained native-KS TB into a default-off NATIVE_HOST_LINK mode. Actual type1 HOST frames pass through the corrected physical peer; all515 decoded bits and word order are checked at LEP and SEQ. After the actual issuer seals and reaches phase0, a real type2 KS packet requests the existing bounded first dispatch. No HOST or KS force is active under this flag. The raw fixture valid-word gaps are retained and stretched by peer ready/valid backpressure.

The selected cohort is the explicit11-01 frozen source with14 receipt-selected LP reset-origin parameters. Current-main, physical release and G5/token qualification remain open. This mode adds no DUT data/pin cycles.

Epyc2 /srv/opentallas-scratch2/claude/codex-ds-native-host-1106, unit3890763-1793966677. Build only the top and reuse392original+3repaired LP shared libraries; no all-array hierarchy build or new LP compile. The frontend passed239.974s/16.675GB. Backend, shared link and loader passed. The bounded runtime completed successfully; see the collected result below. Read top_*.rc/log and diag/result.json; failures are retained.

The recorded command uses NCYC11000, HOSTIN job0_s5.memh, HOSTN2875, HOST_T0=16 and NATIVE_HOST_LINK. It stops one edge after first native KS-triggered VO using the existing diagnostic summary collector. Actual queue/LEP/SEQ timestamps are observed at negedge valid presentation; receiver capture follows at the next posedge. Transport deltas compare the same event convention.

## Collected native HOST-to-first-dispatch result

PASS:575/575 HOST frames were queued, decoded by the real LEP and delivered to SEQ, with exact515-bit content and order checked in the bench. Actual external returned THOST_ALIVE545 enabled queuebase562. First HOST:queue562→LEP721→SEQ809; last:queue3432→LEP3590→SEQ3678. All575 transport measurements show queue→LEP158/159 edges and LEP→SEQ88 edges.

Actual KS received3955, word1094007d001388, peerfault00. First VO was south3967, payload000000000000000000000000000000000000000000000000000000001fc0000200801. The explicit first-dispatch stop finished3968. All266 landings ready (last286), faults0, no host fault; measured period833000fs. Runtime rc0,1648.12s. See result.json, transport_profile.json and run.log.

This closes the declared native HOST programming/KS reception/first VO existence smoke on the frozen11-01 source. It does not compare every compiled-calendar command or establish arithmetic output: the bench deliberately ends after first VO, TV count0. Full layer numerical/token completion and current-die source-cohort integration remain open. The current wc1 origin proposal was not activated. No new simulation was run to collect this terminal result.

## Which host order this diagnostic uses (2026-12-25)

This diagnostic waits for the die's alive word before it sends (`NATIVE_HOST_REMOTE_ALIVE`). A die built with `OT_S81_STATUS_HOLD_HOST` stays silent until the host has spoken, so this diagnostic would wait for ever on it. The order for such dies, and the fault check over all dies before a token is taken, are in `tools/s81/s81_host_start.py`; its test is `tools/s81/test_s81_host_start.py`.

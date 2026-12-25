# Placement tap stage budget

The optional `OT_TAP_MEASURED_CAP` setting tests trees whose earliest routed sink is already beyond the plan's upper bound. A placement-only estimate may have added several stages to that tree. The existing global-route pass can pad a tree again, but has no rule for subtracting a placement delay chain.

Use the ordinary guarded placement pass and keep the GRT balance pass. Leave this variable unset for the default flow. Set it only on the reviewed design and supply a comma-separated list of rows. Each row has the following fields in order.

```
tap:source_signature:raw_mean:raw_min:raw_max:sinks:target:window:grt_min:stages:cap
```

- Select a grid tap named `clk_tN`. Use the complete sink set from a control with matching placement, libraries, constraints and tool versions.
- Compute the SHA256 source signature using the same Tcl serialization as `tb_cap_source` in `tap_balance.tcl`. It includes the block name, tap name, exact BTerm box in DBU and sorted list of sink pin paths. The Tcl command sends the list to sha256sum without an appended newline. Use the unpadded sink set. If measuring on a saved control, verify its delay stages are single-input, single-output pass-through buffers with no branch or sink changes.
- Read the rounded mean, minimum, maximum, sink count and target from the placement `OT_TAP_BALANCE it0` line. Use the configured window. All times are integer picoseconds.
- Record the minimum over all sinks and all GRT passes including iteration zero. Reject trees with any early or in-window sinks. Reject any core pin or unmeasured sibling.
- Trace the connected placement delay stages out of the BTerm in the control ODB. Count all placement passes exactly once. Record that count as `stages` and choose a smaller positive cumulative budget as `cap`. The bound guard can still undo a chain and retry with fewer cells.

The live pass validates the tap identity, complete sink membership, initial measurements, policy and bounds before editing. The prior stage count and routed minimum are supplied measurements. Keep the source ODB, route log and associated hashes for independent review. These inputs cannot be verified from the new placement alone.

A stage budget changes common latency. It cannot address a large spread within a tree. Repeat routed setup, hold, skew and DRC on the revised design before adoption.

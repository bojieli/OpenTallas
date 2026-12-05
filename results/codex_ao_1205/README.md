# QC parent generation at 833 ps

The primary measurement expands the four November 3–4 routed QC children in parent `slw_su_l0__cl1a1c1f8f`. The archived parent and children stay byte-identical to their recorded ODB hashes. The November 24 children are a separate generation.

`parent_rebind.json` identifies each physical child instance, the corner analyses that consumed it, the worst internal paths, router counts, fresh final-ODB counts and marker types. A null index entry identifies an uncounted sibling diagnostic. The original signed records are retained separately. `child_generation.json` records the hashes of the older published and parent-consumed timing abstracts. Flat timing reads each child netlist and parasitics directly.

The retained replay workspace on epyc8 is `/srv/opentallas-scratch2/claude/CODEX-AO`. From that directory, run one corner at a time through fleet admission, with `bash clean/TT.sh` or `bash clean/FF.sh`. The Tcl, stitch and extraction sources under `replay/` show the exact path selection and parasitic annotation. The eight forwarded-clock instance names in the primary analysis netlist and SPEF are disambiguated from their output net names. Lane 1 omits unconnected physical-only decap instances in its analysis netlist. The archived routed databases retain both. Sibling timing uses its archived per-port FF clock offsets and TT offsets derived from its original 833 ps plan. Sibling logs retain their annotation warnings.

The original merged-DRC PASS receipt includes an empty mutable SRAM. The two audit rows in `merged_receipt_audit.tsv` identify the affected archived generations. Strict ROM-only-empty merged closure remains open. Equivalence is pending. No signed inventory changes accompany this result.

`rebound/signoff.json` is the scoped timing record for the primary pair. It contains the original routed database hash, the historical sign-off record hash and the exact four child database hashes used in both flat corner runs. Its verdict covers internal register timing.

To reproduce a sibling from the retained compressed parent SPEF, use the lane's `siblings/<master>/run.sh` through fleet admission. It decompresses the input, rebuilds the sibling stitch files and runs both corners. The archived logs and exact Tcl used for each sibling are included here.

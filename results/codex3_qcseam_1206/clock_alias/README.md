# Routed clock-port aliases

The static parent replay found SPEF-driver warnings for 11 forwarded
outputs. The selected routed child records were `158b405c3ee5` for
`sle_fw_v1__clf58b4dfb` and `aafa80eb16a3` for `tt_ctlm`.
The routed DEF binds each public BTerm to the final output buffer net.
The Verilog cell pins on the pre-buffer net use the BTerm identifier,
which creates a feedback loop when combined with the output assign.

`normalize_clock_ports.py` verifies both DEF bindings. It renames only
the Verilog pre-buffer cell connection and SPEF name-map entry to keep
the public BTerm and its top-level connectivity. The exact pre-buffer
SPEF components and output BTerm remain in the re-extracted ILMs.
The `*_restored.json` records confirm all 11 recovered chains and their
retained routed capacitance and resistance. Both compact views use the
matching TT RVT and multi-Vt libraries and have zero unknown cells.

The regenerated compact views, source archives, and logs are in
`epyc8:/srv/opentallas-scratch2/claude/CODEX3-QCSEAM/clock_alias`.
The final extraction units were
`oth-ubuntu-255002-1796548187` and `oth-ubuntu-194338-1796548112`.
Both completed with exit 0. The earlier RVT-only ILMs are retained as
failed fixtures. The corrected partial-parent timing run has its own
directory under `CODEX3-QCSEAM/corrected`.

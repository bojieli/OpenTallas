# QC west SU_C cl92142dac placement ECO

At 833 ps the hold-first physical ECO measured TT setup **−25.917 ps** and internal FF hold **+3.009 ps**. Sizing the same legalized design measured **−9.103 ps** and **+3.009 ps**. The FF minimum including ports was −96.259 ps on each design. These are propagated-clock, calibrated placement estimates on post-CTS databases. The routed timing, router DRC, fresh DRC, short scan, merged DRC and export still require routed artifacts.

The original worst path ran from the VM fault register `ofbt` to bit 57 of the controller output station. Two fault gates sat near y=55 µm while the source and sink sat near y=374 and 440 µm. Moving just that path transferred the violation to another input of the fault OR. The joint ECO relocated the data gates, selected equal-footprint threshold-voltage variants, and divided long side-input wires with buffers. The hold-first joint pass added 39 repeaters after the preceding 42-repeater stage. The ECO preserves the logical pipeline and clock period. The measured PG count was 1,261,400 bound terminals and zero opens in the final joint branch.

## Replay on epyc8

Run from a checkout of this evidence. The driver requires the source kit and baseline ODB on the same EPYC host used for admission. It verifies the private image ID, checked input hashes and baseline hash before creating a new durable directory. It sends every OpenROAD invocation through ot-run. The setup and hold arms can be run independently.

```bash
lane=/srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl92
kit=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_1204/private/QC-RESIDUE/slw_su_c__cl92142dac_1205091940/gen/slw_su_c__cl92142dac
bash replay.sh hold-first epyc8 "$kit" "$lane/hold_first/cts_input.odb" "$lane/replay_hold_01"
bash replay.sh setup-first epyc8 "$kit" "$lane/cts_input.odb" "$lane/replay_setup_01"
```

The hold-first baseline is the legalized QC-RESIDUE two-scene repair, SHA-256 `b16279888814e336f4397c3218587e1c536fd6ae8fb3a9c7ad75fdad5d072c4f`. The setup-first baseline is its prior CTS ODB, SHA-256 `7555074176050f024f699d05ced85314174ec7abcf53e8c78b12e2dd672882aa`. The immutable baselines and routed input libraries live on durable scratch. The input manifest covers the active kit SDC, FF core-tap overlay, RC table, calibration overlay, helper scripts and libraries in the kit. The stock standard-cell libraries and OpenROAD executable come from the pinned container image.

1. **Hold-first** starts by reporting the three setup endpoints below −42 ps. It buffers long sources and sinks adjacent to the 38 critical data gates. The buffered candidate is the input to the joint pass. The driver copies its path report, solves gate and repeater positions together, applies the gate moves, inserts new repeaters on affected branches and legalizes. It reports TT on this ODB and on the subsequent setup-sizing pass. A separate FF-only session binds the FF clock overlay, reports all-path hold, and then reports internal hold after excluding boundary launch and capture ports.
2. **Setup-first** starts with the 16 baseline data paths below −42 ps. It first redistributes existing repeaters, then moves data logic, adjusts threshold variants and buffers the long branches adjacent to those edits. A final sizing pass produces the +5.238 ps TT candidate. The original run's native pre-GRT FF census on the earlier −40.163 ps checkpoint measured −210.07 ps on cross-tap paths and −103.73 ps on same-tap paths. That census used the native pre-GRT RC and boundary frame.

The `common` directory contains the exact shared Tcl prefix and tails. The driver concatenates them to reconstruct the actual stage scripts. The actual source digests are in `evidence/source_pins.json`. The hold-first script only reads the nine macro records from its starting obstacle table. `hold_first/macro_boxes.tsv` preserves those nine records. The evidence directory holds the measured results, ODB hashes, job units and filtered source log lines. Replay outputs and job logs stay in the new destination. The routed arm started from `hold_joint/branch.odb` with SHA-256 `415019b2f78d1f9f79c854e8d27c1143a123f559c3f982004c8d40be0ac4210d`.

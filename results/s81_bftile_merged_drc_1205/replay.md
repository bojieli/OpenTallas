# S81 BFTILE 833 ps routing ECO

The replay inputs and the measured outputs are on epyc7 under
`/srv/opentallas-scratch2/claude/CODEX2-BFT/build5`. The input
`source_grt.odb` is the COL-BFT S2 **detailed-route** checkpoint used as a
warm seed for ORFS stage 5_2. Its SHA256 is recorded in replay_inputs.sha256.

1. For each of the six logic views from COL-BFT S1, run the command below in the
   pinned ORFS image. Keep the source views read-only. Leave the ROM abstract
   intact. Compare the output hashes with seed_measurements.json.

   ```sh
   klayout -b -r core_cut_keepout.py -rd gds=core.gds -rd lef=core.lef -rd out=derived.lef
   ```

2. For the CFG master, remove the extra M5 PORT rectangle
   (4.464, 29.365)–(15.960, 30.899) µm from the derived clock pin. The
   pin and stack from the routed child BTerm are recorded in cfg_clock_pin.json.
   Match the bound views to derived_view_provenance.json.
3. The exact cut geometry in the bound views is mirrored into the ODB masters
   by `build5/cut_obs.tcl`. With the private kit mounted at /work, run
   routed_eco.tcl in OpenROAD with SEED set to the source checkpoint and DEST
   set to the kit's stage 5_1 ODB destination. The Tcl also installs the two
   repaired clocks and the PG stripe/via edits. Stage 5_2 then runs the
   normal ORFS detailed router. The commands are preserved in build5/run.sh.
4. The final records are produced from the resulting routed DB by ORFS finish,
   extracted TT and FF STA, fresh OpenROAD DRC, a full-parent all-layer short
   scan and the stock location-matched merged-GDS deck. The merged verdict
   permits empty ROMs. The source GDS fills all logic instances.

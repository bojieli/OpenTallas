# West SU_C cl19 post-CTS setup and hold

Starting from the native multiscene-repaired west SU_C checkpoint, the local OR3 rewrite and repeater changes reached +0.944 ps TT setup and +0.737 ps isolated FF internal hold on the calibrated placement RC at 833 ps. TNS was zero at both corners. The native placement FF RC instead measured −54.737 ps on 2,070 internal endpoints. The two RC frames are recorded separately. These are pre-route estimates.

The source snapshot is retained on epyc9 under `/srv/opentallas-scratch2/claude/CODEX2-QCSUC/cl19/native/repaired.odb`. It was copied from the generated kit immediately after its stock TT/FF repair wrote `4_cts.odb.tt`, before subsequent flow stages. Checksums identify the input and both physical outputs. All other generated kit views are identical to those in the accompanying original cl19 OR3 reproducer. The native input includes 57,185 cells added by the original multiscene repair.

For a replay, stage the original OR3 reproducer’s pinned generated inputs in a fresh kit, substitute this exact snapshot as `repaired.odb`, and copy in the four Tcl files in this directory plus `rd_branch.tcl`, `core_busy_seats.tsv` and `lineplan.py` from the original reproducer. In successive unprivileged ot-run/OpenROAD containers with the same pinned image, set the environment and run the indicated Tcl file from `/work`. Enable eight threads for the measurements. The original OR3 step used twelve threads.

| Stage | ODB | Extra environment | Tcl | Produced ODB |
| --- | --- | --- | --- | --- |
| Detect reordered commutative OR5 terms and apply local rewrite | /work/repaired.odb | OT_CTS_MULTISCENE=0 | native_or3.tcl | /work/or3.odb |
| Resize 118 cells on 27 paths and move 143 repeaters | /work/or3.odb | OT_CTS_MULTISCENE=0 | nativefit.tcl | /work/nativefit.odb |
| Measure standalone FF native and calibrated RC | /work/nativefit.odb | OT_CORNER=FF | ff_fit_safe.tcl | Read only |

The final FF script sources the initialization portion of the stock `postcts_gate.tcl`, loading the exact FF libraries and virtual-clock overlay. For this step also stage the original generated kit’s small top-level Python, JSON and Tcl files, including `postcts_gate.tcl` and its clock-contract and library-selector dependencies. It reports the internal register-clock-pin to register-data-pin minimum and measures both physical RC frames. The FF job ran on epyc7 from a copied 447 MB checkpoint. Full sign-off requires routed timing, DRC and export.

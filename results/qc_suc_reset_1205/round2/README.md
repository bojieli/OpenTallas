# SU_C reset repeater placement

All three experiments start with the round-one slw_su_c__cl92142dac checkpoint. Read parent README for input SHA256, SDC and calibration. This is ideal-clock TT static timing after detailed placement. No cycles were added. All time values are ps.

| Trial | rsl1 capture | rsl1 launch | Worst setup | Worst measured input |
|---|---:|---:|---:|---:|
| Copy 13 buffers along original reset trunk (r2) | +224.920 | −80.930 | −485.560 | −180.910 |
| Eight output buffers east of VM macro (corridor) | +70.100 | +314.774 | −495.741 | −180.910 |
| Same corridor plus rsc flop and six buffers (paired) | +69.386 | +314.700 | −425.925 | −180.910 |

In the paired database, rsc capture is +69.393 and its path to the VC macro reset is +46.855. The worst setup path is now rd_v to su8/red_busy. CTS starts from the paired checkpoint. The three trials used the unmodified 3_place.sdc with its declared 0 ps setup and 25 ps hold uncertainties. FF hold requires separate analysis.

Run check.py to validate the reports. For physical replay in an admitted job, mount the original generated kit read-only at /kit and a lane-owned writable directory at /out in openroad/orfs:asap7lock. Run OpenROAD on paired.tcl. For either earlier trial, apply the trial's variant.patch to a private copy of paired.tcl. Each writes a legalized repeat.odb and timing reports.

A separate placement sensitivity run used 1,666 ps on all primary clocks and 833 ps for the half-cycle constraints. It doubled all maximum port delays, retained each minimum port delay, and set setup uncertainty to 60 ps. TT setup measured +8.990 ps at x_su_l1_p1_i[63]. FF hold measured −397.890 ps from the PG macro to rapg.q[109] in the same ideal-clock placement frame, using FF Liberty and the checkpoint's source latencies. This is a 50% clock-rate reduction for a candidate common parent clock. The issued route uses 833 ps. The sensitivity run does not establish a new parent implementation or a token rate.

## Archived western station comparison

The prior exported slw_st_a_v2__clf4365a62 is a western comparison for the open eastern station. Router count 0, fresh final-ODB DRC 404, archived TT −4.83 ps and FF +10.07 ps including ports. The standard merged checker reports 0 new hard-core, 0 parent, and 0 unchecked markers, with ot_sram_1r1w_128x256_m1_r2c2 and ot_sram_1r1w_32x64_m1 declared empty. Its record identifies seven hard logic masters, with exact LEF provenance marked unknown. The sender-min frame uses −85 ps input and +114.7 ps output minimum delay against the virtual clock. The separate real-parent qualification is outstanding. The build and export predate CODEX-L. The archive and report paths and hashes are in west_station/audit.json.

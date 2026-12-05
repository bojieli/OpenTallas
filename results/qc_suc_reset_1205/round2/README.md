# SU_C reset repeater placement

All three experiments start with the round-one slw_su_c__cl92142dac checkpoint. Read parent README for input SHA256, SDC and calibration. This is ideal-clock TT static timing after detailed placement. No cycles were added. All time values are ps.

| Trial | rsl1 capture | rsl1 launch | Worst setup | Worst measured input |
|---|---:|---:|---:|---:|
| Copy 13 buffers along original reset trunk (r2) | +224.920 | −80.930 | −485.560 | −180.910 |
| Eight output buffers east of VM macro (corridor) | +70.100 | +314.774 | −495.741 | −180.910 |
| Same corridor plus rsc flop and six buffers (paired) | +69.386 | +314.700 | −425.925 | −180.910 |

In the paired database, rsc capture is +69.393 and its path to the VC macro reset is +46.855. The worst setup path is now rd_v to su8/red_busy. CTS starts from the paired checkpoint. The three trials used the unmodified 3_place.sdc with its declared 0 ps setup and 25 ps hold uncertainties. FF hold requires separate analysis.

Run check.py to validate the reports. For physical replay in an admitted job, mount the original generated kit read-only at /kit and a lane-owned writable directory at /out in openroad/orfs:asap7lock. Run OpenROAD on paired.tcl. For either earlier trial, apply the trial's variant.patch to a private copy of paired.tcl. Each writes a legalized repeat.odb and timing reports.

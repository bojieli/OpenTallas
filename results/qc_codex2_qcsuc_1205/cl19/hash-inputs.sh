#!/bin/bash
set -euo pipefail
cd /work
{
    sha256sum base.odb config.mk constraint.sdc core_taps_ff.sdc vclk_corner.tcl tt_setup_repair.tcl tt_path_dump.tcl loop_strip.tcl setRC_rcx.tcl rc_wire_cal.tcl rc_signal_adjust.tcl clock_family.tcl
    find macros nomcap rtl -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum
} >reproducer/inputs.sha256
sha256sum drive.odb channel_drive.odb or3.odb >reproducer/measured-outputs.sha256

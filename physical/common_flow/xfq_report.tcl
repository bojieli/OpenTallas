# xfq_report.tcl : after placement; env ODB, KIT (folder with xfq_modes.txt, written by the hook; without it every lane counts as direct unless a fixed seat shows d1).  Changes nothing.
source [file join [file dirname [info script]] xfq_core.tcl]
read_db $::env(ODB); if {[info exists ::env(KIT)] && [file exists $::env(KIT)/xfq_modes.txt]} { oxq_read_modes $::env(KIT)/xfq_modes.txt } else { puts "OT_XFQ NOTE no xfq_modes.txt" }
oxq_collect; oxq_warn; oxq_report placed; puts OT_XFQ_REPORT_END

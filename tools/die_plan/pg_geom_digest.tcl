# No-geometry-change proof of the pg_connectivity in-memory global connect (PG-AUDIT/GATE2).  Run like
# pg_connectivity.tcl (PG_ODB, PG_OUT, both files side by side): writes $PG_OUT/before.def (database as stored) and
# $PG_OUT/after.def (after the checker's global-connect step), no PSM, nothing written to the database.  Then
#   python3 -I pg_geom_digest.py $PG_OUT/before.def $PG_OUT/after.def
set ::env(PG_DIGEST) 1
source [file join [file dirname [info script]] pg_connectivity.tcl]

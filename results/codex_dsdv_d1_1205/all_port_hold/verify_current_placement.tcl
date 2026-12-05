read_db /$::env(CASE)/$::env(DBNAME)
set b [ord::get_db_block]
set cleared 0
foreach c [$b getMarkerCategories] {
 if {[$c getName] eq "DPL"} {
   puts "PREVIOUS_DPL_CATEGORY [$c getName]"
   odb::dbMarkerCategory_destroy $c
   incr cleared
 }
}
puts "PREVIOUS_CATEGORY_COUNT $cleared"
set result [catch {check_placement -verbose -report_file_name /out/$::env(CASE).json} message]
puts "RECOMPUTED_PLACEMENT $::env(CASE) $result $message"
if {($::env(CASE) eq "control" && !$result) || ($::env(CASE) eq "seated" && $result)} {error "unexpected result"}

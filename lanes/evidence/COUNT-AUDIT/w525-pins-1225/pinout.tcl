read_db $::env(DBQ); set b [ord::get_db_block]
set r [$b getDieArea]; puts "PO DIE [$r xMin] [$r yMin] [$r xMax] [$r yMax]"
set r [$b getCoreArea]; puts "PO CORE [$r xMin] [$r yMin] [$r xMax] [$r yMax]"
puts "PO DBU [$b getDbUnitsPerMicron]"
foreach t [$b getBTerms] { foreach p [$t getBPins] { foreach x [$p getBoxes] { set l [$x getTechLayer]; puts "PO PIN [$t getName] [$t getIoType] [$t getSigType] [expr {$l eq "NULL" ? "VIA" : [$l getName]}] [$x xMin] [$x yMin] [$x xMax] [$x yMax]" } } }
puts "PO DONE"; exit

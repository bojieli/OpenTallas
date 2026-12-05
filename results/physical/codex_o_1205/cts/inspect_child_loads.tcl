read_db /child/6_final.odb
set b [ord::get_db_block]
foreach port {clk clk_t1 clk_c0 clk_c1 clk_c2} {
 set t [$b findBTerm $port]
 set net [$t getNet]
 set cells {}
 if {$net ne "NULL"} {foreach p [$net getITerms] {lappend cells "[[$p getInst] getName]/[[$p getMTerm] getName]"}}
 puts "WING_PORT $port [llength $cells] $cells"
 if {$port in {clk clk_t1} && [llength $cells]} {error "unexpected load $port"}
}

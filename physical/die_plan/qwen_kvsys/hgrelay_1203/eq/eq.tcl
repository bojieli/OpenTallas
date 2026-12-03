# BB=<dir> GOLD=k0.il GATE=<k1.il|mut.il> yosys -c eq.tcl : equivalence with the SRAMs cut open
yosys -import
foreach n {gold gate} f [list $::env(GOLD) $::env(GATE)] {
  foreach s {ot_sram_1r1w_64x128_m1_r2c2_bb.v ot_sram_1r1w_256x128_m1_r2c2_bb.v} { read_verilog -sv -lib [file join $::env(BB) $s] }
  read_rtlil -nooverwrite $f
  yosys rename hgstrap $n
  yosys cd $n
  expose -evert t:ot_sram_*
  yosys cd ..
  design -stash d_$n
}
design -copy-from d_gold -as gold gold
design -copy-from d_gate -as gate gate
async2sync
equiv_make gold gate equiv
hierarchy -top equiv
equiv_simple -undef
equiv_struct
equiv_induct -undef -seq 3
equiv_status -assert

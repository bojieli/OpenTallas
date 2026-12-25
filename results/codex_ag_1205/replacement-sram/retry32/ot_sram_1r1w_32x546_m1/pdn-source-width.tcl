add_global_connection -net VDD -inst_pattern .* -pin_pattern {^VDD$} -power
add_global_connection -net VSS -inst_pattern .* -pin_pattern {^VSS$} -ground
global_connect
set_voltage_domain -name CORE -power VDD -ground VSS
define_pdn_grid -name grid -voltage_domains CORE -pins M4
add_pdn_stripe -grid grid -layer M1 -width 0.018 -pitch 0.54 -offset 0 -followpins
add_pdn_stripe -grid grid -layer M2 -width 0.018 -pitch 0.54 -offset 0 -followpins
add_pdn_stripe -grid grid -layer M3 -width 0.090 -spacing 0.162 -pitch 4.32 -offset 0.32
add_pdn_stripe -grid grid -layer M4 -width 0.096 -spacing 0.384 -pitch 0.768 -offset 0.432 -starts_with POWER
add_pdn_connect -grid grid -layers {M1 M2}
add_pdn_connect -grid grid -layers {M2 M3}
add_pdn_connect -grid grid -layers {M3 M4}

"""Continue the generated combo clock kit through DRT and both RCX timing passes."""
from pathlib import Path

out = Path('out')
tcl = (out / 'combo.tcl').read_text()
prepare, rest = tcl.split('source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl\n', 1)
constraint = rest.split('estimate_parasitics -global_routing\n', 1)[1]
prepare = prepare.replace(' -allow_congestion', '')
guarded_route = prepare.replace('} e]} { puts "OT_GRT_ERROR $e" }', '} e]} { error "OT_GRT_ERROR $e" }')
(out / 'route.tcl').write_text(guarded_route + '''
write_db /out/combo_grt.odb
detailed_route -output_drc /out/combo_drc.rpt -output_maze /out/combo_maze.log
if {![design_is_routed]} { error "combo has unrouted nets" }
write_db /out/combo_drt.odb
puts OT_DETAIL_ROUTE_COMPLETE
''')
prefix = '\n'.join(line for line in tcl.splitlines() if line.startswith('foreach f [glob $::env(LIBDIR)'))
assert prefix
(out / 'extract.tcl').write_text(prefix + '''
read_db /out/combo_drt.odb
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules
write_spef /out/combo_$::env(CORNER).spef
read_spef /out/combo_$::env(CORNER).spef
''' + constraint)

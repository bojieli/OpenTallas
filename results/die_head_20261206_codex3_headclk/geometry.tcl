read_db /input.odb
write_def /out/routed.def
drt::check_drc -output_file /out/fresh_drt.rpt
puts CODEX3_FRESH_DRT_DONE

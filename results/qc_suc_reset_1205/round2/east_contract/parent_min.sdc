# Apply after the station sign-off corner binds vclk and the standard sender_min overlay.
set selected [get_ports {x_hc1_i[*] cws0_i[*] arst_n start_i[*]}]
puts "CONTRACT inputs=[llength $selected]"
if {[llength $selected] < 1000} {error "missing station inputs"}
set_input_delay -min 40.0 -clock vclk $selected

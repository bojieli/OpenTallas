module tb;
reg wclk=0, rclk=0, re=0, we=0;
reg [5:0] ra=0, wa=0;
reg [545:0] value=0, mask=0;
wire [545:0] expected, observed;
ot_sram_1r1w2c_64x546_m1 ref_mem(.wclk(wclk),.rclk(rclk),.r_ce_in(re),.w_ce_in(we),.r_addr_in(ra),.w_addr_in(wa),.wd_in(value),.w_mask_in(mask),.rd_out(expected));
candidate test_mem(.wclk(wclk),.rclk(rclk),.r_ce_in(re),.w_ce_in(we),.r_addr_in(ra),.w_addr_in(wa),.wd_in(value),.w_mask_in(mask),.rd_out(observed));
integer checks=0;
task write_word(input [5:0] a, input [545:0] d, input [545:0] m);
  begin wa=a;value=d;mask=m;we=1;#2;wclk=1;#2;wclk=0;#2;end
endtask
task check;
  begin #1;if ($isunknown(expected) || expected !== observed) begin $display("expected %h observed %h, word %d",expected,observed,ra); $fatal(1,"mismatch %d",checks);end
    checks=checks+1;$display("full-width check %d",checks);$fflush();end
endtask
task read_word(input [5:0] a);
  begin ra=a;re=1;#2;rclk=1;check;rclk=0;#2;end
endtask
initial begin
  write_word(0,'0,'1);write_word(63,'1,'1);write_word(31,{273{2'b01}},'1);
  read_word(0);read_word(63);read_word(31);
  write_word(0,'1,{273{2'b10}});read_word(0);
  wa=63;value=0;mask={182{3'b100}};we=1;ra=31;re=1;#2;wclk=1;rclk=1;check;rclk=0;
  wa=0;value='0;we=0;#2;rclk=1;check;rclk=0;wclk=0;#2;
  read_word(63);read_word(0);re=0;ra=31;#2;rclk=1;check;rclk=0;
  $display("PASS %d full-width output checks",checks);$finish;
end
endmodule

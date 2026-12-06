module tb;
reg wclk=0, rclk=0, re=0, we=0;
reg [5:0] ra=0, wa=0;
reg [545:0] value=0, mask=0;
wire [545:0] expected, observed;
ot_sram_1r1w2c_64x546_m1 ref_mem(.wclk(wclk),.rclk(rclk),.r_ce_in(re),.w_ce_in(we),.r_addr_in(ra),.w_addr_in(wa),.wd_in(value),.w_mask_in(mask),.rd_out(expected));
candidate test_mem(.wclk(wclk),.rclk(rclk),.r_ce_in(re),.w_ce_in(we),.r_addr_in(ra),.w_addr_in(wa),.wd_in(value),.w_mask_in(mask),.rd_out(observed));
integer i,j,checks=0,seed=19063;
task compare;
  begin
    #1;
    if ($isunknown(expected) || expected !== observed) $fatal(1,"mismatch i=%d mode=%d ra=%d", i,i%4,ra);
    checks=checks+1;
  end
endtask
task word;
  reg [545:0] next_value, next_mask;
  begin
    for(j=0;j<546;j=j+1)begin next_value[j]=$random(seed);next_mask[j]=$random(seed);end
    value=next_value; mask=next_mask;
  end
endtask
initial begin
  for(i=0;i<64;i=i+1)begin we=1;wa=i;word;mask='1;#2;wclk=1;#2;wclk=0;#2;end
  for(i=0;i<512;i=i+1)begin
    if(i%64==0) $display("verified preceding %d mixed cycles", i);
    word; we=i%7!=0; re=i==0 || i%5!=0; wa=$random(seed); ra=(i%2)?wa:$random(seed);
    if(i%4==2 && wa==ra)ra=~wa;
    #2;
    case(i%4)
    0:begin rclk=1;compare;rclk=0;#1;wclk=1;#2;wclk=0;end
    1:begin wclk=1;#1;rclk=1;compare;rclk=0;wclk=0;end
    2:begin wclk=1;rclk=1;compare;wclk=0;rclk=0;end
    3:begin wclk=1;#1;wa=~wa;mask=~mask;value=~value;we=!we;#1;rclk=1;compare;rclk=0;wclk=0;end
    endcase
    #2;
  end
  for(i=0;i<64;i=i+1)begin we=0;ra=i;re=1;#2;rclk=1;compare;rclk=0;#2;end
  $display("PASS %d full-width output checks",checks);$finish;
end
endmodule

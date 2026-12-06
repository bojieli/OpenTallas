from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
for source in sorted(root.glob("retry*/ot_sram*")):
    m = source.name
    scratch = TemporaryDirectory()
    d = Path(scratch.name)
    dual="1r1w2c" in m
    rows=64 if dual else 32
    width=6 if dual else 5
    ports=".rclk(rc), .wclk(wc)," if dual else ".clk(wc),"
    clocks="wc = 1; #1; wc = 0; #1; rc = 1; #1; rc = 0;" if dual else "wc = 1; #1; wc = 0;"
    (d/"test_impl.v").write_text((source/"candidate.v").read_text().replace("module "+m+" (","module candidate (",1))
    tb=f"""
module tb;
reg rc=0,wc=0,r=0,w=0;
reg [{width-1}:0] ra=0,wa=0;
reg [545:0] mask,wd;
wire [545:0] gold,out;
{m} dut({ports} .r_ce_in(r),.r_addr_in(ra),.rd_out(gold),.w_ce_in(w),.w_addr_in(wa),.wd_in(wd),.w_mask_in(mask));
candidate impl({ports} .r_ce_in(r),.r_addr_in(ra),.rd_out(out),.w_ce_in(w),.w_addr_in(wa),.wd_in(wd),.w_mask_in(mask));
integer i,j,checks=0,seed=19063;
task cycle;
 begin
   #2; {clocks} #2;
   if (checks != 0 || r) begin
     if ($isunknown(gold) || gold !== out) $fatal(1,"mismatch cycle %d addr %d",i,ra);
     checks=checks+1;
   end
 end
endtask
initial begin
 for(i=0;i<{rows};i=i+1) begin
    w=1; wa=i; mask='1;
    for(j=0;j<546;j=j+1) wd[j]=$random(seed);
    cycle;
 end
 for(i=0;i<512;i=i+1) begin
    r=i%7!=0; w=i%5!=0; wa=$random(seed); ra=(i%3==0)?wa:$random(seed);
    for(j=0;j<546;j=j+1) begin wd[j]=$random(seed); mask[j]=$random(seed); end
    cycle;
 end
 for(i=0;i<{rows};i=i+1) begin w=0;r=1;ra=i;cycle;end
 $display("PASS %d output checks",checks); $finish;
end
endmodule
"""
    (d/"tb.sv").write_text(tb)
    subprocess.run(["iverilog","-g2012","-s","tb","-o",str(d/"sim"),str(source/(m+".v")),str(d/"test_impl.v"),str(d/"tb.sv")],check=True)
    subprocess.run(["vvp",str(d/"sim")],check=True)
    scratch.cleanup()

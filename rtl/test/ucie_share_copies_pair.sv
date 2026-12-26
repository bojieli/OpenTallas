// equivalence of the select copies: registers of the shell + share, without and with OT_UCIE_TIMING
module pair #(parameter integer BADK=-1, BADS=0)(input clk,rst_n,input [599:0]p_d,input [567:0]r_d,input phy_rx_valid,input [596:0]phy_rx, output ok, output okf);
 reg [599:0]p;reg [567:0]r;reg [18:0]c;integer i;
 always @(posedge clk)begin p<=p_d;r<=r_d;for(i=0;i<19;i=i+1)c[i]<=(i==BADK)?(BADS==1?~r_d[566]:r_d[565]):r_d[566];end
 wire v0,v1;wire [1042:0]t0,t1;wire [1:0]rv0,rv1;wire [1161:0]rf0,rf1;wire f0,f1;
 share_old #(.RXW(597)) a(.clk(clk),.rst_n(rst_n),.tx_slot({r[566],p[598]}),.tx_valid({r[567],p[599]}),.p_frame(p[596:0]),.r_frame(r[564:0]),.rx_slot({r[565],p[597]}),.phy_rx_valid(phy_rx_valid),.phy_rx(phy_rx),.phy_tx_valid(v0),.phy_tx(t0),.rx_valid(rv0),.rx_frames(rf0),.fault(f0));
 share_new #(.RXW(597)) b(.clk(clk),.rst_n(rst_n),.tx_sel_r(c),.tx_slot({r[566],p[598]}),.tx_valid({r[567],p[599]}),.p_frame(p[596:0]),.r_frame(r[564:0]),.rx_slot({r[565],p[597]}),.phy_rx_valid(phy_rx_valid),.phy_rx(phy_rx),.phy_tx_valid(v1),.phy_tx(t1),.rx_valid(rv1),.rx_frames(rf1),.fault(f1));
 reg f0q;always @(posedge clk or negedge rst_n)if(!rst_n)f0q<=0;else f0q<=f0;
 assign ok=(t0==t1)&&(v0==v1)&&(rv0==rv1)&&(rf0==rf1);
 assign okf=(f1==f0q);
endmodule

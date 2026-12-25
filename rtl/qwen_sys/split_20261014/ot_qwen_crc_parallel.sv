`timescale 1ns/1ps
// Exact non-reflected CRC as a parallel GF(2) matrix. A serial RTL recurrence
// unrolls into ~90 reconvergent XOR levels at DW567; balanced reductions below
// express the same polynomial with ceil(log2(DW)) XOR levels, without latency.
// CRC16/CCITT or CRC32/IEEE, all-ones seed, no final complement.
module ot_qwen_crc_parallel #(parameter integer DW=567,CW=16)(
 input wire [DW-1:0] d,output wire [CW-1:0] q
);
 localparam [CW-1:0] POLY=CW==32 ? CW'(32'h04c11db7):CW'(16'h1021);
 function automatic [DW-1:0] mask(input integer ob);
  integer i;reg [CW-1:0] c;
  begin
   c=POLY;
   for(i=0;i<DW;i=i+1)begin
    mask[i]=c[ob];
    c={c[CW-2:0],1'b0}^(c[CW-1]?POLY:{CW{1'b0}});
   end
  end
 endfunction
 function automatic [CW-1:0] seed;
  integer i;reg [CW-1:0] c;
  begin
   c={CW{1'b1}};
   for(i=0;i<DW;i=i+1)c={c[CW-2:0],1'b0}^(c[CW-1]?POLY:{CW{1'b0}});
   seed=c;
  end
 endfunction
 localparam [CW-1:0] INIT=seed();
 for(genvar b=0;b<CW;b=b+1)begin:g_bit
  localparam [DW-1:0] M=mask(b);
  assign q[b]=^(d&M)^INIT[b];
 end
endmodule
`ifdef OT_QC_GS_LINK
// S81-RTL-MAIN 2026-12-25: the check CRC(d) != crc of a REGISTERED frame, split at that register.  d_n / crc_n are the frame one register earlier
// (the frame register's own D), sampled on the same edge: ne == (CRC(d) !== crc) of the registered frame, 0 added cycles.
// Before the register G partial parities per check bit (at most ceil(DW/G)+1 terms), behind it G-input XOR and one OR.
module ot_qwen_crc_split_ne #(parameter integer DW=567,CW=16,G=8)(
 input wire clk,input wire [DW-1:0] d_n,input wire [CW-1:0] crc_n,output wire ne
);
 localparam [CW-1:0] POLY=CW==32 ? CW'(32'h04c11db7):CW'(16'h1021);
 localparam integer S=(DW+G-1)/G;
 function automatic [DW-1:0] mask(input integer ob);            // as ot_qwen_crc_parallel
  integer i;reg [CW-1:0] c;
  begin
   c=POLY;
   for(i=0;i<DW;i=i+1)begin
    mask[i]=c[ob];
    c={c[CW-2:0],1'b0}^(c[CW-1]?POLY:{CW{1'b0}});
   end
  end
 endfunction
 function automatic [CW-1:0] seed;
  integer i;reg [CW-1:0] c;
  begin
   c={CW{1'b1}};
   for(i=0;i<DW;i=i+1)c={c[CW-2:0],1'b0}^(c[CW-1]?POLY:{CW{1'b0}});
   seed=c;
  end
 endfunction
 localparam [CW-1:0] INIT=seed();
 wire [CW-1:0] syn;
 for(genvar b=0;b<CW;b=b+1)begin:g_bit
  localparam [DW-1:0] M=mask(b);
  reg [G-1:0] pq;
  for(genvar g=0;g<G;g=g+1)begin:g_part
   localparam integer LO=g*S, W=(LO+S<=DW)?S:DW-LO;
   if(g==G-1) always @(posedge clk) pq[g]<=^(d_n[LO+:W]&M[LO+:W])^crc_n[b]^INIT[b];
   else       always @(posedge clk) pq[g]<=^(d_n[LO+:W]&M[LO+:W]);
  end
  assign syn[b]=^pq;
 end
 assign ne=(syn!=={CW{1'b0}});
endmodule
`endif

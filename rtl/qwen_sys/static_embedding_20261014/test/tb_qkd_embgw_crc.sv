`timescale 1ns/1ps
// KV-HUBWI-EMBGW: ot_qfd_emb_pkg::crc_sector (XOR-tree form) == the bit-serial zlib CRC of {E (4 B LE), data (32 B LE)}.
// The tree is affine over GF(2) by construction, as is the serial CRC, so the zero word plus every unit vector is a
// complete proof; random words on top.  +define+TBMUT flips one reference term and must FAIL.
module tb_qkd_embgw_crc;
  import ot_qfd_emb_pkg::*;
  function automatic [31:0] serial(input [24:0] e, input [255:0] d);
    reg [287:0] m; reg [31:0] c; integer i;
    begin
      m = {d, 7'd0, e}; c = 32'hffffffff;
      for (i = 0; i < 288; i = i + 1) c = (c >> 1) ^ ((c[0] ^ m[i]) ? 32'hedb88320 : 32'h0);
      serial = ~c;
    end
  endfunction
  integer errs = 0, n = 0, k;
  task automatic one(input [24:0] e, input [255:0] d);
    reg [31:0] got, exp_c;
    begin
      got = crc_sector(e, d); exp_c = serial(e, d);
`ifdef TBMUT
      exp_c[7] = exp_c[7] ^ d[100];
`endif
      n = n + 1;
      if (got !== exp_c) begin errs = errs + 1; if (errs < 4) $display("CRC e %h d %h got %h exp %h", e, d, got, exp_c); end
    end
  endtask
  initial begin
    one(25'd0, 256'd0);
    for (k = 0; k < 25; k = k + 1) one(25'd1 << k, 256'd0);
    for (k = 0; k < 256; k = k + 1) one(25'd0, 256'd1 << k);
    for (k = 0; k < 20000; k = k + 1)
      one(25'($urandom), {$urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom});
    $display("checks %0d errors %0d", n, errs);
    if (errs == 0) $display("PASS tb_qkd_embgw_crc"); else $display("FAIL tb_qkd_embgw_crc");
    $finish;
  end
endmodule

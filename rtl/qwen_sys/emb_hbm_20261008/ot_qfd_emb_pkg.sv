`timescale 1ns/1ps
// Qwen3-8B input embedding in attached HBM (emb-hbm 2026-10-08): the address map, the stored-copy ECC and the boot
// checksum shared by the hub gateway (ot_qfd_emb_gw), the strip engines (ot_qfd_emb_strip) and the benches.
//
// TABLE  151,936 rows x (4,096 INT8 codes + one BF16 row scale) = 622,633,728 + 303,872 B (RTL contract C1).
// LOGICAL SECTOR E (32 B, the boot / ingest RAW address, 25 b):
//   code  E = t * 128 + i            (token t < 151,936, sector i < 128 = codes 32 i .. 32 i + 31 of the row)
//   scale E = 151,936 * 128 + s      (s < 9,496 = the BF16 scales of tokens 16 s .. 16 s + 15, lane t mod 16)
// PHYSICAL (one full copy in EACH die's own 4 stacks; every sector of a row in a different pseudo-channel):
//   code  stack = i[6:5], PC = i[4:0]; PC-local p = t[9:0]: bank = {p[9:7], p[1:0]} (BG = p[1:0]), column = p[6:2];
//         row = ROW0 + t[17:10]  (rows ROW0 .. ROW0 + 148; 1,024 tokens a row index, the last one 384 used)
//   scale stack = s[6:5], PC = s[4:0]; p = 384 + s[13:7] (<= 458); row = ROW0 + 148 (the free part of the last row)
// So stack k holds code words 16 k .. 16 k + 15 of every row (sectors 32 k .. 32 k + 31, two a 512-b word: PCs 2m,
// 2m + 1 give word 16 k + m), every token is ONE column access in each of the 128 pseudo-channels, and the scale is one
// more access in one of them.  149 row indices x 128 PCs x 32 banks x 1 KiB = 596 MiB = 624.95 MB a die (99.7 % used).
// TWIN (option, off by default): a second copy TWIN_ROFF rows away in bank ^ 2 (the other bank-group pair).
// ECC: every stored sector is 256 data + 32 check bits = four SECDED(72,64) words (the KV path's / near-HBM row
//   client's SECDED72, ot_gpu_w6_secded_pkg encode64 bit layout), in the HBM3E ECC side-band (32 b a 32-B sector).
// CHECKSUM: per sector crc32 (IEEE, reflected, zlib.crc32) of the 36-byte message {E as 4 bytes LE, the 32 data bytes};
//   the boot checksum is the sum mod 2^32 over every loaded sector (order-independent: stacks load in parallel).
package ot_qfd_emb_pkg;
  localparam integer VOCAB = 151936;
  localparam integer NSEC  = 128;                  // code sectors a row
  localparam integer E_SCALE = VOCAB * NSEC;       // 19,447,808: first scale sector
  localparam integer NSCALE = VOCAB / 16;          // 9,496 scale sectors
  localparam integer E_END = E_SCALE + NSCALE;     // 19,457,304 logical sectors
  localparam integer E_ROPE = E_END;
  localparam integer E_ROPE_END = E_ROPE + 1024*128;
  localparam integer ROWS = 149;                   // row indices a copy
  localparam integer SCALE_P0 = 384;               // first PC-local index of the scale sectors (row ROW0 + 148)

  // EMB link class (link word tag [10:0]): [10] = 1, [9:8] kind, [7] poison, [3:0] sequence
  localparam [1:0] K_FETCH = 2'd0, K_BOOT_WR = 2'd1, K_BOOT_END = 2'd2;   // hub -> strip
  localparam [1:0] K_CODE = 2'd0, K_SCALE = 2'd1, K_STATUS = 2'd2;        // strip -> hub

  // physical location of a logical sector: {valid, stack[1:0], pc[4:0], bank[4:0], col[4:0], row_off[7:0]}
  function automatic [25:0] emb_loc(input [24:0] e);
    reg [24:0] s; reg [17:0] t; reg [6:0] i; reg [9:0] p; reg [7:0] ro; reg [1:0] k; reg [4:0] q;
    begin
      if (e < 25'(E_SCALE)) begin
        t = 18'(e >> 7); i = e[6:0]; k = i[6:5]; q = i[4:0]; p = t[9:0]; ro = 8'(t >> 10);
      end else if(e >= 25'(E_ROPE))begin
        s=e-25'(E_ROPE);t=18'(s>>7);i=s[6:0];k=i[6:5];q=i[4:0];p=t[9:0];ro=8'd149;
      end else begin
        s = e - 25'(E_SCALE); k = s[6:5]; q = s[4:0]; p = 10'(SCALE_P0) + 10'(s[13:7]); ro = 8'(ROWS - 1);
      end
      emb_loc = {e < 25'(E_ROPE_END), k, q, p[9:7], p[1:0], p[6:2], ro};
    end
  endfunction

  // the bank / column / row offset of token t's code sectors (the same in every PC)
  function automatic [17:0] code_bcr(input [17:0] t);   // {bank[4:0], col[4:0], row_off[7:0]}
    code_bcr = {t[9:7], t[1:0], t[6:2], 8'(t >> 10)};
  endfunction
  // token t's scale: {stack[1:0] [28:27], pc[4:0] [26:22], bank[4:0] [21:17], col[4:0] [16:12], row_off[7:0] [11:4],
  // lane[3:0] [3:0]}
  function automatic [28:0] scale_loc(input [17:0] t);
    reg [13:0] s; reg [9:0] p;
    begin
      s = 14'(t >> 4); p = 10'(SCALE_P0) + 10'(s[13:7]);
      scale_loc = {s[6:5], s[4:0], p[9:7], p[1:0], p[6:2], 8'(ROWS - 1), t[3:0]};
    end
  endfunction
  // the stack that holds logical sector e
  function automatic [1:0] stack_of(input [24:0] e);
    reg [24:0] s;
    begin
      s = e - 25'(E_SCALE);
      if(e>=25'(E_ROPE))begin s=e-25'(E_ROPE);stack_of=s[6:5];end
      else stack_of = (e < 25'(E_SCALE)) ? e[6:5] : s[6:5];
    end
  endfunction

  // ---- SECDED(72,64): ot_gpu_w6_secded_pkg layout (Hamming positions 1..71, check bits at 2^k, overall parity bit 71)
  function automatic [71:0] enc64(input [63:0] data);
    reg [71:0] c; integer p, k, j;
    begin
      c = '0; j = 0;
      for (p = 1; p <= 71; p = p + 1)
        if ((p & (p - 1)) != 0) begin c[p-1] = data[j]; j = j + 1; end
      for (k = 0; k < 7; k = k + 1)
        for (p = 1; p <= 71; p = p + 1)
          if ((p & (1 << k)) != 0 && p != (1 << k)) c[(1<<k)-1] = c[(1<<k)-1] ^ c[p-1];
      c[71] = ^c[70:0]; enc64 = c;
    end
  endfunction
  function automatic [287:0] enc256(input [255:0] d);
    enc256 = {enc64(d[255:192]), enc64(d[191:128]), enc64(d[127:64]), enc64(d[63:0])};
  endfunction
  // decode stage A: {syndrome[6:0], overall parity}
  function automatic [7:0] syn64(input [71:0] code);
    reg [6:0] sy; integer p, k;
    begin
      sy = '0;
      for (k = 0; k < 7; k = k + 1)
        for (p = 1; p <= 71; p = p + 1)
          if ((p & (1 << k)) != 0) sy[k] = sy[k] ^ code[p-1];
      syn64 = {sy, ^code};
    end
  endfunction
  // decode stage B: {ue, corrected, data[63:0]} from the code and its stage-A syndrome
  function automatic [65:0] cor64(input [71:0] code, input [7:0] so);
    reg [71:0] c; reg [6:0] sy; reg ov, ue, ce; reg [63:0] d; integer p, j;
    begin
      c = code; sy = so[7:1]; ov = so[0]; ue = 1'b0; ce = 1'b0;
      if (sy != 0) begin
        if (ov && sy <= 71) begin c[sy-1] = ~c[sy-1]; ce = 1'b1; end
        else ue = 1'b1;
      end else if (ov) begin c[71] = ~c[71]; ce = 1'b1; end
      d = '0; j = 0;
      for (p = 1; p <= 71; p = p + 1)
        if ((p & (p - 1)) != 0) begin d[j] = c[p-1]; j = j + 1; end
      cor64 = {ue, ce, d};
    end
  endfunction

  // ---- boot checksum: zlib.crc32 of {E (4 B LE), data (32 B LE)}, LSB first
  // KV-HUBWI-EMBGW 11-30: written as one XOR reduction a bit.  The 288-step bit-serial loop synthesised in front of a
  // flop (qkd_embgw_boot_s ck_c) as a chain of about 96 gate levels.  The CRC is affine over GF(2): bit j = K[j] ^ (xor
  // of the message bits {data[255:0], 7'd0, E[24:0]} selected by mask j); at most 153 terms, 8 XOR2 levels.  Same value
  // for every input (static_embedding_20261014/test/run_embgw_crc_gate.sh checks it against the serial definition).
  function automatic [31:0] crc_sector(input [24:0] e, input [255:0] d);
    reg [287:0] m;
    begin
      m = {d, 7'd0, e};
      crc_sector[0] = ^(m & 288'h04d101df481b4e5af182fa07eb46de2f17830a34c6f00657cee3d501744821120198da27);
      crc_sector[1] = ^(m & 288'h09a203be90369cb5e305f40fd68dbc5e2f0614698de00caf9dc7aa02e89042250131b44e);
      crc_sector[2] = ^(m & 288'h1344077d206d396bc60be81fad1b78bc5e0c28d31bc0195f3b8f5405d120844a0063689d);
      crc_sector[3] = ^(m & 288'h26880efa40da72d78c17d03f5a36f178bc1851a6378032be771ea80ba241089500c6d13a);
      crc_sector[4] = ^(m & 288'h4d101df481b4e5af182fa07eb46de2f17830a34c6f00657cee3d50174482112a018da275);
      crc_sector[5] = ^(m & 288'h9a203be90369cb5e305f40fd68dbc5e2f0614698de00caf9dc7aa02e89042255011b44ea);
      crc_sector[6] = ^(m & 288'h3091760d4ec8d8e6913c7bfd3af155eaf74187057af193a47616955c664065b801ae53f2);
      crc_sector[7] = ^(m & 288'h6122ec1a9d91b1cd2278f7fa75e2abd5ee830e0af5e32748ec2d2ab8cc80cb71015ca7e5);
      crc_sector[8] = ^(m & 288'hc245d8353b23639a44f1eff4ebc557abdd061c15ebc64e91d85a5571990196e300b94fca);
      crc_sector[9] = ^(m & 288'h805ab1b53e5d896e786125ee3ccc7178ad8f321f117c9b747e577fe2464b0cd400ea45b2);
      crc_sector[10] = ^(m & 288'h046462b534a05c860140b1db92de3cde4c9d6e0ae40930bf324d2ac5f8de38bb004c5143);
      crc_sector[11] = ^(m & 288'h08c8c56a6940b90c028163b725bc79bc993adc15c812617e649a558bf1bc71760098a286);
      crc_sector[12] = ^(m & 288'h11918ad4d28172180502c76e4b78f3793275b82b9024c2fcc934ab17e378e2ec0131450d);
      crc_sector[13] = ^(m & 288'h232315a9a502e4300a058edc96f1e6f264eb7057204985f99269562fc6f1c5d800628a1a);
      crc_sector[14] = ^(m & 288'h46462b534a05c860140b1db92de3cde4c9d6e0ae40930bf324d2ac5f8de38bb000c51435);
      crc_sector[15] = ^(m & 288'h8c8c56a6940b90c028163b725bc79bc993adc15c812617e649a558bf1bc71760018a286b);
      crc_sector[16] = ^(m & 288'h1dc9ac92600c6fdaa1ae8ce35cc9e9bc30d8888dc4bc299b5da9647f43c60fd2008c8af0);
      crc_sector[17] = ^(m & 288'h3b935924c018dfb5435d19c6b993d37861b1111b89785336bb52c8fe878c1fa5011915e0);
      crc_sector[18] = ^(m & 288'h7726b2498031bf6a86ba338d7327a6f0c362223712f0a66d76a591fd0f183f4a00322bc0);
      crc_sector[19] = ^(m & 288'hee4d649300637ed50d74671ae64f4de186c4446e25e14cdaed4b23fa1e307e9500645780);
      crc_sector[20] = ^(m & 288'hd84bc8f948ddb3f0eb6a343227d845ec1a0b82e88d329fe2147592f54828dc3901507527);
      crc_sector[21] = ^(m & 288'hb446902dd9a029bb27569263a4f655f723940fe5dc953993e608f0ebe419996001383069);
      crc_sector[22] = ^(m & 288'h6c5c2184fb5b1d2cbf2fdec0a2aa75c150ab15ff7fda757002f234d6bc7b13d301e8baf5);
      crc_sector[23] = ^(m & 288'hd8b84309f6b63a597e5fbd814554eb82a1562bfeffb4eae005e469ad78f627a701d175ea);
      crc_sector[24] = ^(m & 288'hb5a187cca5773ae80d3d810561ef092a552f5dc93999d397c52b065b85a46e5d003a31f3);
      crc_sector[25] = ^(m & 288'h6f920e4602f53b8aebf9f80d2898cc7bbdddb1a6b5c3a17844b5d9b67f00fda801ecb9c0);
      crc_sector[26] = ^(m & 288'hdf241c8c05ea7715d7f3f01a513198f77bbb634d6b8742f0896bb36cfe01fb5001d97381);
      crc_sector[27] = ^(m & 288'hba9938c743cfa0715e651a334925efc1e0f5ccae11fe83b6dc34b3d8884bd7b2002a3d24);
      crc_sector[28] = ^(m & 288'h71e37051cf840eb84d48ce61790d01acd6689368e50d013a768ab2b064df8e7701cca06f);
      crc_sector[29] = ^(m & 288'he3c6e0a39f081d709a919cc2f21a0359acd126d1ca1a0274ed156560c9bf1cef019940de);
      crc_sector[30] = ^(m & 288'hc35cc098760b74bbc4a1c3820f72d89c4e21479752c402be14c91fc0e73618cd00aa5b9a);
      crc_sector[31] = ^(m & 288'h826880efa40da72d78c17d03f5a36f178bc1851a6378032be771ea80ba24108900cc6d13);
      crc_sector = crc_sector ^ 32'h6ab6b2d5;
    end
  endfunction
endpackage

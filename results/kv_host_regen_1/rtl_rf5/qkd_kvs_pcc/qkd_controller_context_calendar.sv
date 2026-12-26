`timescale 1ns/1ps
// Boot-sealed, compressed fixed-cycle controller producer. No arrival/ready inputs.
// One image is reusable at each compiled layer start; layer/epoch are captured
// at start. cfg slots 0..15 use addr[4] for the high half of each 128-bit word.
// Word: start[15:0], count[25:16], burst_minus1[29:26], gap[37:30],
// command[80:38], mask[83:81] (RD, static column, write column),
// substitute_row[84], static_read[85], last event pin edge <=65535.
// Event first pin edge = captured go edge + start + 2 (input/output pin FFs).
// Every descriptor advances independently on absolute cycles; collisions fault
// without delaying any following event. Image capacity is checked by compiler.
module qkd_controller_context_calendar #(parameter integer REFRESH_ROOTS=0,CONTEXT_DESC=1,N=16, ROW0=64, MUT=0,CORE_CLOCK=0)(
 input wire hck,rst_n,
 input wire cfg_we,input wire [4:0] cfg_addr,input wire [63:0] cfg_data,
 input wire seal,go,input wire [15:0] epoch,input wire [5:0] layer,
 output wire static_cmd_owner,output wire [5:0] static_layer,output reg [42:0] static_cmd,
 output reg reserved_rd,reserved_static_col,reserved_write_col,
 output reg [15:0] static_epoch,output wire expected_raw_valid,
 output reg fault,output reg idle,
 input wire [13:0] ctx_t,input wire [1:0] cfg_stack,input wire [2:0] cfg_group
);
 initial if(N<1 || N>16)$fatal(1,"calendar descriptor capacity must be 1..16");
 initial if(ROW0!=64)$fatal(1,"static_cmd_owner reads active_row[6]: ROW0 must be 64");
 assign static_cmd_owner=active_row[6];   // as in the rf4 calendar: same reset, same load
 assign static_layer=active_row[5:0];   // the running layer, for the check of late static writes (rf4)
 (* keep *) reg rn;
 always @(posedge hck)rn<=rst_n;
 reg we_q,seal_q,go_q;reg [4:0] addr_q;reg [63:0] data_q;
 reg [15:0] epoch_q;reg [5:0] layer_q;
 // RF5: ctx_t arrives one edge after go; ctx_q one edge later, counts one more: go is used CTX_LATE edges after its capture.
 // epoch, layer and context hold for the whole pass, so they need no delay of their own.
 reg [13:0] ctx_q;reg [1:0] stack_q;reg [2:0] group_q;reg go_c,go_n;
 always @(posedge hck)begin ctx_q<=ctx_t;stack_q<=cfg_stack;group_q<=cfg_group;end
 wire [8:0] nk_c,nv_c;wire [7:0] k0_c;wire kb_c;reg [8:0] nk,nv;reg [7:0] k0;reg kb;reg ctx_bad;
 always @(posedge hck)begin nk<=nk_c;nv<=nv_c;k0<=k0_c;kb<=kb_c;ctx_bad<=ctx_q==0||ctx_q>8192;end
 qkd_kv_context_shape kshape(.ctx_t(ctx_q),.stack(stack_q),.group(group_q),.vpass(1'b0),.ordinal(9'd0),.count(nk_c),.k_count0(k0_c),.k_order_b(kb_c),.sector(),.last(),.invalid());
 qkd_kv_context_shape vshape(.ctx_t(ctx_q),.stack(stack_q),.group(group_q),.vpass(1'b1),.ordinal(9'd0),.count(nv_c),.k_count0(),.k_order_b(),.sector(),.last(),.invalid());
 reg [8:0] active_nk,active_nv;reg [7:0] active_k0;reg active_kb;
 always @(posedge hck)begin addr_q<=cfg_addr;data_q<=cfg_data;epoch_q<=epoch;layer_q<=layer;end
 always @(posedge hck or negedge rn)
 if(!rn)begin we_q<=0;seal_q<=0;go_c<=0;go_n<=0;go_q<=0;end
 else begin we_q<=cfg_we;seal_q<=seal;go_c<=go;go_n<=go_c;go_q<=go_n;end
 reg [127:0] image[0:N-1];reg [N-1:0] low_seen,high_seen;
 reg [11:0] rr_phase;
 always @(posedge hck or negedge rn)if(!rn)rr_phase<=0;else rr_phase<=(rr_phase == 12'd3775) ? 12'd0 : rr_phase + 12'd1;
 wire [15:0] root_wait[0:6];wire root_invalid;
 assign root_wait[0]=0;
 generate if(REFRESH_ROOTS!=0)begin:root_math
 initial if(N!=16)$fatal(1,"refresh profile reserves descriptor15 in16-word image");
 qkd_kv_refresh_roots roots(.now_phase(rr_phase),.due_phase(image[15][107:96]),.nk(nk),.nv(nv),.k0(k0),.kb(kb),.v_not_before(image[15][127:112]),
 .kdesc(root_wait[1]),.kgo(root_wait[2]),.krd(root_wait[3]),.vdesc(root_wait[4]),.vgo(root_wait[5]),.vrd(root_wait[6]),.invalid(root_invalid));
 end else begin
 for(genvar r=1;r<7;r=r+1)assign root_wait[r]=0;
 assign root_invalid=0;
 end endgenerate
 reg sealed;reg [15:0] active_epoch;reg [18:0] active_row;
 reg [15:0] wait_q[0:N-1];reg [9:0] left_q[0:N-1];(* keep *) reg [N-1:0] lz;reg [3:0] burst_q[0:N-1];
 wire [N-1:0] fire,live;
 genvar g;
 generate for(g=0;g<N;g=g+1)begin:events
 assign live[g]=lz[g];   // == (left_q[g]!=0)
 assign fire[g]=live[g]&&(wait_q[g]==0);
 end endgenerate
 reg [42:0] event_cmd;reg [2:0] event_mask;
 reg static_read;reg [42:0] selected_cmd;reg [8:0] selected_n;reg [15:0] next_wait;reg [1:0] bank_gap;integer fires,i;
 always @*begin
 event_cmd=0;event_mask=0;static_read=0;fires=0;selected_cmd=0;selected_n=0;
 for(integer k=0;k<N;k=k+1)if(fire[k])begin
 fires=fires+1;
 selected_cmd=image[k][84] ? {image[k][80:58],active_row,image[k][38]} : image[k][80:38];
 selected_n=image[k][87:86]==1?active_nk:active_nv;
 if(CONTEXT_DESC!=0 && image[k][88])begin
 selected_cmd[32:31]=2'b11;selected_cmd[30]=active_kb;selected_cmd[29]=image[k][87:86]==2;
 selected_cmd[28:20]=selected_n;selected_cmd[42:33]={2'b0,active_k0};
 end
 event_cmd=event_cmd | selected_cmd;
 event_mask=event_mask | image[k][83:81];static_read=static_read|image[k][85];
 end
 end
 wire raw,unused_put;wire [15:0] unused_epoch;
 // Compiler accounts original controller pin-to-raw offset exactly. This leaf
 // feeds the reservation pins, so its own two pin edges precede this pipe.
 qkd_static_kv_return_calendar #(.CORE_CLOCK(CORE_CLOCK)) raw_calendar(.pll_hbm(hck),.hrst(rn),
 .reserved_rd(reserved_rd),.reserved_static_read(reserved_static_col&&static_read_q),
 .reservation_epoch(static_epoch),.expected_raw_valid(raw),.compiled_hbm_put(unused_put),.expected_return_epoch(unused_epoch));
 assign expected_raw_valid=raw;
 reg static_read_q;
 always @(posedge hck or negedge rn)
 if(!rn)begin
 low_seen<=0;high_seen<=0;sealed<=0;active_epoch<=0;active_row<=0;active_nk<=0;active_nv<=0;active_k0<=0;active_kb<=0;
 static_cmd<=0;reserved_rd<=0;reserved_static_col<=0;reserved_write_col<=0;
 static_epoch<=0;static_read_q<=0;fault<=0;idle<=1;
 for(i=0;i<N;i=i+1)begin wait_q[i]<=0;left_q[i]<=0;lz[i]<=1'b0;burst_q[i]<=0;end
 end else begin
 static_cmd<=event_cmd;reserved_rd<=event_mask[0];reserved_static_col<=event_mask[1];reserved_write_col<=event_mask[2];
 static_epoch<=active_epoch;static_read_q<=static_read;idle<=!(|live)&&!go_c&&!go_n;
 if(fires>1 || (event_mask!=0 && (event_mask&(event_mask-1))!=0))fault<=1;
 if(we_q)begin
 if(sealed || |live || addr_q[3:0]>=N)fault<=1;
 else if(addr_q[4])begin image[addr_q[3:0]][127:64]<=data_q;high_seen[addr_q[3:0]]<=1;end
 else begin image[addr_q[3:0]][63:0]<=data_q;low_seen[addr_q[3:0]]<=1;end
 end
 if(seal_q)begin if((&low_seen)&&(&high_seen)&&!(|live))sealed<=1;else fault<=1;end
 if(go_q)begin
 if(!sealed || |live || we_q)fault<=1;
 else begin
 active_epoch<=epoch_q;active_row<=19'(ROW0)+{13'b0,layer_q};idle<=0;active_nk<=nk;active_nv<=nv;active_k0<=k0;active_kb<=kb;
 if(CONTEXT_DESC!=0 && ctx_bad)fault<=1;
 if(REFRESH_ROOTS!=0 && (!image[15][108] || root_invalid))fault<=1;
 for(i=0;i<N;i=i+1)begin
 wait_q[i]<=image[i][15:0]+16'(MUT==1)+(REFRESH_ROOTS!=0 && image[i][91:89]!=0 && image[i][91:89]<7 ? root_wait[image[i][91:89]]-16'd1 : 16'd0);
 if(REFRESH_ROOTS!=0 && image[i][91:89]==7)fault<=1;left_q[i]<=CONTEXT_DESC!=0 && image[i][87:86]!=0 && !image[i][88] ? {1'b0,(image[i][87:86]==1?nk:nv)} : image[i][25:16];
 lz[i]<=CONTEXT_DESC!=0 && image[i][87:86]!=0 && !image[i][88] ? (image[i][87:86]==1 ? nk!=0 : nv!=0) : image[i][25:16]!=0;
 if(CONTEXT_DESC!=0 && (image[i][87:86]==3 || (image[i][88]&&image[i][87:86]==0)))fault<=1;burst_q[i]<=0;
 end
 end
 end else for(i=0;i<N;i=i+1)if(live[i])begin
 if(fire[i])begin
 left_q[i]<=left_q[i]-10'd1;lz[i]<=left_q[i]!=10'd1;
 next_wait=burst_q[i]==image[i][29:26]?{8'b0,image[i][37:30]}:16'd0;
 // Partial order-B K segments can repeat a bank group before tCCDL (3 edges at 1024 ps, 4 at 833 ps).
 // Insert only the statically known missing boundary edges; never wait on ready.
 bank_gap=active_k0[1:0]==0?0:CORE_CLOCK!=0?2'd0-active_k0[1:0]:active_k0[1:0]==1?2:active_k0[1:0]==2?1:0;
 if(MUT!=3 && CONTEXT_DESC!=0 && image[i][87:86]==1 && !image[i][88] && active_kb &&
    left_q[i]=={1'b0,active_nk}-{2'b0,active_k0}+10'd1 && next_wait<bank_gap)next_wait={14'b0,bank_gap};
 wait_q[i]<=(MUT==2)?16'd0:next_wait;
 if(burst_q[i]==image[i][29:26])burst_q[i]<=0;else burst_q[i]<=burst_q[i]+4'd1;
 end else wait_q[i]<=wait_q[i]-16'd1;
 end
 end
endmodule

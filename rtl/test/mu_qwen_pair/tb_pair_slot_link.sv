// Exercise the two independently programmed calendars in one clock domain.
// The register channel includes the two master pin edges in phy_compiled.
`timescale 1ns/1ps
module pair_slot_end #(parameter SIDE=0, parameter [31:0] TXD=0)(
    input wire clk, rst, tx_we, rx_we, start, seg,
    input wire [5:0] addr, input wire [31:0] cfg_data,
    input wire rxv, input wire [582:0] rx,
    output wire txv, output wire [582:0] tx,
    output integer sent, received, output wire [7:0] cause, output wire fault
);
    wire [3:0] slots, events, expected;
    wire [3:0] tk, rk;
    wire [4:0] tb, rb;
    wire [547:0] got;
    wire [2191:0] payload;
    wire [3:0] valid;
    wire abort_ep, end_fault;
    assign fault = abort_ep | end_fault;
    // Stimulus is unique by sender, port, kind, beat and transmit ordinal.
    function automatic [38:0] tag(input bit side, input integer ordinal,
        input integer port_id, input logic [3:0] kind, input logic [4:0] beat);
        return {7'b1010011, side, ordinal[18:0], port_id[2:0], kind, beat};
    endfunction
    for (genvar p=0; p<4; p++) begin : producer
        localparam D=TXD[p*8+:8];
        integer ordinal=0;
        logic [D-1:0] v;
        logic [38:0] tags[0:D-1];
        always @(posedge clk) begin
            v <= rst ? {v,slots[p]} : '0;
            if (slots[p]) begin tags[0] <= tag(SIDE,ordinal,p,tk,tb); ordinal<=ordinal+1; end
            for (int i=1;i<D;i++) if (v[i-1]) tags[i] <= tags[i-1];
        end
        assign valid[p]=v[D-1];
        assign payload[p*548+:548]={2'b01,{14{tags[D-1]}}};
    end
    ot_qwen_d2d_static_end #(.TXD(TXD)) dut (.ck({5{clk}}), .rst_n(rst),
        .cfg_tx_we(tx_we), .cfg_rx_we(rx_we), .cfg_addr(addr),
        .cfg_data(cfg_data), .epoch_begin(1'b0), .epoch(8'h52),
        .cal_start(start), .cal_seg(seg), .tx_slot(slots), .tx_kind(tk), .tx_beat(tb),
        .tx_valid(valid), .tx_payload(payload), .rx_event(events), .rx_slot(expected),
        .rx_kind(rk), .rx_beat(rb), .rx_payload(got), .p_tx_up(1'b1), .p_tx_v(txv),
        .p_tx_flit(tx), .p_rx_v(rxv), .p_rx_flit(rx), .epoch_abort(abort_ep),
        .fault_cause(cause), .end_fault(end_fault), .cal_running());
    integer rx_count[4];
    always @(posedge clk) begin
        if (!rst) begin sent<=0; received<=0; foreach(rx_count[p]) rx_count[p]<=0; end
        else begin
            if (|slots) sent <= sent+1;
            if (|events) begin
                for (int p=0;p<4;p++) if (events[p] && (events !== expected ||
                    got !== {2'b01,{14{tag(!SIDE,rx_count[p],p,rk,rb)}}}))
                    $fatal(1,"payload/port/kind/beat mismatch side=%0d n=%0d",SIDE,received);
                for(int p=0;p<4;p++) if(events[p]) rx_count[p]<=rx_count[p]+1;
                received <= received+1;
            end
        end
    end
endmodule

// The compute side at the master boundary is the production AUTO sequencer
// (same construction as kvs_compute_end). The KV side is the bound ROM tile,
// including its registered boot mux and both runtime segment-base rewrites.
package old_pair;
    `include "old_pair.svh"
endpackage
package new_pair;
    `include "new_pair.svh"
endpackage
module pair_compute_calendar #(parameter integer OLD=0, PERIOD_DELTA=0)(
    input wire clk, rst, epoch,
    output wire [41:0] pins, output wire [5:0] layer, output wire fault
);
    ot_qwen_d2d_cal_seq #(.TX_IMG((OLD ? old_pair::D2D_CAL_C_TX_IMG : new_pair::D2D_CAL_C_TX_IMG)), .RX_IMG((OLD ? old_pair::D2D_CAL_C_RX_IMG : new_pair::D2D_CAL_C_RX_IMG)),
        .TX_SEG1((OLD ? old_pair::D2D_CAL_C_TX_SEG1 : new_pair::D2D_CAL_C_TX_SEG1)), .RX_SEG1((OLD ? old_pair::D2D_CAL_C_RX_SEG1 : new_pair::D2D_CAL_C_RX_SEG1)),
        .TX_SEG2((OLD ? old_pair::D2D_CAL_C_TX_SEG2 : new_pair::D2D_CAL_C_TX_SEG2)), .RX_SEG2((OLD ? old_pair::D2D_CAL_C_RX_SEG2 : new_pair::D2D_CAL_C_RX_SEG2)),
        .ADM(1), .AUTO(1), .START((OLD ? old_pair::D2D_CAL_START : new_pair::D2D_CAL_START)), .ADM_OFS((OLD ? old_pair::D2D_ADM_OFS : new_pair::D2D_ADM_OFS)),
        .ADM_LEN((OLD ? old_pair::D2D_ADM_LEN : new_pair::D2D_ADM_LEN)), .FIRST_OFS((OLD ? old_pair::D2D_FIRST_TOKEN : new_pair::D2D_FIRST_TOKEN)),
        .PERIOD((OLD ? old_pair::D2D_TOKEN_PERIOD : new_pair::D2D_TOKEN_PERIOD)+PERIOD_DELTA)) seq (
        .ck(clk), .rst_n(rst), .reload(1'b0), .halt(1'b0), .tok_go(1'b0), .epoch_go(epoch),
        .cfg_tx_we(pins[41]), .cfg_rx_we(pins[40]), .cfg_addr(pins[39:34]),
        .cfg_data(pins[33:2]), .cal_start(pins[1]), .cal_seg(pins[0]),
        .layer(layer), .fault(fault), .running(), .cal_ready(), .tok_start(), .adm_done());
endmodule

module tb_pair_slot_link;
    parameter [31:0] CTXD=32'h15011213, KTXD=32'h039ea5b0;
    bit clk=0; always #1 clk=!clk;
    bit rst, epc, epk;
    int cycle=0;
    always @(posedge clk) cycle<=cycle+1;
    wire [41:0] cpins[3], kpin;
    wire [5:0] clayer[3], klayer;
    wire [2:0] csf;
    int sel, ep_delay, horizon, expected_c, expected_k;
    for(genvar i=0;i<3;i++) begin : compute
        pair_compute_calendar #(.OLD(i==1),.PERIOD_DELTA(i==2 ? -63 : 0)) seq (
            clk,rst,epc,cpins[i],clayer[i],csf[i]);
    end
    wire [41:0] cpin=cpins[sel];
    bit boot_tx, boot_rx;
    logic [5:0] boot_addr;
    logic [31:0] boot_data;
    logic [63:0] boot[66];
    wire ksf;
    qkd_d2d_cal_seq_pin_bc4 #(.INSTANCE("profile")) kv_calendar(
        .ck(clk), .rst_n(rst), .reload(1'b0), .halt(1'b0), .epoch_go(epk),
        .bcfg_tx_we(boot_tx), .bcfg_rx_we(boot_rx), .bcfg_addr(boot_addr), .bcfg_data(boot_data),
        .cfg_tx_we(kpin[41]), .cfg_rx_we(kpin[40]), .cfg_addr(kpin[39:34]), .cfg_data(kpin[33:2]),
        .cal_start(kpin[1]), .cal_seg(kpin[0]), .layer(klayer), .fault(ksf),
        .cal_ready(), .running(), .adm_done(), .tok_start());
    wire cv,kv,cf,kf;
    wire [7:0] cc,kc;
    wire [582:0] cw,kw;
    logic [583:0] cphy[7],kphy[7];
    always @(posedge clk) begin
        cphy[0]<={cv,cw}; kphy[0]<={kv,kw};
        for(int i=1;i<7;i++) begin cphy[i]<=cphy[i-1]; kphy[i]<=kphy[i-1]; end
    end
    wire [31:0] ct,cr,kt,kr;
    pair_slot_end #(.SIDE(0),.TXD(CTXD)) c(clk,rst,cpin[41],cpin[40],cpin[1],cpin[0],
        cpin[39:34],cpin[33:2],kphy[6][583],kphy[6][582:0],cv,cw,ct,cr,cc,cf);
    pair_slot_end #(.SIDE(1),.TXD(KTXD)) k(clk,rst,kpin[41],kpin[40],kpin[1],kpin[0],
        kpin[39:34],kpin[33:2],cphy[6][583],cphy[6][582:0],kv,kw,kt,kr,kc,kf);
    string target, log_path;
    integer starts_log;
    int cs_count, ks_count, cfirst, kfirst, cprev, kprev, cperiod, kperiod;
    always @(negedge clk) if(rst) begin
        if(cpin[1]) begin
            cs_count++;
            $fdisplay(starts_log,"%0d SCS %0d",cycle,clayer[sel]);
            if(clayer[sel]==0) begin
                if(cfirst==0) cfirst=cycle; else cperiod=cycle-cprev;
                cprev=cycle;
            end
        end
        if(kpin[1]) begin
            ks_count++;
            $fdisplay(starts_log,"%0d KCS %0d",cycle,klayer);
            if(klayer==0) begin
                if(kfirst==0) kfirst=cycle; else kperiod=cycle-kprev;
                kprev=cycle;
            end
        end
        if(ksf || csf[sel]) $fatal(1,"sequencer fault at %0d",cycle);
        if(cf || kf) begin
            $display("LINK_FAULT cycle=%0d compute=%02x kv=%02x c_rx=%0d k_rx=%0d c_first=%0d k_first=%0d c_period=%0d k_period=%0d",cycle,cc,kc,cr,kr,cfirst,kfirst,cperiod,kperiod);
            $finish;
        end else if(cycle==horizon) begin
            if(cs_count!=361 || ks_count!=361 || ct!=kr || kt!=cr || ct!=expected_c || kt!=expected_k ||
               cperiod!=293439 || kperiod!=293439) $fatal(1,"incomplete C %0d/%0d K %0d/%0d starts %0d/%0d",ct,kr,kt,cr,cs_count,ks_count);
            $display("LINK_PASS cycle=%0d c_to_k=%0d k_to_c=%0d c_first=%0d k_first=%0d c_period=%0d k_period=%0d starts=%0d/%0d",cycle,kr,cr,cfirst,kfirst,cperiod,kperiod,cs_count,ks_count);
            $finish;
        end
    end
    initial begin
        if (!$value$plusargs("T11=%s",target) || !$value$plusargs("SEL=%d",sel) ||
            !$value$plusargs("EP_DELAY=%d",ep_delay) || !$value$plusargs("END=%d",horizon) ||
            !$value$plusargs("EC=%d",expected_c) || !$value$plusargs("EK=%d",expected_k)) $fatal;
        if (!$value$plusargs("STARTS=%s",log_path)) $fatal;
        starts_log=$fopen(log_path,"w");
        if (!starts_log) $fatal;
        $readmemh(target,boot);
        repeat(4) @(negedge clk); rst=1;
        repeat(200) @(negedge clk);
        for(int i=0;i<66;i++) begin
            boot_tx=!(i%2); boot_rx=i%2; boot_addr=i/2; boot_data=boot[i][31:0];
            @(negedge clk);
        end
        boot_tx=0; boot_rx=0;
        while(cycle<4000) @(negedge clk);
        epk=1;
        if(ep_delay==0) epc=1;
        @(negedge clk); epk=0;
        if(ep_delay>0) begin
            while(cycle<4000+ep_delay) @(negedge clk);
            epc=1; @(negedge clk);
        end
        epc=0;
    end
endmodule

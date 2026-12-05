"""Apply the same four P-skid wires used by the flattened high-t1 physical row."""
from pathlib import Path
import argparse
def apply(row,engine):
    # These ports separate the register control in g_pskid from both registered
    # data outputs of the physical memory. The original occupancy FSM is intact.
    port='    output wire                   p_ready,'
    assert engine.count(port)==1
    engine=engine.replace(port,port+'''
    input wire [1023:0] aj_slot0, aj_slot1,
    output wire aj_capture_wp, aj_capture_push,''')
    a=engine.index('        always @(posedge clk) begin\n            if (push && !wp) sk0 <= p_w;')
    b=engine.index('    end else begin : g_pdirect',a)
    engine=engine[:a]+'''        assign sk0 = aj_slot0;
        assign sk1 = aj_slot1;
        assign aj_capture_push = push;
        assign aj_capture_wp = wp;
'''+engine[b:]
    port='        .p_v(ep_v), .p_w(ep_w), .p_ready(ep_ready),'
    assert row.count(port)==1
    row=row.replace(port,port+'''
        .aj_slot0(aj_slot0), .aj_slot1(aj_slot1),
        .aj_capture_push(aj_capture_push), .aj_capture_wp(aj_capture_wp),''')
    a=row.index('    // ------------------------------------------------------------------ engine (unchanged')
    row=row[:a]+'''    wire [1023:0] aj_slot0, aj_slot1;
    wire aj_capture_push, aj_capture_wp;
    ot_t7_pmem_slots u_pmem_slots(.clk(clk), .pr(pr[8:0]), .wa(pw[8:0]),
        .pstep(pstep), .owner(pvown), .push(aj_capture_push), .wp(aj_capture_wp),
        .wd(q_d), .wm({512{pay_mine && f_type==4'd5}}), .slot0(aj_slot0), .slot1(aj_slot1));
'''+row[a:]
    return row,engine


def add_addresses(row, canonical):
    marker='    wire        ik_pay ='
    assert row.count(marker)==1
    start=canonical.index('    wire [89:0] ik_addresses;')
    decl=canonical[start:canonical.index(marker,start)]
    old=["ik_base + 30'({ik_c, 1'b0})","ik_base + 30'({ik_c, 1'b1})","ik_base + 30'd32 + 30'(ik_c[3])"]
    for index,expr in enumerate(old):
        pattern='wr_req('+expr+','
        assert row.count(pattern)==1
        row=row.replace(pattern,f'wr_req(ik_addresses[{index*30} +: 30],')
    row=row.replace(marker,decl+marker)
    begin=canonical.index('// IK_ROW addresses are consumed')
    end=canonical.index('endmodule',begin)+len('endmodule')
    at=row.index('module dsdv_svc_pv_delivery ')
    return row[:at]+canonical[begin:end]+'\n\n'+row[at:]


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('row',type=Path)
    parser.add_argument('canonical_row',type=Path)
    parser.add_argument('engine',type=Path)
    parser.add_argument('output_engine',type=Path)
    parser.add_argument('--mirror',action='store_true')
    parser.add_argument('--grouped',action='store_true')
    args=parser.parse_args()
    row=args.row.read_text()
    if args.grouped: row=add_addresses(row,args.canonical_row.read_text())
    engine=args.engine.read_text()
    if args.mirror: row,engine=apply(row,engine)
    args.row.write_text(row)
    args.output_engine.write_text(engine)

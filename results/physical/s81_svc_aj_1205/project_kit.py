"""Project the P.V queue and optional delivery transport onto the pinned high t1 kit."""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RTL = HERE.parents[2] / 'rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv'
ROW = 'svc_hi_dsdv_svc_rs__t1'


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def project(bound, stations, return_pipe=False):
    baseline = json.loads((HERE / 'baseline.json').read_text())['sha256']
    assert digest(bound) == baseline[f's81p_{ROW}_bound.sv']
    assert digest(stations) == 'e19261dc6e09834f57c0de3e0ab60dcdd6a8394a00cec6d743aab94bdac7e378'
    all_sites = json.loads((HERE / 'all_macro_stations.json').read_text())
    sites = all_sites['station_plan']['stage_centers_um']
    n = len(sites)
    assert n == 6 and all_sites['macro_rectangles'] == 98
    line, = [s for s in bound.splitlines() if 'g_u_rsv_u_att_u_a_pvq (' in s]
    ports = dict(re.findall(r'\.(\w+)\(([^()]+)\)', line))
    count = 'w_u_rsv_u_att_u_a_driver_pvw_Q[3:0]'
    read = 'w_u_rsv_u_att_u_a_driver_pvr_Q[3:0]'
    valid = 'w_u_rsv_u_att_u_a_u_eng_src_fb50fee9ddd551771618_Q[0]'
    instance = f"""    dsdv_svc_pvq_pipe #(.WIDTH(1064), .DEPTH(8), .STAGES({n})) u_pvq_pipe (
        .clk(clk), .rst_n(w_u_rsv_u_att_u_a_u_rn_a_q[0]), .valid({valid}),
        .write_count({count}), .data({ports['WR_DATA']}),
        .read_addr({ports['RD_ADDR']}), .committed(aj_committed), .word_out({ports['RD_DATA']})
    );"""
    declaration = '    wire [3:0] w_u_rsv_u_att_u_a_driver_pvw_Q;'
    assert bound.count(declaration) == 1 and bound.count(count + ' == ' + read) == 1
    bound = bound.replace(declaration, declaration + '\n    wire [3:0] aj_committed;')
    bound = bound.replace(count + ' == ' + read, 'aj_committed == ' + read)
    source = RTL.read_text()
    module = source[source.index('module dsdv_svc_pvq_pipe '):]
    bound = bound.replace(line, instance) + '\n' + module
    hooks = []
    for i, (x, y) in enumerate(sites):
        hooks.extend(['set aj_prev $is_n', f'is_place {{*u_pvq_pipe*g_station?{i}?*}} {x} {y} AJ_PVQ_{i}',
                      f'if {{$is_n == $aj_prev}} {{error "missing P.V transport stage {i}"}}'])
        hooks.extend(['set aj_prev $is_n', f'is_place {{*u_pvq_pipe.enable?{i + 1}?*}} {x} {y} AJ_PVQ_ENABLE_{i}',
                          f'if {{$is_n - $aj_prev != 8}} {{error "incomplete P.V write enable stage {i}"}}'])
    if return_pipe:
        centers = all_sites['return_plan']['stage_centers_um']
        assert len(centers) == 7
        inputs = {'data': 'w_u_rsv_u_att_u_a_814_Y[512:0]',
                  'valid': 'w_u_rsv_u_att_u_a_driver_pv_ov_Q[0]',
                  'done': 'w_u_rsv_u_att_u_a_driver_done_Q[0]'}
        ports = []
        for port, sig in inputs.items():
            marker = f' <= {sig};  // structural_full/f7542577bb0b_dsdv_svc_att_cut'
            assert bound.count(marker) == 1
            bound = bound.replace(marker, marker.replace(sig, 'aj_pv_' + port))
            ports.extend([f'.{port}_i({sig})', f'.{port}_o(aj_pv_{port})'])
        boundary = "    wire [3:0] aj_committed;"
        assert bound.count(boundary) == 1
        bound = bound.replace(boundary, boundary + """
    wire [512:0] aj_pv_data;
    wire aj_pv_valid, aj_pv_done;
    dsdv_svc_pv_delivery #(.STAGES(7)) u_pv_delivery (
        .clk(clk), .rst_n(w_u_rsv_u_att_u_a_u_rn_a_q[0]), """ + ', '.join(ports) + ');')
        start = source.index('module dsdv_svc_pv_delivery ')
        bound += '\n' + source[start:source.index('endmodule', start) + len('endmodule')] + '\n'
        for i, (x, y) in enumerate(centers):
            # Mapped names on the pinned t1 netlist. Unused H8 payload lanes fold to constants.
            data = f'data?{i+1}?*' if i < 6 else 'data_o?*'
            hooks.extend(['set aj_prev $is_n', f'is_place {{*u_pv_delivery.{data}}} {x} {y} AJ_RETURN_{i}',
                          f'is_place {{*u_pv_delivery.control?{i+1}?*}} {x} {y} AJ_RETURN_CONTROL_{i}',
                          f'if {{$is_n - $aj_prev != 259}} {{error "incomplete P.V return stage {i}"}}'])
    stations = stations.replace('close $is_fh', '\n'.join(hooks) + '\nclose $is_fh')
    return bound, stations


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline_kit', type=Path)
    parser.add_argument('output_overlay', type=Path)
    parser.add_argument('--return-pipe', action='store_true')
    args = parser.parse_args()
    rtl_path = Path('rtl') / f's81p_{ROW}_bound.sv'
    stations_path = Path('istations.tcl')
    paths = [rtl_path, stations_path]
    overlay = project(*[(args.baseline_kit / path).read_text() for path in paths], return_pipe=args.return_pipe)
    args.output_overlay.mkdir(exist_ok=False)
    (args.output_overlay / 'rtl').mkdir()
    for path, result in zip(paths, overlay):
        (args.output_overlay / path).write_text(result)
        print(digest(result), path)

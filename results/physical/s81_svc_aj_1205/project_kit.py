"""Project the six-stage P.V transport onto private copies of two pinned high t1 kit files."""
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


def project(bound, stations):
    baseline = json.loads((HERE / 'baseline.json').read_text())['sha256']
    assert digest(bound) == baseline[f's81p_{ROW}_bound.sv']
    assert digest(stations) == 'e19261dc6e09834f57c0de3e0ab60dcdd6a8394a00cec6d743aab94bdac7e378'
    plan = json.loads((HERE / 'station_plan.json').read_text())
    n = plan['write_transport_cycles']
    assert len(plan['stage_centers_um']) == n == 6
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
    bound = bound.replace(declaration, declaration + '\n    wire [3:0] aj_committed;')
    bound = bound.replace(count + ' == ' + read, 'aj_committed == ' + read)
    source = RTL.read_text()
    module = source[source.index('module dsdv_svc_pvq_pipe '):]
    bound = bound.replace(line, instance) + '\n' + module
    hooks = []
    for i, (x, y) in enumerate(plan['stage_centers_um']):
        hooks.extend(['set aj_prev $is_n', f'is_place {{*u_pvq_pipe*g_station?{i}?*}} {x} {y} AJ_PVQ_{i}',
                      f'if {{$is_n == $aj_prev}} {{error "missing P.V transport stage {i}"}}'])
    stations = stations.replace('close $is_fh', '\n'.join(hooks) + '\nclose $is_fh')
    return bound, stations


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline_kit', type=Path)
    parser.add_argument('output_overlay', type=Path)
    args = parser.parse_args()
    rtl_path = Path('rtl') / f's81p_{ROW}_bound.sv'
    stations_path = Path('istations.tcl')
    paths = [rtl_path, stations_path]
    overlay = project(*[(args.baseline_kit / path).read_text() for path in paths])
    args.output_overlay.mkdir(exist_ok=False)
    (args.output_overlay / 'rtl').mkdir()
    for path, result in zip(paths, overlay):
        (args.output_overlay / path).write_text(result)
        print(digest(result), path)

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drc_classify as C  # noqa: E402

LEF = """MACRO blk
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE 100.0 BY 50.0 ;
  PIN ft_a[0]
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 99.8 10.0 100.0 10.024 ;
    END
  END ft_a[0]
  PIN ft_b[0]
    DIRECTION OUTPUT ;
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 0.0 10.0 0.2 10.024 ;
    END
  END ft_b[0]
  OBS
    LAYER M1 ;
{obs}
  END
END blk
"""


def viol(t, srcs, box, layer):
    return (f'violation type: {t}\n\tsrcs: {srcs}\n\tbbox = ({box[0]:.4f}, {box[1]:.4f}) - '
            f'({box[2]:.4f}, {box[3]:.4f}) on Layer {layer}\n')


def make_run(tmp, report='drt_drc.rpt-5.rpt', log=''):
    run = tmp / 'run'
    (run / 'ck').mkdir(parents=True)
    ab = run / 'kit' / 'abstracts'
    ab.mkdir(parents=True)
    (ab / 'blk.lef.precut').write_text(LEF.format(obs='      RECT 0 0 100 50 ;'))
    # a hole x 40..44, y 20..21 on M1 (the only OBS layer here)
    (ab / 'blk.lef').write_text(LEF.format(obs='      RECT 0 0 40 50 ;\n      RECT 44 0 100 50 ;\n'
                                               '      RECT 40 0 44 20 ;\n      RECT 40 21 44 50 ;'))
    (run / 'ck' / 'combo.v').write_text('module die_combo (a);\n  blk u0 (.x(a));\n  blk u1 (.x(a));\n'
                                        '  BUFx24_ASAP7_75t_R ck_b0 (.A(root), .Y(ck_n0));\nendmodule\n')
    # u1 abuts u0 on the east face, mirrored: u0.ft_a (x 199.8..200) touches u1.ft_a (200..200.2)
    (run / 'ck' / 'combo.tcl').write_text(
        'initialize_floorplan -die_area {0 0 1000 1000} -core_area {0 0 1000 1000}\not_place u0 100 100 R0\n'
        'ot_place u1 200 100 MY\nplace_inst -name ck_b0 -location {141.000 120.270} -status PLACED\n')
    (run / 'drt.tcl').write_text('detailed_route -drc_report_iter_step 5\n')
    (run / 'drt.log').write_text(log)
    if report:
        (run / report).write_text(
            viol('Metal Spacing', 'net:ft_u0__s[0] net:ft_u1__s[0]', (199.99, 110.0, 200.01, 110.02), 'M5')
            + viol('Short', 'net:ck_n0 inst:u0', (141.5, 120.3, 141.6, 120.4), 'V1')
            + viol('Short', 'net:sig obstruction:', (500, 500, 500.1, 500.1), 'M8')
            + viol('Metal Spacing', 'net:s1 net:s2', (150, 140, 150.1, 140.1), 'M8')
            + viol('Metal Spacing', 'net:s1 net:s2', (141.5, 120.3, 141.6, 120.4), 'M8'))   # over the hole, above M7
    return run


def test_classify_flags(tmp_path):
    run = make_run(tmp_path)
    h = C.run_classify(C.parser().parse_args(['--run', str(run)]))
    assert h['total'] == 5 and h['report_iteration'] == 5 and h['partial']
    rows = [ln.split('\t') for ln in (run / 'drc_class' / 'drc_class.tsv').read_text().splitlines()]
    r = [dict(zip(rows[0], v)) for v in rows[1:]]
    assert (r[0]['source'], r[0]['loc'], r[0]['abut_pin'], r[0]['abut_ft']) == ('net-net', 'face', '1', '1')
    assert (r[1]['source'], r[1]['clock_net'], r[1]['clock_cell'], r[1]['loc'], r[1]['cutout'], r[1]['block']) == \
        ('net-instOBS', '1', '1', 'inside', '1', 'blk')
    assert (r[2]['source'], r[2]['loc'], r[2]['cutout'], r[2]['clock_cell']) == ('net-dieOBS', 'channel', '0', '0')
    assert (r[3]['source'], r[3]['loc'], r[3]['cutout'], r[3]['abut_pin']) == ('net-net', 'inside', '0', '0')
    assert (r[4]['cutout'], r[4]['clock_cell']) == ('0', '1')
    assert h['flags']['any_of_clock_cutout_abut'] == 3
    j = json.loads((run / 'drc_class' / 'drc_class.json').read_text())
    assert sum(c['count'] for c in j['classes']) == 5 and j['classes'][0]['top_locations']


def test_trace_and_no_report(tmp_path):
    log = ('[INFO DRT-0195] Start 0th optimization iteration.\n    Completing 50% with 7 violations.\n'
           '[INFO DRT-0199]   Number of violations = 90.\n[INFO DRT-0195] Start 1st optimization iteration.\n'
           '    Completing 30% with 80 violations.\n')
    run = make_run(tmp_path, report=None, log=log)
    h = C.run_classify(C.parser().parse_args(['--run', str(run)]))
    assert h['total'] is None and 'every 5 iterations' in h['note']
    assert h['iterations'][0]['violations'] == 90
    assert h['iterations'][1] == dict(iter=1, kind='optimization', violations=None, percent=30, partial_violations=80)


def test_final_report_preferred_when_done(tmp_path):
    run = make_run(tmp_path, log='OT_TIME step=drt s=1.0\nOT_FLOW_DONE\n')
    (run / 'drt_drc.rpt').write_text('')
    h = C.run_classify(C.parser().parse_args(['--run', str(run)]))
    assert h['total'] == 0 and not h['partial'] and h['flow_done']


def test_orientation_round_trip():
    for o in ('R0', 'MY', 'MX', 'R180', 'R90', 'R270', 'MXR90', 'MYR90'):
        assert C.to_local(o, 10, 4, *C.to_die(o, 10, 4, 2, 1)) == (2, 1)

"""KV-PERIOD 12-03: xdie_period_check rules on synthetic fixtures (one passing image, one mutant per rule)."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import xdie_period_check as X

T, F = 1000, 5
START = [0] + [100 + 20 * i for i in range(35)]


def image(period=T, first=300, **kw):
    s = sum(v << (20 * i) for i, v in enumerate(START))
    d = dict(D2D_CAL_C_TX_IMG=0x1234, D2D_CAL_C_RX_IMG=0x5678, D2D_CAL_K_TX_IMG=0x9abc, D2D_CAL_K_RX_IMG=0xdef0,
             D2D_CAL_C_TX_SEG1=4, D2D_CAL_C_TX_SEG2=11, D2D_CAL_C_RX_SEG1=2, D2D_CAL_C_RX_SEG2=10,
             D2D_CAL_K_TX_SEG1=2, D2D_CAL_K_TX_SEG2=10, D2D_CAL_K_RX_SEG1=4, D2D_CAL_K_RX_SEG2=11,
             D2D_CAL_START=s, D2D_ADM_OFS=72, D2D_ADM_LEN=200, D2D_FIRST_TOKEN=first, D2D_TOKEN_PERIOD=period,
             D2D_TXDP_C=0x15011213, D2D_TXDP_K=0x039ba2ae)
    d.update(kw)
    return d


def fixture():
    img = image()
    return dict(price=dict(frame=dict(F=F, H=F * T, T_latency_user=T, token_starts={'0': [k * T for k in range(F)], '1': [7]})),
                receipt=dict(H=F * T, T=T), face_starts=[dict(cycle=50, stage=1)] + [dict(cycle=START[s - 1], stage=s) for s in range(2, 37)],
                pair_cal=dict(program=dict(token_period=T)), rec_img=img, c_img=copy.deepcopy(img),
                profiles=[('p', dict(PERIOD=T, FIRST_OFS=300, ADM_OFS=72, ADM_LEN=200, TX_SEG1=2, RX_SEG1=4, TX_SEG2=10, RX_SEG2=11,
                                     START=list(START)))])


def rules(fx):
    return sorted({b.split()[0] for b in X.check(**fx)[0]})


def test_consistent_fixture_passes():
    bad, facts = X.check(**fixture())
    assert bad == [] and facts['T'] == T and facts['compute_image_period'] == T


def test_r1_frame_not_f_times_t():
    fx = fixture(); fx['price']['frame']['H'] += 1
    assert 'R1' in rules(fx)
    fx = fixture(); fx['price']['frame']['token_starts']['0'][2] += 63
    assert rules(fx) == ['R1']


def test_r2_compute_command_calendar_period():
    fx = fixture(); fx['receipt']['T'] = T - 63
    assert rules(fx) == ['R2']


def test_r3_link_calendar_period():
    fx = fixture(); fx['pair_cal']['program']['token_period'] = T - 63
    assert rules(fx) == ['R3']


def test_r4_r5_record_image_period_alone():
    fx = fixture(); fx['rec_img']['D2D_TOKEN_PERIOD'] = T - 63
    assert rules(fx) == ['R4', 'R5', 'R6']          # the record image is the reference of both ends


def test_r5_compute_end_differs():
    for k, v in (('D2D_TOKEN_PERIOD', T - 63), ('D2D_FIRST_TOKEN', 323), ('D2D_ADM_LEN', 223), ('D2D_CAL_C_RX_IMG', 1),
                 ('D2D_CAL_K_TX_IMG', 1), ('D2D_TXDP_C', 0x0a010308), ('D2D_CAL_START', 5)):
        fx = fixture(); fx['c_img'][k] = v
        bad = X.check(**fx)[0]
        assert [b.split()[0] for b in bad] == ['R5'] and k in bad[0], (k, bad)


def test_r6_kv_profile_differs():
    for k, v in (('PERIOD', T - 63), ('FIRST_OFS', 276), ('ADM_LEN', 100), ('TX_SEG1', 3)):
        fx = fixture(); fx['profiles'][0][1][k] = v
        assert rules(fx) == ['R6'], k
    fx = fixture(); fx['profiles'][0][1]['START'][5] += 1
    assert rules(fx) == ['R6']


def test_r7_face_starts():
    fx = fixture(); fx['face_starts'][4]['cycle'] += 1
    assert rules(fx) == ['R7']
    fx = fixture(); fx['face_starts'][0]['cycle'] = T
    assert rules(fx) == ['R7']


def test_missing_inputs_fail_closed():
    fx = fixture(); fx['profiles'] = []
    assert rules(fx) == ['R0']
    fx = fixture(); fx['c_img'] = None
    assert rules(fx) == ['R0']


def test_parse_image_text():
    txt = ("localparam [32*32-1:0] D2D_CAL_C_TX_IMG = 1024'h00ff;\nlocalparam [31:0] D2D_CAL_C_TX_SEG1 = 32'h00000004;\n"
           "localparam [20*36-1:0] D2D_CAL_START = 720'h%x;\nlocalparam integer D2D_CAL_OFS = -8;  // c\n"
           "localparam integer D2D_TOKEN_PERIOD = 293439;  // x\n" % sum(v << (20 * i) for i, v in enumerate(START)))
    img = X.parse_image(txt)
    assert img['D2D_CAL_C_TX_IMG'] == 0xff and img['D2D_CAL_C_TX_SEG1'] == 4 and img['D2D_TOKEN_PERIOD'] == 293439
    assert img['D2D_CAL_OFS'] == -8 and X.starts_of(img) == START

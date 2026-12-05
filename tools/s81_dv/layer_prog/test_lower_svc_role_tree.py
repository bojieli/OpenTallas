"""A bound H16 role tree drives both the issued GO fields and the SO reservations."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lower_svc as svc
from test_lower_svc_h8 import run, synth


def test_bound_transport_retimes_issued_frames_and_entry_visibility():
    job = synth(16)
    baseline = run(job)
    slices = {
        str(sid): dict(tile=h, depth=d, half=half, t_dn=5*d, t_up=5*d, t_status=5*d)
        for sid, (h, d, half) in svc.so_depth().items()
    }
    job.role_tree = dict(
        slices=slices,
        compiler=dict(excess=dict(p_frame=0, pv_pin=0, score_tap=0),
                      sot_w_lat_extra_by_head={str(h): 0 for h in range(16)}),
    )
    uniform = run(job)
    assert uniform['words'] == baseline['words']
    assert uniform['sot'] == baseline['sot']

    job.role_tree['compiler']['excess'].update(score_tap=77, p_frame=63, pv_pin=56)
    job.role_tree['compiler']['sot_w_lat_extra_by_head']['4'] = 6
    slices['11'].update(t_dn=3, t_up=7, t_status=8)
    actual = run(job)
    assert actual['go'] == baseline['go']
    assert actual['frame_words']['GO'] != baseline['frame_words']['GO']
    go_word = actual['frame_words']['GO'][0][1]
    assert (go_word >> 32) & 0xffff == baseline['pvs'] + 77
    assert go_word & 0xffff == baseline['po'] + 140
    assert actual['po'] == baseline['po'] + 140
    assert actual['pv_first'] == baseline['pv_first'] + 196
    assert actual['at']['SMJ_SO'] == baseline['at']['SMJ_SO'] + 196
    head = actual['sot']['heads'][4]
    assert head['first'] == baseline['sot']['heads'][4]['first'] + 202
    assert actual['sot']['arrival'][4][0] == actual['sot']['install_edge'] + head['read'] + 3 + svc.GW_ARR + 7
    assert actual['sot']['words'] != baseline['sot']['words']

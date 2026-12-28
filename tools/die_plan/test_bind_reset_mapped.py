"""A plan core named by the partition's canonical instance, under a string map entry and under a split
partition's [partition, local name] entry (S81 svc_hi softmax resets, 2026-12-26)."""
from types import SimpleNamespace
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind

SML = 'ot_s81_su_sml_fold2'
INST = 'u_rsv.u_sms.u_smh.g_l[1].u_sml'
DIS = {'wrap_c', 'sms', 'smh'}
DISSOLVED = {'u_rsv_01.u': 'wrap_c', 'u_rsv_01.u.u_sms': 'sms', 'u_rsv_01.u.u_sms.u_smh': 'smh'}


def cells(slice_='u_rsv_01', mid='u.'):
    return [SimpleNamespace(path=f'{slice_}.{mid}u_sms.u_smh.g_l[{k}].u_sml', module=SML, ports={'rst_in': [1]})
            for k in range(8)]


def run(parts, p, c=None, dissolved=DISSOLVED):
    return bind.core_reset_mapped_candidates(c or cells(), dissolved, range(8), parts, p, DIS, INST, 'rst_in', {SML})


def test_split_partition_list_entry():
    assert run({'u_rsv_01': ['svc_1_rs', 'u_rsv']}, 'svc_1_rs') == [1]


def test_string_entry():
    assert run({'u_rsv_01': 'svc_1_rs'}, 'svc_1_rs') == [1]


def test_wrapper_the_manifest_keeps_is_not_crossed():
    assert run({'u_rsv_01': ['svc_1_rs', 'u_rsv']}, 'svc_1_rs', dissolved={'u_rsv_01.u': 'kept'}) == []


def test_other_partition_and_other_slice_never_match():
    parts = {'u_rsv_01': ['svc_1_rs', 'u_rsv'], 'u_rsv_03': ['svc_3', 'u_rsv']}
    assert run(parts, 'svc_3') == []
    assert run(parts, 'svc_1') == []


def test_exact_path_without_wrapper():
    assert run({'u_rsv_01': ['svc_1_rs', 'u_rsv']}, 'svc_1_rs', c=cells(mid=''), dissolved={}) == [1]

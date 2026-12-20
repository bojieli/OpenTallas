"""COUNT-AUDIT-P0 12-17: the plan the counter counts must carry every pins table it names, in git.

PR #88 committed plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json.gz.  The counter then resolved the S81 plan from main
instead of a host copy, and 10 of its pins files (inputs/core_pins/prov1119_*.json) were NOT in git.  Four of them belong to
the cores of ot_hdc_v41x_attn_tr_x (60.48 x 259.2), whose design id is module#outline/<pins sha>; unreadable, the id became
file-<hash of the NAME>, the signed records no longer matched, and S81 fell 412 -> 407 signed / 816 -> 812 routed with no
ledger row.  These tests fail on any such gap and on the silent fallback itself.
"""
import gzip
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT))
os.environ.setdefault('OT_COUNT_NO_WAVE', '1')
import release_tree_plan as R  # noqa: E402

S81_SRC = 'physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json.gz'
HDC_OLD_IDS = ['ot_hdc_v41x_attn_tr_x#60.48x259.2/' + h
               for h in ('68272e2badc5bb26', '8ef509b60c09476d', 'b90986717a7052f0', 'd823c1b1a6d103cd')]


def _plan():
    f = ROOT / S81_SRC
    assert f.is_file(), 'the committed S81 plan artefact is missing: %s' % f
    return json.loads(gzip.decompress(f.read_bytes()))


def _plan_dir():
    pdir, _ = R.pick_plan_dir(ROOT, S81_SRC, 's81', ())
    return ROOT / 'physical' / 'die_plan' / pdir


def _named_pins(P):
    return sorted({h['pins_file'] for t in (P.get('partition_types') or {}).values() for h in (t.get('hard_cores') or [])
                   if h.get('pins_file') and h.get('module') and not R.is_mem_macro(h)})


def test_every_pins_file_the_committed_s81_plan_names_is_in_the_tree():
    P, d = _plan(), _plan_dir()
    named = _named_pins(P)
    assert len(named) >= 72, 'examined %d pins files: the plan must still name its hard-core tables' % len(named)
    missing = [f for f in named if not (d / f).is_file() and not (d / 'cores' / Path(f).name).is_file()]
    assert missing == [], '%d of %d pins files named by %s are not in git: %s' % (len(missing), len(named), S81_SRC, missing)


def test_the_four_hdc_cores_keep_the_ids_their_signed_records_carry():
    D, _ = R.plan_designs(_plan(), _plan_dir())
    assert len(D) == 72
    assert [k for k in D if 'file-' in k] == []
    for did in HDC_OLD_IDS:
        assert did in D, did
        assert D[did]['instances'] >= 1 and not D[did]['pins_sha'].startswith('file:')


# ---- the silent fallback itself

def _plan_two_designs():
    def core(pf, x):
        return dict(module='m', pins_file=pf, outline_um=[60.48, 259.2], origin_um=[x, 0.0])
    return dict(partition_types={'t': dict(hard_cores=[core('a.json', 0), core('b.json', 100)])}, partitions=[dict(type='t')])


def _doc(n):
    return dict(pins=[dict(name='p%d' % i, layer='M4', rect_um=[0, 0, 1, 1]) for i in range(n)])


def test_a_design_id_that_depends_on_an_unreadable_pins_file_fails_loudly():
    files = {'a.json': _doc(3)}                       # b.json unreadable -> would become m#60.48x259.2/file-<hash of its NAME>

    def rd(f):
        return files[f]
    with pytest.raises(R.UnreadablePinsError) as e:
        R.plan_designs(_plan_two_designs(), '/nonexistent', read=rd, strict=True)
    assert 'b.json' in str(e.value) and 'file-' in str(e.value)


def test_the_loud_failure_is_only_for_committed_por_artefacts():
    """HBM's pins tables are gone from every host by design; its file-<name> ids stay (test_release_tree_designs pins them)"""
    def rd(f):
        raise OSError(f)
    D, _ = R.plan_designs(_plan_two_designs(), '/nonexistent', read=rd)            # default: not strict
    assert len(D) == 1 or all('file-' in k for k in D)
    for ok in ('physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json.gz',
               'physical/die_plan/qwen_kvsys/plan_row_REFLOOR-KV_launch_5974a7f6a577.json.gz'):
        assert R.COMMITTED_POR_RE.search(ok), ok
    assert not R.COMMITTED_POR_RE.search('physical/die_plan/hbm/plan_of_record/d44v/die_plan.json.gz')


def test_refresh_passes_strict_for_committed_artefacts():
    import inspect
    assert 'strict=bool(COMMITTED_POR_RE.search(src))' in inspect.getsource(R.refresh)


def test_two_readable_designs_of_one_module_still_resolve():
    files = {'a.json': _doc(3), 'b.json': _doc(4)}
    D, _ = R.plan_designs(_plan_two_designs(), '/nonexistent', read=lambda f: files[f])
    assert len(D) == 2 and not [k for k in D if "file-" in k]


def test_an_unreadable_single_design_module_keeps_its_module_id():
    """the id is the module name, so an unreadable table cannot rename it (existing behaviour, deliberately kept)"""
    P = dict(partition_types={'t': dict(hard_cores=[dict(module='m', pins_file='a.json', outline_um=[1.0, 1.0])])},
             partitions=[dict(type='t')])

    def rd(f):
        raise OSError(f)
    D, _ = R.plan_designs(P, '/nonexistent', read=rd)
    assert list(D) == ['m']

"""t2 A|B seam dates of the SUKV jobs (FABLE gate (a)): table, programme selection, receipt and binding refusals."""
import copy
import sys
from pathlib import Path

import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import kv_bank_contract as KC
from layer_prog import kv_program_builder as B
from layer_prog import kv_seam_image as IMG
from layer_prog import lower_kv as K


def test_uncut_dates_unchanged():
    t = KC.kv_timing()
    assert t['done'] == dict(KV=1130, GK=1025, CN=1218, IK=1058, CP=390)
    assert t['first_native_write'] == dict(KV=1030, CN=1030, IK=1030, CP=139)
    assert t['last_read_completion_bound'] == dict(KV=80, CN=80, IK=80, GK=72, CP=378)
    assert (t['native_write_commit_after_done'], t['native_read_ready_after_done']) == (1, 2)


def test_seam_2_2_dates():
    t = KC.kv_timing(2, 2)
    assert t['done'] == dict(KV=1134, GK=1029, CN=1222, IK=1062, CP=398)
    assert t['first_native_write'] == dict(KV=1034, CN=1034, IK=1034, CP=147)
    assert t['last_read_completion_bound'] == dict(KV=84, CN=84, IK=84, GK=76, CP=382)
    s = KC.kv_timing(2, 2, 1)
    assert s['done'] == dict(KV=1134, GK=1029, CN=1222, IK=1062, CP=399)


def test_unmeasured_seam_refused():
    for seam in ((1, 2), (2, 1), (4, 4)):
        with pytest.raises(ValueError):
            KC.kv_timing(*seam)


def test_t2_relayed_dates():
    t, b = KC.t2_relayed_timing(), KC.kv_timing()
    # the drain-age jobs move together; writes keep their distance to done
    assert {k: t['done'][k] - b['done'][k] for k in ('KV', 'CN', 'IK')} == dict(KV=23, CN=23, IK=23) and t['done']['GK'] - b['done']['GK'] == 16
    assert all(t['done'][k] - t['first_native_write'][k] == b['done'][k] - b['first_native_write'][k] for k in ('KV', 'CN', 'IK'))
    t['done']['KV'] = 0
    assert KC.t2_relayed_timing()['done']['KV'] == 1153


def test_t2_relayed_vp_sr_moves(monkeypatch):
    """The registered leaf-store pins move the relayed leaf by the same edges as the uncut one, commit and read-ready included."""
    monkeypatch.setattr(KC, 'T2_RELAYED_VP_SR', (0, 1))
    t, u = [KC.t2_relayed_timing(sr) for sr in (0, 1)], [KC.kv_timing(vp_sr=sr) for sr in (0, 1)]
    for k in ('done', 'first_native_write', 'last_read_completion_bound'):
        assert {j: t[1][k][j] - t[0][k][j] for j in t[0][k]} == {j: u[1][k][j] - u[0][k][j] for j in u[0][k]}, k
    assert [(x['native_write_commit_after_done'], x['native_read_ready_after_done']) for x in t] == [(1, 2), (2, 3)]
    assert KC.T2_RELAYED['done']['CP'] == 436


@pytest.fixture
def chains(tmp_path, monkeypatch):
    monkeypatch.setattr(B, 'derive_profile', B.derive_profile)
    monkeypatch.setattr(K, '_dvc', K._dvc)
    out = {}
    for name, sr in (('sr0', 0), ('sr1', 1)):
        IMG.emit((2, 2), sr, tmp_path / name)
        out[name] = {p.name: (p / 'image.txt').read_text() for p in (tmp_path / name).iterdir()}
    import json
    out['program'] = json.loads((tmp_path / 'sr0/new/program.json').read_text())
    return out


SCHED = dict(ops=[dict(id=f'L14.{n}', op=n, start=10 * i) for i, n in enumerate(IMG.NAMES.values())])


def test_compiled_programme_moves(chains):
    prog = chains['program']
    assert prog['kv_seam'] == {'in': 2, 'out': 2, 'vp_sr': 0}
    K.validate(prog, SCHED)
    for images in (chains['sr0'], chains['sr1']):
        assert all(images[v] != images['new'] for v in images if v != 'new')


@pytest.mark.parametrize('kind', ['KV', 'GK', 'CN', 'IK', 'CP'])
def test_old_date_refused_on_seam_programme(chains, kind):
    bad = copy.deepcopy(chains['program'])
    for j in bad['jobs']:
        if j['kind'] == kind:
            j['done_age'] = KC.ADAPTER_DONE[kind]
    with pytest.raises(ValueError):
        K.validate(bad, SCHED)


def test_seam_must_match_binding(chains):
    bad = copy.deepcopy(chains['program'])
    bad['source_binding']['parameters']['KV_SEAM_OUT'] = 0
    with pytest.raises(ValueError):
        K.validate(bad, SCHED)
    bad = copy.deepcopy(chains['program'])
    del bad['kv_seam']
    with pytest.raises(ValueError):
        K.validate(bad, SCHED)


def seam_receipt(cp=399):
    lines = [f'SUKV_JOB {n} kind={k} finish_edges={e} reads=1' for n, k, e in
             (('KV', 1, 1135), ('GK0', 7, 1030), ('CN', 12, 1223), ('IK', 13, 1063), ('CP', 14, cp))]
    return dict(results=dict(L14=dict(lines=lines)), params=params(4))


def params(vlat):
    p = {('D:' if k.startswith('OT_') else '') + k: str(v) for k, v in B.T2B_V5D.items()}
    return dict(p, VLAT=vlat, HARD_RQ=2, SEAM_IN='2', SEAM_OUT='2')


T2_KV = dict(KV_XD="48'h000321007770", KV_KST="64'h988A75578666A889", KV_XST="64'hEEEECCCC55453333", KV_XMRG=1, KV_YBASE=1,
             KV_CPQ=3, KV_SEAM="32'hB2123B88")


def test_seam_word_reading():
    assert [KC.seam_word(v) for v in (None, 0, '0', "32'h0", "32'hB2123B88", "'hb212_3b88", 0xB2123B88)] == [0, 0, 0, 0] + [0xB2123B88] * 3
    for v in (True, -1, 2**32, "32'hB2123B88F", "32'bx", '', 1.0):
        with pytest.raises(ValueError):
            KC.seam_word(v)


@pytest.mark.parametrize('sel', [dict(hard_rq=0, seam=(0, 0)), dict(hard_rq=1, seam=(0, 0)), dict(hard_rq=2, seam=(2, 2), parameters=B.T2B_V5D)])
def test_relayed_leaf_refused_by_every_receipt_without_relays(sel):
    good = dict(sel.get('parameters', {}), KV_SEAM_IN=sel['seam'][0], KV_SEAM_OUT=sel['seam'][1])
    B.check_unit_profile(sel, good)
    B.check_unit_profile(sel, dict(good, KV_SEAM="32'h00000000"))
    for word in ("32'hB2123B88", "32'h00123B88", 1):
        with pytest.raises(ValueError, match='KV_SEAM'):
            B.check_unit_profile(sel, dict(good, KV_SEAM=word))


def test_programme_with_old_dates_refused_on_relayed_leaf(chains):
    for word in ("32'hB2123B88", 1):
        bad = copy.deepcopy(chains['program'])
        bad['source_binding']['parameters']['KV_SEAM'] = word
        with pytest.raises(ValueError, match='KV_SEAM'):
            K.validate(bad, SCHED)


def test_relayed_profile_only_for_its_own_word_and_vp_form():
    sel = dict(hard_rq=2, seam=(0, 0), vlat=4, parameters=T2_KV)
    B.check_unit_profile(sel, dict(T2_KV))
    B.check_unit_profile(sel, dict(T2_KV, KV_SEAM=0xB2123B88))
    for k, v in (('KV_SEAM', 0), ('KV_SEAM', "32'h00123B88"), ('KV_KST', "64'h0"), ('KV_CPQ', 2), ('KV_XD', "48'h0"), ('KV_SEAM_IN', 2)):
        with pytest.raises(ValueError):
            B.check_unit_profile(sel, dict(T2_KV, **{k: v}))
    for k in B.RELAY_PARAMETERS - {'KV_SEAM'}:            # an entry that leaves one out would accept any value of it
        with pytest.raises(ValueError, match='must name'):
            B.check_unit_profile(dict(sel, parameters={n: v for n, v in T2_KV.items() if n != k}), dict(T2_KV))
    done = KC.t2_relayed_timing()['done']
    lines = [f'SUKV_JOB x kind={n} finish_edges={done[k] + 1} reads=1' for n, k in ((1, 'KV'), (7, 'GK'), (12, 'CN'), (13, 'IK'), (14, 'CP'))]
    unit = dict(results=dict(L14=dict(lines=lines)), params=dict({k: str(v) for k, v in T2_KV.items()}, VLAT=4, HARD_RQ=2))
    assert B.unit_timing(sel, unit, 0)['done'] == done
    for bad in (dict(unit, results=dict(L14=dict(lines=lines[1:]))), dict(unit, params=dict(unit['params'], KV_SEAM="32'h00123B88")),
                dict(unit, results=dict(L14=dict(lines=[lines[0].replace('1154', '1131')] + lines[1:])))):
        with pytest.raises(ValueError):
            B.unit_timing(sel, bad, 0)
    with pytest.raises(ValueError):                       # OT_S81SL_VP_SRAMREG with these relays: not measured
        B.unit_timing(dict(sel, vlat=5), unit, 1)
    seam = {'in': 0, 'out': 0, 'vp_sr': 0, 'relay': 0xB2123B88}
    assert KC.program_timing(dict(kv_seam=seam))['done'] == done
    for k, v in (('relay', 1), ('vp_sr', 1), ('in', 2)):
        with pytest.raises(ValueError):
            KC.program_timing(dict(kv_seam=dict(seam, **{k: v})))


def test_receipt_must_measure_the_compiled_dates():
    sel = dict(hard_rq=2, seam=(2, 2), vlat=4, parameters=B.T2B_V5D)
    assert B.unit_timing(sel, seam_receipt(), 0)['done']['CP'] == 398
    with pytest.raises(ValueError):
        B.unit_timing(sel, seam_receipt(391), 0)
    short = seam_receipt()
    short['results']['L14']['lines'].pop()
    with pytest.raises(ValueError):
        B.unit_timing(sel, short, 0)
    for k, v in (('KV_KST', "64'h2568123621154115"), ('SEAM_IN', '3'), ('VLAT', 5), ('D:OT_S81_KVLEAF_EXIT_RELAYS', '0')):
        other = seam_receipt()
        other['params'][k] = v
        with pytest.raises(ValueError):
            B.unit_timing(sel, other, 0)
    with pytest.raises(ValueError):                       # VLAT 4 receipt, vp SRAM-register die
        B.unit_timing(sel, seam_receipt(), 1)


def test_receipt_form_must_be_the_bound_leaf():
    sel = dict(hard_rq=2, seam=(2, 2), vlat=4, parameters=B.T2B_V5D)
    good = dict(B.T2B_V5D, KV_SEAM_IN=2, KV_SEAM_OUT=2)
    B.check_unit_profile(sel, good)
    for k, v in (('KV_SEAM_IN', 0), ('KV_CPQ', 3), ('KV_KST', "64'h2568123621154115")):
        with pytest.raises(ValueError):
            B.check_unit_profile(sel, dict(good, **{k: v}))
    with pytest.raises(ValueError):                       # a seam leaf may not use the uncut receipt
        B.check_unit_profile(dict(hard_rq=0, seam=(0, 0)), good)

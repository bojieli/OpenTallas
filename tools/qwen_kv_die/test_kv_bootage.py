#!/usr/bin/env python3
"""KV-BOOTAGE 10-19: boot-age image / check (kv_bootage.py) and the die cfg image with age words."""
import copy
from pathlib import Path

import kv_bootage as KB
import kv_static_kvjf_join as F

ROOT = Path(__file__).resolve().parents[2]
STACKS = ('WS', 'WN', 'ES', 'EN')


def sched(rt=17, dq=0, fia=108, lead=(37, 37), fdly=49):
    """the KVR-DERIVE base-run numbers (V port RT 16-17, pair FIRST_INPUT_AGE 107-108, PV_LEAD 37, F_DLY 49)"""
    vp = {f'vport_{st}_{k}': dict(RT=rt - (k % 2), DQ=dq + (k % 2), sides=[rt - 9, rt - 9], sides_equal=True)
          for st in STACKS for k in range(4)}
    return dict(vport=vp, pv=dict(RL=fia - 1, FIRST_INPUT_AGE=fia, W=[82]),
                attn=dict(PV_LEAD_by_pair=list(lead), PV_LEAD=max(lead), F_DLY=fdly, pvfst=40, pvp=[3, 3],
                          pvfin_start_align=[0, 0], fin=10, face_land_fin=1), ectl={})


TILE = dict(ECTL_QK_ISSUE_AGE=91)


def test_image_words_and_layout():
    img = KB.image_ages(sched(), TILE)
    assert img['error'] is None and len(img['words']) == KB.NAGE
    w = img['words']
    assert w[0] == 37 | (49 << 8) | ((91 - 34) << 16) | ((108 - 1 - 19) << 24)
    assert w[1] == w[2] == 108
    assert w[3] == 17 | (0 << 8) and w[4] == 16 | (1 << 8)          # vport_WS_0, vport_WS_1
    assert w[3 + KB.vport_index('vport_EN_3')] == 16 | (1 << 8)


def test_check_pass_mismatch_bound():
    s = sched()
    img = KB.image_ages(s, TILE)
    assert KB.check_image(img, s, TILE) == []
    s2 = copy.deepcopy(s)
    s2['vport']['vport_ES_2']['RT'] = 18                             # a post-station stage moved one V port
    ids = {f['id'] for f in KB.check_image(img, s2, TILE)}
    assert ids == {'BOOT_AGE_MISMATCH'}
    s3 = sched(rt=96)                                                # beyond the 95-edge return bound (DIE-KV-12)
    img3 = KB.image_ages(s3, TILE)
    assert img3['words'] is None and 'VPORT_RT' in img3['error']
    assert 'BOOT_AGE_BOUND' in {f['id'] for f in KB.check_image(img3, s3, TILE)}
    s4 = sched(lead=(37, 36))
    assert 'PV_LEAD_PAIR_EQ' in {f['id'] for f in KB.check_image(KB.image_ages(s4, TILE), s4, TILE)}


def test_current_reach405_boot_age_bounds():
    # Current b12 needs FIA=131 and RT=50. No scheduled edge changes:
    # only the supported static tap range and its storage increase.
    for rt, fia in ((50, 131), (63, 255)):
        schedule = sched(rt=rt, fia=fia)
        image = KB.image_ages(schedule, TILE)
        assert image['error'] is None, image
        assert KB.check_image(image, schedule, TILE) == []
    assert KB.BOUNDS['VPORT_RT'] == 95
    for rt in (64, 74, 95):                                          # RT20 local-form bind needs 66..74
        schedule = sched(rt=rt, fia=255)
        assert KB.image_ages(schedule, TILE)['error'] is None
    assert KB.BOUNDS['PV_FIRST_INPUT_AGE'] == 255


def test_die_cfg_image_with_ages():
    a = [1] * 32
    w = F.die_cfg_image(a, a, a, [0] * 43, 1, ages=KB.image_ages(sched(), TILE)['words'])
    assert len(w) == 32 + 43 + 1 + 19 + 1 and w[-1] == F.DIE_CFG_SEAL and w[32 + 43] == 1
    assert w[32 + 43 + 1] == KB.image_ages(sched(), TILE)['words'][0]
    try:
        F.die_cfg_image(a, a, a, [0] * 43, 1, ages=[0] * 18)
        raise AssertionError('short age list accepted')
    except ValueError:
        pass


def test_pvw_variant_anchors():
    for f in ('rtl/qwen_sys/split_20261014/qkd_pvw_die_t.sv', 'rtl/qwen_sys/split_20261014/qkd_pvw_die_t_f.sv'):
        p = ROOT / f
        if not p.exists():
            continue
        t = KB.pvw_variant(p.read_text())
        assert 'module qkd_pvw_die_tb #(' in t and '.cfg_fia(cfg_age[8*PAIR+:8])' in t
        assert (ROOT / KB.pvw_file(f, False)).read_text() == t, f'{KB.pvw_file(f, False)} stale: kv_bootage.py --pvw {f}'



def test_pvw_variant_floor():
    """KV-FLOOR1 10-20: the END FLOOR frame = the boot-age frame with module qkd_pvw_die_tbf and u_ctl ctl_tbf END_FLOOR(1)
    (station rows byte-identical); committed *_bf.sv current; default file / module names unchanged"""
    for f in ('rtl/qwen_sys/split_20261014/qkd_pvw_die_t.sv', 'rtl/qwen_sys/split_20261014/qkd_pvw_die_t_f.sv'):
        p = ROOT / f
        if not p.exists():
            continue
        a, t = KB.pvw_variant(p.read_text()), KB.pvw_variant_floor(p.read_text())
        assert 'module qkd_pvw_die_tbf #(' in t and ' ot_qwen_tp8_pv_wide_ctl_tbf #(.FIRST_INPUT_AGE(FIRST_INPUT_AGE),.END_FLOOR(1),' in t
        assert 'ot_qwen_tp8_pv_wide_ctl_tb #(' not in t
        da = [l for l in a.splitlines() if l not in t.splitlines()]
        assert len(da) == 3, da          # header, module line, u_ctl master line only
        assert KB.pvw_file(f, True).endswith('_bf.sv') and KB.pvw_file(f, False).endswith('_ba.sv')
        assert KB.pvw_module(True) == 'qkd_pvw_die_tbf' and KB.pvw_module(False) == 'qkd_pvw_die_tb'
        assert (ROOT / KB.pvw_file(f, True)).read_text() == t, f'{KB.pvw_file(f, True)} stale: kv_bootage.py --pvw {f} --floor'
    assert KB.SUCC['pv_ctl_floor'] == ('rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv', 'ot_qwen_tp8_pv_wide_ctl_tbf')


if __name__ == '__main__':
    for n, fn in list(globals().items()):
        if n.startswith('test_'):
            fn()
    print('test_kv_bootage PASS')


def test_vport_rt_wide_flag(monkeypatch):
    """P1 (TOKEN 12-09): OT_KV_VPORT_RT=159 widens the vport RT bound 95 -> 159; default stays 95"""
    import importlib
    monkeypatch.delenv('OT_KV_VPORT_RT', raising=False)
    importlib.reload(KB)
    assert KB.BOUNDS['VPORT_RT'] == 95
    monkeypatch.setenv('OT_KV_VPORT_RT', '159')
    importlib.reload(KB)
    try:
        assert KB.BOUNDS['VPORT_RT'] == 159
        for rt, ok in ((95, True), (96, True), (159, True), (160, False)):
            img = KB.image_ages(sched(rt=rt), dict(ECTL_QK_ISSUE_AGE=91))
            assert (img['words'] is not None) == ok, (rt, img['error'])
            if not ok:
                assert 'VPORT_RT' in img['error']
    finally:
        monkeypatch.delenv('OT_KV_VPORT_RT', raising=False)
        importlib.reload(KB)
    assert KB.BOUNDS['VPORT_RT'] == 95


def test_vport_dq_flag(monkeypatch):
    """DIE-KV 12-25: OT_KV_VPORT_DQ=104 with OT_KV_VPORT_RT=150 (sum 255, the slot index limit); default stays 15"""
    import importlib
    import pytest
    monkeypatch.delenv('OT_KV_VPORT_RT', raising=False)
    monkeypatch.delenv('OT_KV_VPORT_DQ', raising=False)
    importlib.reload(KB)
    assert KB.BOUNDS['VPORT_DQ'] == 15
    try:
        monkeypatch.setenv('OT_KV_VPORT_RT', '150')
        monkeypatch.setenv('OT_KV_VPORT_DQ', '104')
        importlib.reload(KB)
        assert (KB.BOUNDS['VPORT_DQ'], KB.BOUNDS['VPORT_RT']) == (104, 150)
        for dq, ok in ((15, True), (16, True), (102, True), (104, True), (105, False)):
            s = sched()
            s['vport']['vport_ES_2']['DQ'] = dq
            img = KB.image_ages(s, dict(ECTL_QK_ISSUE_AGE=91))
            assert (img['words'] is not None) == ok, (dq, img['error'])
            if ok:
                assert img['words'][3 + KB.vport_index('vport_ES_2')] >> 8 == dq
            else:
                assert 'VPORT_DQ' in img['error']
        for rt, dq in (('150', '105'), ('151', '104'), ('150', '14')):
            monkeypatch.setenv('OT_KV_VPORT_RT', rt)
            monkeypatch.setenv('OT_KV_VPORT_DQ', dq)
            with pytest.raises(AssertionError):
                importlib.reload(KB)
    finally:
        monkeypatch.delenv('OT_KV_VPORT_RT', raising=False)
        monkeypatch.delenv('OT_KV_VPORT_DQ', raising=False)
        importlib.reload(KB)
    assert KB.BOUNDS['VPORT_DQ'] == 15


def test_wide_boot_fields(monkeypatch):
    """P2/P3 (TOKEN 12-09): OT_KV_BOOT_WIDE=1: D_RL and pair FIRST_INPUT_AGE are 9 bit; default 8 bit"""
    import importlib
    monkeypatch.delenv('OT_KV_BOOT_WIDE', raising=False)
    importlib.reload(KB)
    assert KB.BOUNDS['D_RL'] == 255 and KB.BOUNDS['PV_FIRST_INPUT_AGE'] == 255
    monkeypatch.setenv('OT_KV_BOOT_WIDE', '1')
    importlib.reload(KB)
    try:
        assert KB.BOUNDS['D_RL'] == 511 and KB.BOUNDS['PV_FIRST_INPUT_AGE'] == 511
        assert KB.SUCC['attn_cal'][1] == 'qkd_attn_cal_gen_bw' and KB.SUCC['diecfg'][1] == 'qkd_kv_die_cfg_aw'
        for fia in (255, 256, 308, 511):
            sc = sched(rt=95)
            sc['pv']['FIRST_INPUT_AGE'] = fia
            img = KB.image_ages(sc, dict(ECTL_QK_ISSUE_AGE=91))
            assert img['words'] is not None, (fia, img['error'])
            assert img['words'][0] >> 24 == fia - 1 - KB.RL_BASE
            assert img['words'][1] == fia and img['words'][2] == fia
        sc = sched(rt=95); sc['pv']['FIRST_INPUT_AGE'] = 512
        assert KB.image_ages(sc, dict(ECTL_QK_ISSUE_AGE=91))['words'] is None
    finally:
        monkeypatch.delenv('OT_KV_BOOT_WIDE', raising=False)
        importlib.reload(KB)
    assert KB.BOUNDS['D_RL'] == 255

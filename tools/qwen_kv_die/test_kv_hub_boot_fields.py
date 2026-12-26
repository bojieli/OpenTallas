import hashlib
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
S = importlib.util.spec_from_file_location('kv_hub_boot_fields', Path(__file__).with_name('kv_hub_boot_fields.py'))
F = importlib.util.module_from_spec(S)
S.loader.exec_module(F)


def vals():
    return {n: 400 if n.startswith(("TRUNK_D", "FLAG_D")) else 0 if n.startswith('RET_PAD') else hi for n, lo, hi in F.VALUES}    # upper limits; check slot <= 1023


def test_header_is_current():
    assert (ROOT / 'rtl/qwen_sys/kv_hubboot_20261225/kv_hub_boot_fields.svh').read_text() == F.svh()


def test_round_trip_and_parity():
    v = {n: lo for n, lo, hi in F.VALUES}
    up = F.pack(v)
    v = F.split(v)
    for i, (n, lo, hi) in enumerate(F.FIELDS):
        f = up[i // 2] >> (12 * (i % 2)) & 0xFFF
        assert f & 0x400 and bin(f).count('1') % 2 == 1
        x = f & 0x3FF
        assert (x - 1024 if lo < 0 and x > 511 else x) == v[n]


@pytest.mark.parametrize('kind', ['missing', 'unknown', 'high', 'low', 'text'])
def test_bad_values_stop(kind):
    v = vals()
    if kind == 'missing':
        v.pop('FR_OFS')
    elif kind == 'unknown':
        v['X'] = 1
    else:
        v['RH_PAD.pair1.b1'] = {'high': 64, 'low': -1, 'text': '3'}[kind]
    with pytest.raises(ValueError):
        F.pack(v)


def test_merge_keeps_the_old_words_and_seal():
    old = list(range(95)) + [0x514B564443464731]
    new = F.merge(old, vals())
    assert [w & (1 << 40) - 1 for w in new[:-1]] == old[:-1] and new[-1] == old[-1]
    with pytest.raises(ValueError):
        F.merge(new, vals())


def lane_table(seed=1):
    import random
    r = random.Random(seed)
    port, pair, hs = {}, [], []
    for p in (0, 1):
        ps = [f'{s}_{k}' for s in (F.STACKS[p], F.STACKS[p + 2]) for k in range(4)]
        trunk = r.randint(100, 125)
        for n in ps:
            port[n] = dict(rq=r.randint(40, 70), ret=r.randint(60, 80))
        h = max(port[n]['rq'] + port[n]['ret'] for n in ps) + r.randint(200, 230)
        for n in ps:
            port[n]['vport'] = h - port[n]['rq'] - port[n]['ret']            # DQ and RT of the port even out the round trip
            port[n]['vb'] = h + trunk - port[n]['rq'] - port[n]['vport']
        pair.append(dict(start=trunk + 2, trunk=trunk, flag=r.randint(90, 190), join=3, sum_depth=2, rh={n: r.randint(88, 125) for n in ('a0', 'a1', 'b0', 'b1')}))
        hs.append(h)
    end = max(hs[p] + pair[p]['trunk'] + 3 + x for p in (0, 1) for x in pair[p]['rh'].values())
    stack = dict(WS=dict(qi0=76, xo=52, token=70), WN=dict(qi0=73, xo=46, token=60), ES=dict(qi0=73, xo=47, token=60), EN=dict(qi0=73, xo=46, token=60))   # n30r2
    er = {s: dict(request=r.randint(60, 96), links=[r.randint(3, 17) for _ in range(7)], late=r.randint(-5, 20)) for s in F.STACKS}
    return dict(hxk=48, qk_age=37, stack=stack, port=port, pair=pair, eread=er, ahub=dict(ap=dict(WS=-36, WN=-36, ES=-34, EN=-35), fr=-7),
                attn={'HUB_START_DLY': 126, 'PV_LAG': 149, 'D_RL_ADD': end - hs[0] - 2 + 6 + 47 + 2, 'SERVICE_PAD': 576, 'STATUS_DELAY': 280, 'PV_START_FIX': 330, 'Z_ADD': 134, 'EXP_ADD': 70, 'STACK_ADD.WS': 0,
                      'STACK_ADD.WN': 53, 'STACK_ADD.ES': 0, 'STACK_ADD.EN': 59, 'PUB_GAP': 176})


def test_derive_aligns_every_lane():
    for seed in range(20):
        t = lane_table(seed)
        v, facts = F.derive(t)
        for p in (0, 1):
            ps = [f'{s}_{k}' for s in (F.STACKS[p], F.STACKS[p + 2]) for k in range(4)]
            fia, trunk = v[f'FIRST_INPUT_AGE.pair{p}'], v[f'TRUNK_D.pair{p}']
            for n in ps:
                q = t['port'][n]
                x = t['eread'][n[:2]]
                assert q['rq'] + q['vport'] + q['ret'] == fia - 1 and v[f'RET_PAD.{n}'] == 0
                assert q['rq'] + q['vport'] + q['vb'] == fia - 1 + trunk
                assert v[f'E_DLY.{n}'] + 5 + x['request'] + 21 + sum(x['links']) + x['late'] == fia - 1
        assert min(v[f'RH_PAD.pair{p}.{n}'] for p in (0, 1) for n in ('a0', 'a1', 'b0', 'b1')) == 0
        assert facts['shortest reset (cycles)'] > 200


@pytest.mark.parametrize('change', ['vb', 'ret', 'e', 'e6', 'noe', 'rh', 'port', 'slot', 'join2', 'late2', 'nolate', 'drl+', 'drl-'])
def test_derive_stops(change):
    t = lane_table()
    if change == 'vb':
        t['port']['ES_2']['vb'] += 1
    elif change == 'ret':
        t['port']['WS_1']['ret'] -= 3; t['port']['WS_1']['vb'] += 0          # what the 3 registers of a return ring did, seen from the other ports
    elif change == 'e':
        t['eread']['EN']['request'] = -400          # E delay past its 511
    elif change == 'e6':
        t['eread']['WN']['links'].pop()
    elif change == 'noe':
        del t['eread']['ES']
    elif change == 'rh':
        t['pair'][1]['rh']['b1'] += 90
    elif change == 'port':
        del t['port']['WN_0']
    elif change == 'join2':                                 # the go of today's hub_C with a sum lane of depth 2; result ages moved along
        t['pair'] = [dict(p, join=2) for p in t['pair']]
        t['attn']['D_RL_ADD'] -= 1
    elif change == 'late2':
        t['pair'][1]['sum_depth'] = 3
    elif change == 'nolate':
        del t['pair'][0]['sum_depth']
    elif change in ('drl+', 'drl-'):
        t['attn']['D_RL_ADD'] += 1 if change == 'drl+' else -1
    else:
        t['pair'][0]['flag'] = 511
        t['pair'][0]['trunk'] = 511
    with pytest.raises(ValueError, match={'ret': 'header at the tile', 'e6': '7 link lengths', 'noe': 'eread.ES', 'join2': 'JOIN_GO 2 ', 'late2': 'JOIN_GO 3 ', 'nolate': 'sum_depth', 'drl+': 'D_RL_ADD', 'drl-': 'D_RL_ADD'}.get(change)):
        F.derive(t)


def test_result_age_of_plan_w7():
    """lanes of w7 (header lanes and column start from its released tables); 297 is the value the real tile, join and trunk need"""
    t = lane_table()
    rh = (dict(a0=130, a1=129, b0=110, b1=110), dict(a0=99, a1=101, b0=100, b1=100))
    for p in (0, 1):
        t['pair'][p].update(trunk=111, flag=125 - p, join=3, sum_depth=2, rh=rh[p])
        for n in t['port']:
            if n[:2] in (F.STACKS[p], F.STACKS[p + 2]):
                t['port'][n] = dict(rq=0, vport=359, ret=0, vb=111)
    t['pair'][0]['start'] = 113
    t['attn']['D_RL_ADD'] = 297
    v = F.derive(t)[0]
    assert [[v[f'RH_PAD.pair{p}.{n}'] for n in ('a0', 'a1', 'b0', 'b1')] for p in (0, 1)] == [[0, 1, 20, 20], [31, 29, 30, 30]]
    t['pair'][0]['start'] = 114
    with pytest.raises(ValueError, match='D_RL_ADD 297, the result lanes give 298'):
        F.derive(t)
    for bad in (None, 110):
        t['pair'][0]['start'] = bad
        with pytest.raises(ValueError, match='join_go of column 0'):
            F.derive(t)


def test_join2_does_not_go_into_an_image():
    v = vals()
    v['JOIN_GO.pair1'] = 2
    with pytest.raises(ValueError, match='JOIN_GO.pair1 = 2'):
        F.pack(v)



def test_die_cfg_image_carries_the_values():
    import kv_static_kvjf_join as J
    a = [1] * 32
    plain = J.die_cfg_image(a, a, a, [0] * 43, 1, ages=[0] * 19)
    v = F.derive(lane_table())[0]
    full = J.die_cfg_image(a, a, a, [0] * 43, 1, ages=[0] * 19, hub_values=v)
    assert [w & ((1 << 40) - 1) for w in full[:-1]] == plain[:-1] and full[-1] == plain[-1]
    assert [w >> 40 for w in full[:-1]] == F.pack(v)


def _n30(**kw):
    from tools.qwen_kv_die import kv_static_programme as C
    v = dict(fr_ofs=-173, d_qk=38, d_rl=340, pv_result_extra=245, f_dly=55, pv_lag=149, astk_zb_add=133, exp_add=70, pv_floor=True, astk_law=C.astk_law(),
             service_end_hub=1777 + 862)
    return C, dict(v, **kw)


def test_need_of_the_compiler_is_the_need_of_the_bench():
    """common bench with the real stacks and hub: SERVICE_PAD 818 passes, 817 fails (T 7937, 8192), KV-PC-LDPR 2026-12-25"""
    C, pr = _n30()
    assert C.service_need(pr, [1, 128, 4096, 6144, 7260, 7937, 8000, 8192])['need'] == 1777 + 818


def test_the_link_slot_must_end_where_hub_c_ends():
    import pytest
    C, pr = _n30()
    C.attention_calendar(8192, pr, 1777 + 862)
    for end in (1643 + 862, 1777 + 861, 1777 + 863):
        with pytest.raises(ValueError, match='has to change by'):
            C.attention_calendar(8192, pr, end)
    with pytest.raises(ValueError, match='attention service needs'):
        C.attention_calendar(8192, dict(pr, service_end_hub=1777 + 817), 1777 + 817)


def test_token_chain_reaches_calendar_and_age_word(monkeypatch):
    import pytest
    from tools.qwen_kv_die import kv_bootage as BA, kv_qkh_safe32 as Q
    word = lambda: BA.ages_of(dict(attn=dict(PV_LEAD=0, F_DLY=55, PV_LEAD_by_pair=None), pv=dict(FIRST_INPUT_AGE=360), vport={}), dict(ECTL_QK_ISSUE_AGE=37))['attn']['D_QK']
    monkeypatch.delenv('OT_KV_QK_CHAIN_ADD', raising=False)
    base = Q.calendar_d_qk(37)
    assert word() == base
    monkeypatch.setenv('OT_KV_QK_CHAIN_ADD', '32')
    assert word() == Q.calendar_d_qk(37) == base + 32
    monkeypatch.setenv('OT_KV_QK_CHAIN_ADD', '256')
    with pytest.raises(ValueError):
        Q.calendar_d_qk(37)


def test_status_delay_is_one_number_for_hub_and_link(tmp_path, monkeypatch):
    import json
    import pytest
    from tools.qwen_kv_die import kv_hub_boot_fields as HB, kv_static_programme as C
    v = {n: max(lo, 0) for n, lo, hi in HB.VALUES}
    v.update(STATUS_DELAY=280, FR_OFS=0, HUB_START_DLY=0, PUB_GAP=C.HUB_EXPORT_AFTER_PUB, PV_START_FIX=335)
    f = tmp_path / 'v.json'
    ofs = dict(FR_OFS=0, AP_OFS=[0, 0, 0, 0])
    f.write_text(json.dumps(v))
    C.hub_boot_terms(ofs, dict(OT_KV_HUB_BOOT_VALUES=str(f), D2D_STATUS_DELAY='280'))
    with pytest.raises(ValueError, match='D2D_STATUS_DELAY'):
        C.hub_boot_terms(ofs, dict(OT_KV_HUB_BOOT_VALUES=str(f), D2D_STATUS_DELAY='213'))
    monkeypatch.setenv('OT_KV_HUB_BOOT_VALUES', str(f))
    from tools.qwen_kv_die import kv_static_die as KSD
    monkeypatch.setattr(KSD, "ATTN_R16", True)
    assert C.attn_r16()["status_delay"] == 280
    for bad in (212, 512):
        with pytest.raises(ValueError, match='STATUS_DELAY'):
            HB.pack(dict(v, STATUS_DELAY=bad))


def test_score_and_token_lanes_give_d_qk_and_z_add():
    """measured limits with the real controller, T 8192: D_QK 149 passes / 148 fails (WS), 141 (ES), 87 (WN), 81 (EN, calculated); Z_ADD 134 / 133"""
    import pytest
    from tools.qwen_kv_die import kv_qkh_safe32 as Q
    t = lane_table()
    facts = F.derive(t)[1]
    assert facts['D_QK per stack'] == dict(WS=149, ES=141, WN=87, EN=81) and facts['D_QK'] == 149 and facts['Z_ADD at least'] == 134
    assert Q.calendar_d_qk(37) + 48 - 13 + facts['OT_KV_QK_CHAIN_ADD'] == 149
    for n in (0, 329, 331):
        t['attn']['PV_START_FIX'] = n
        with pytest.raises(ValueError, match='the calendar gives 330'):
            F.derive(t)
    t['attn']['PV_START_FIX'] = 335
    t['qk_age'] = 42                                         # K round trip 31: the scores come 5 edges later, the chains stay
    k = F.derive(t)[1]
    assert k['D_QK'] == 154 and k['OT_KV_QK_CHAIN_ADD'] == facts['OT_KV_QK_CHAIN_ADD'] == 111
    t['qk_age'] = 37
    t['attn']['PV_START_FIX'] = 330
    t['stack']['WS']['xo'] += 1                              # one lane more in WS
    t['attn']['PV_START_FIX'] = 331
    assert F.derive(t)[1]['D_QK'] == 150
    t['stack']['WS']['xo'] = 160
    with pytest.raises(ValueError, match='D_QK = 257'):
        F.derive(t)
    t['stack']['WS']['xo'] = 52
    t['attn']['Z_ADD'] = 133
    with pytest.raises(ValueError, match='Z_ADD 133'):
        F.derive(t)
    t = lane_table()
    del t['stack']['ES']
    with pytest.raises(ValueError, match='required for D_QK'):
        F.derive(t)


def test_compiler_refuses_a_v_start_or_d_qk_of_another_compile(tmp_path):
    import json
    import pytest
    from tools.qwen_kv_die import kv_hub_boot_fields as HB, kv_static_programme as C
    v = {n: max(lo, 0) for n, lo, hi in HB.VALUES}
    v.update(FR_OFS=0, HUB_START_DLY=0, PUB_GAP=C.HUB_EXPORT_AFTER_PUB, Z_ADD=134, EXP_ADD=70, PV_LAG=149, PV_START_FIX=335)
    f, ofs = tmp_path / 'v.json', dict(FR_OFS=0, AP_OFS=[0, 0, 0, 0])

    def terms(doc, d_qk=154):
        f.write_text(json.dumps(doc))
        return C.hub_boot_terms(ofs, dict(OT_KV_HUB_BOOT_VALUES=str(f)), d_qk=d_qk)
    assert terms(dict(values=v, d_qk=154, fr_lead=0, ECTL_HXK=48))['pv_start_fix'] == 335
    assert terms(v)['pv_start_fix'] == 335                              # flat file: the compile's own D_QK decides
    for fix in (0, 334, 336):
        with pytest.raises(ValueError, match='PV_START_FIX'):
            terms(dict(values=dict(v, PV_START_FIX=fix), d_qk=154, fr_lead=0))
        with pytest.raises(ValueError, match='PV_START_FIX'):
            terms(dict(v, PV_START_FIX=fix))
    with pytest.raises(ValueError, match='d_qk: 149 against 154'):       # the old pair agrees with itself
        terms(dict(values=dict(v, PV_START_FIX=330), d_qk=149, fr_lead=0))
    with pytest.raises(ValueError, match='without d_qk'):
        terms(dict(values=v))
    with pytest.raises(ValueError, match='fr_lead'):
        terms(dict(values=v, d_qk=154))
    gap = C.HUB_EXPORT_AFTER_PUB
    for lead in (2, 9):                                                  # registers from ahub to pvfin: the hub exports that much earlier
        assert terms(dict(values=dict(v, PUB_GAP=gap + lead), d_qk=154, fr_lead=lead))['fr_ofs'] == -lead
        with pytest.raises(ValueError, match='PUB_GAP'):
            terms(dict(values=dict(v, PUB_GAP=gap + lead - 1), d_qk=154, fr_lead=lead))
        with pytest.raises(ValueError, match='PUB_GAP'):
            terms(dict(values=v, d_qk=154, fr_lead=lead))
    f.write_text(json.dumps(dict(v, PV_START_FIX=0)))
    with pytest.raises(ValueError, match='short contexts'):
        C.hub_boot_terms(ofs, dict(OT_KV_HUB_BOOT_VALUES=str(f)))


def test_return_pads_and_the_void_value_file_stop():
    v = {n: max(lo, 0) for n, lo, hi in F.VALUES}
    F.pack(v)
    with pytest.raises(ValueError, match='RET_PAD is reserved'):
        F.pack(dict(v, **{'RET_PAD.WN_2': 1}))
    old = dict(WS=191, WN=213, ES=156, EN=190)
    bad = dict(v, **{f'E_DLY.{s}_{k}': x for s, x in old.items() for k in range(4)})
    with pytest.raises(ValueError, match='63884a22c8f5'):
        F.pack(bad)
    F.pack(dict(bad, **{f'E_DLY.WS_{k}': 179 for k in range(4)}))


def test_e_delays_of_plan_w6():
    """frozen plan 52a6ea79e406: round trip 359, request lanes and offsets from its tables, read time from the simulated chain"""
    want = dict(WS=179, WN=196, ES=144, EN=169)
    simulated = dict(WS=73, WN=68, ES=69, EN=68)                      # rtl/test/kv_astk_read_time, not kv_astk_links
    req, late = dict(WS=84, WN=81, ES=96, EN=87), dict(WS=18, WN=9, ES=45, EN=30)
    assert {s: 359 - 5 - req[s] - simulated[s] - late[s] for s in F.STACKS} == want


@pytest.mark.parametrize('pad', [0, 1, 1000, 1023, 1024, 1100, 1200, 2047])
def test_service_pad_has_11_bits_in_two_fields(pad):
    v = dict({n: max(lo, 0) for n, lo, hi in F.VALUES}, SERVICE_PAD=pad)
    up, at = F.pack(v), {f[0]: i for i, f in enumerate(F.FIELDS)}
    f = {n: up[i // 2] >> (12 * (i % 2)) & 0x3FF for n, i in at.items()}
    assert (f['SERVICE_PAD_HI'], f['SERVICE_PAD']) == divmod(pad, 1024) and F.join(f) == v
    old = F.pack(dict(v, SERVICE_PAD=pad % 1024))                          # every other bit of the image stays
    diff = [i for i, (x, y) in enumerate(zip(up, old)) if x != y]
    assert diff == ([at['SERVICE_PAD_HI'] // 2] if pad > 1023 else [])


def test_service_pad_above_11_bits_and_a_split_value_stop():
    v = {n: max(lo, 0) for n, lo, hi in F.VALUES}
    for bad in (-1, 2048, 1024.0, None):
        with pytest.raises(ValueError, match='SERVICE_PAD'):
            F.pack(dict(v, SERVICE_PAD=bad))
    with pytest.raises(ValueError, match='unknown'):                       # the value file has one number, never the halves
        F.pack(dict(v, SERVICE_PAD_HI=0))


RESULT_TRUNK_SOURCES = {       # RESULT_REGS = 47 was measured on exactly these files (tile, join and trunk of the real V path, 2026-12-26)
    'rtl/qwen_sys/split_20261014/qkd_pv_rtrunk.sv': '1a40cdf372693347a66fce51f0cbe77b856af0cc7f4519eea97c2b0ac4916669',
    'rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbfl.sv': 'c8f3c28321634d3fb2b72b81e200a176624f4e52a8667f4fd94472c365f35468',
    'rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_pair.sv': 'b06ecf342921f86f0cf0cbef3589a56f70f893c6300567808fc74b1e151dbb47',
    'rtl/hdc/nearhbm/ot_qwen_tp8_pv16_slice_gen.sv': 'ee8327bc3c5c333b0c5d627d086e8336b1851059f043f21567bb59f310b6db2d',
}


def test_the_47_trunk_registers_were_measured_on_this_source():
    """a changed file here can move the result: measure RESULT_REGS again, then enter the new sha"""
    root = Path(__file__).resolve().parents[2]
    got = {f: hashlib.sha256((root / f).read_bytes()).hexdigest() for f in RESULT_TRUNK_SOURCES}
    assert F.RESULT_REGS == 47 and got == RESULT_TRUNK_SOURCES

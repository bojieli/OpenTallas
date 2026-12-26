"""the read chain is counted per link; the expected values are those of the simulation with the real owners (rtl/test/kv_astk_read_time)"""
import copy
import json

import pytest

from tools.qwen_kv_die import kv_astk_links as A

W6 = dict(WS=[11, 5, 10, 11, 5, 5, 5], WN=[17, 5, 5, 5, 5, 5, 5], ES=[11, 5, 12, 5, 5, 5, 5], EN=[17, 5, 5, 5, 5, 5, 5])
SIMULATED = dict(WS=73, WN=68, ES=69, EN=68)
SHA = '52a6ea79e406cad3b1458894ae4d53b6c297d598f10c196812e6f64055fd92ad'
SRC = dict(read_v='next_v', read_addr='next_addr', prev_v='response_v', prev_addr='response_addr', prev_data='response_data', prev_fault='fault')
I = 'astk_{}__u_strip_g_er_chain_u_er_g_owner_{}__u_owner'


def landing():
    m = [dict(sink=I.format(s, e), sink_port=p, source=f'{I.format(s, e - 1)}.{q}', landed=W6[s][e - 1]) for s in W6 for e in range(1, 8) for p, q in SRC.items()]
    m.append(dict(sink=I.format('WS', 0), sink_port='read_v', source='vport_WS_2.out_valid', landed=43))
    return dict(members=m, plan_binding=dict(plan_sha256=SHA))


def sinks():
    return {f'{x["sink"]}.{x["sink_port"]}[0]': ['pin', x['source'] + '[0]', x['landed'], False] for x in landing()['members']}


def test_read_time_is_the_simulated_one():
    t = A.from_landing(landing(), SHA)
    assert t == W6 and {s: A.read_time(x) for s, x in t.items()} == SIMULATED
    assert A.read_time([3] * 7) == 42
    assert A.from_bind(sinks()) == W6
    assert A.issue_edges([3] * 7) == [2 + 5 * e for e in range(8)]


@pytest.mark.parametrize('kind,text', [('missing', 'no count'), ('uneven', 'different depths'), ('plan', 'belongs to plan'), ('source', 'is fed by')])
def test_planted_faults_stop(kind, text):
    d = landing()
    i = next(k for k, x in enumerate(d['members']) if x['sink'] == I.format('ES', 3) and x['sink_port'] == 'prev_data')
    if kind == 'missing':
        d['members'].pop(i)
    elif kind == 'uneven':
        d['members'][i]['landed'] += 2                     # the word of another read, without a fault
    elif kind == 'source':
        d['members'][i]['source'] = I.format('EN', 2) + '.response_data'
    with pytest.raises(ValueError, match=text):
        A.from_landing(d, 'f' * 64 if kind == 'plan' else SHA)


def test_bind_with_another_link_differs(tmp_path, monkeypatch):
    s = sinks()
    for p in SRC:
        s[f'{I.format("WN", 5)}.{p}[0]'][2] += 1
    (tmp_path / 'l.json').write_text(json.dumps(landing()))
    for data, rc in ((sinks(), 0), (s, 1)):
        (tmp_path / 'bind_sinks.json').write_text(json.dumps(data))
        monkeypatch.setattr('sys.argv', ['x', str(tmp_path / 'l.json'), '--bind', str(tmp_path)])
        assert A.main() == rc
    glue = copy.deepcopy(sinks())
    glue[f'{I.format("WN", 5)}.read_v[0]'][3] = True
    with pytest.raises(ValueError, match='not a plain'):
        A.from_bind(glue)


def test_environment(tmp_path):
    f = tmp_path / 'l.json'
    f.write_text(json.dumps(landing()))
    assert A.table_from_env({}) is None and A.table_from_env({'OT_KV_HUB_BOOT_VALUES': 'none'}) is None
    assert A.table_from_env({'OT_KV_ASTK_LANDING': str(f), 'OT_KV_ASTK_PLAN_SHA256': SHA}) == W6
    for env, text in (({'OT_KV_HUB_BOOT_VALUES': 'v.json'}, 'has to be counted'), ({'OT_KV_ASTK_LANDING': str(f)}, 'full sha'),
                      ({'OT_KV_ASTK_LANDING': str(f), 'OT_KV_ASTK_PLAN_SHA256': '0' * 64}, 'belongs to plan')):
        with pytest.raises(ValueError, match=text):
            A.table_from_env(env)


@pytest.mark.parametrize('change,text', [({}, None), (dict(plan_sha256='0' * 64), 'plan_sha256'), (dict(plan_sha256=None), 'plan_sha256'),
                                         (dict(landing_sha256='0' * 64), 'landing_sha256'), (dict(landing_sha256=None), 'landing_sha256')])
def test_values_of_another_plan_or_table_stop(tmp_path, change, text):
    import hashlib
    f, v = tmp_path / 'l.json', tmp_path / 'v.json'
    f.write_text(json.dumps(landing()))
    v.write_text(json.dumps(dict(dict(plan_sha256=SHA, landing_sha256=hashlib.sha256(f.read_bytes()).hexdigest(), values={}), **change)))
    env = {'OT_KV_ASTK_LANDING': str(f), 'OT_KV_ASTK_PLAN_SHA256': SHA, 'OT_KV_HUB_BOOT_VALUES': str(v)}
    if text is None:
        assert A.table_from_env(env) == W6
    else:
        with pytest.raises(ValueError, match=text):
            A.table_from_env(env)


def test_records_of_the_compiler(tmp_path, monkeypatch):
    """kv_static_die: per stack from the table; the expected numbers are the simulated ones, not the module's own constant"""
    from tools.qwen_kv_die import kv_static_die as K
    monkeypatch.setattr(K, 'ASTK_EXPAND', True)
    monkeypatch.setattr(K, 'ASTK_RL', 3)
    m = dict(relay_stages={f'pvh_{s}_{k}': 60 for s in W6 for k in range(4)}, fork_stages={f'pvh_{s}_{k}__f0': 40 for s in W6 for k in range(4)},
             forks={f'pvh_{s}_{k}': [(f'astk_{s}', f'vh{k}')] for s in W6 for k in range(4)})
    monkeypatch.delenv('OT_KV_ASTK_LANDING', raising=False)
    monkeypatch.setenv('OT_KV_HUB_BOOT_VALUES', 'none')
    assert {x['erl'] for x in K.astk_eread(m).values()} == {42}
    f = tmp_path / 'l.json'
    f.write_text(json.dumps(landing()))
    monkeypatch.setenv('OT_KV_ASTK_LANDING', str(f))
    monkeypatch.setenv('OT_KV_ASTK_PLAN_SHA256', SHA)
    r = K.astk_eread(m)
    assert {s: r[f'{s}_1']['erl'] for s in W6} == SIMULATED and r['WS_1']['e_after_header'] == 40 + 73 - 60

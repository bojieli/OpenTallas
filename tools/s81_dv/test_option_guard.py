"""every option on the command line reaches the work of the chosen way, or the run stops"""
import itertools
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dv_layer_compile as C  # noqa: E402
from layer_prog import bound_control as B  # noqa: E402

VALUE = dict(layer='L0', workload='mtp', svc_owner_epoch='3', svc_timing_profile='closing_allq', dense_stage='A', entry_norm_check='all')
FLAGS = ('mu_ctx', 'bound_data_diagnostic', 'bound_control_only', 'retime_native_entry', 'compose_native_boot')
ALL = sorted(set(itertools.chain(*C.MODE_OPTIONS.values())))
BOUND = ['bound', 'bound_inventory', 'bound_local_timing', 'bound_source_root', 'bound_asbuilt_manifest']
BOOT = ['compose_native_boot', 'native_entry_program', 'native_boot_cadence', 'native_boot_seqhost_timing', 'native_reset_after_fault']


def words(names, layer='L0'):
    out = []
    for n in dict.fromkeys(['layer', 'out', *names]):
        out.append('--' + n.replace('_', '-'))
        if n not in FLAGS:
            out.append(layer if n == 'layer' else VALUE.get(n, 'v_' + n))
    return out


def flat(x):
    if isinstance(x, dict):
        return set().union(*map(flat, x.values())) if x else set()
    return {str(x)}


@pytest.fixture
def run(monkeypatch, tmp_path, capsys):
    """run main() with the work replaced: (exit code, everything handed to the work, error text)"""
    seen = []
    monkeypatch.chdir(tmp_path)
    (tmp_path / 'v_mu_cal').write_text('{}')
    monkeypatch.setattr(B, 'compile_control', lambda **k: seen.append(k) or 0)
    monkeypatch.setattr(C, 'die_tree', lambda ref, src: seen.append(dict(tree=src or ref)))
    monkeypatch.setattr(C, 'mu_slot_tables', lambda cal, layer: seen.append(dict(mu='v_mu_cal')) or
                        dict(group='g', rows=[], copies=1, users_per_copy=1, lemma=''))
    monkeypatch.setattr(C, 'compile_layer', lambda layer, out, tree, sl, **k: seen.append(dict(k, layer=layer, out=out, sl=sl)) or {'smoke': None})

    def go(names, layer='L0'):
        seen.clear()
        try:
            code = C.main(words(names, layer))
        except SystemExit as e:
            code = e.code
        return code or 0, set().union(*map(flat, seen)) if seen else set(), capsys.readouterr().err
    return go


def test_every_option_belongs_to_a_way(monkeypatch):
    seen = []
    monkeypatch.setattr(C, 'parse_given', lambda ap, argv: seen.extend(x.dest for x in ap._actions if x.dest != 'help') or sys.exit(9))
    with pytest.raises(SystemExit):
        C.main([])
    assert sorted(seen) == ALL


@pytest.mark.parametrize('name', C.MODE_OPTIONS['--bound-control-only'])
def test_bound_control_uses_what_it_accepts(name, run):
    base = ['bound_control_only', *BOUND] + (BOOT if name not in ('layer', 'out', 'bound_control_only', *BOUND) else [])
    code, got, err = run([*base, name])
    assert code == 0, err
    assert name in FLAGS or VALUE.get(name, 'v_' + name) in got
    if name in ('retime_native_entry', ):
        assert 'True' in got and 'True' not in run(base)[1]


@pytest.mark.parametrize('name', sorted(set(ALL) - set(C.MODE_OPTIONS['--bound-control-only'])))
def test_bound_control_refuses_the_rest(name, run):
    code, got, err = run(['bound_control_only', *BOUND, name])
    assert code == 2 and not got and ('--' + name.replace('_', '-') in err or 'cannot consume' in err)


def test_leaf_routes_without_norm_commands_stops(run):
    code, got, err = run(['bound_control_only', *BOUND, 'leaf_routes'])
    assert code == 2 and not got and 'does not use --leaf-routes' in err
    code, got, err = run(['bound_control_only', *BOUND, 'native_entry_program', 'leaf_routes'])
    assert code == 0 and 'v_leaf_routes' in got


@pytest.mark.parametrize('name', C.MODE_OPTIONS['a layer programme'])
def test_layer_programme_uses_what_it_accepts(name, run):
    base = dict(bound_data=['bound_data_manifest'], bound_data_manifest=['bound_data'], bound_data_diagnostic=['bound_data', 'bound_data_manifest'])
    code, got, err = run([*base.get(name, []), name])
    assert code == 0, err
    assert VALUE.get(name, 'v_' + name) in got if name not in FLAGS else 'True' in got


@pytest.mark.parametrize('name', sorted(set(ALL) - set(C.MODE_OPTIONS['a layer programme']) - {'bound_control_only'}))
def test_layer_programme_refuses_the_rest(name, run):
    code, got, _ = run([name])
    assert code == 2 and not got


def test_two_die_sources_stop(run):
    code, got, err = run(['die_src', 'die_ref'])
    assert code == 2 and not got and '--die-ref' in err


def test_slot_table_alone_takes_nothing_else(run):
    code, got, _ = run(['mu_cal'], 'head')
    assert code == 0 and got == {'v_mu_cal'}
    for name in sorted(set(ALL) - {'layer', 'out', 'mu_cal', 'bound_control_only'}):
        code, got, _ = run(['mu_cal', name], 'head')
        assert code == 2 and not got, name

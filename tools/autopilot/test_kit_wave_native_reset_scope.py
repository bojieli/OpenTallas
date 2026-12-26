"""Only the declared native-reset selector reaches topology preparation."""
from pathlib import Path
import sys
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K


def test_absent_selector_keeps_command_unchanged():
    assert K.topology_env_prefix({}) == ''
    assert K.topology_env_prefix(dict(gen_env=dict(OT_FLOW_TAG='tag',OTHER='$(bad)'))) == ''


def test_only_exact_allowlisted_selector_is_forwarded():
    assert K.topology_env_prefix(dict(gen_env=dict(OT_NATIVE_RESET_SCOPE='selected',OTHER='$(bad)'))) == 'OT_NATIVE_RESET_SCOPE=selected '


@pytest.mark.parametrize('value', ['', 'all', 'selected; touch /tmp/bad', True, 1])
def test_invalid_selector_rejected(value):
    with pytest.raises(ValueError):
        K.topology_env_prefix(dict(gen_env=dict(OT_NATIVE_RESET_SCOPE=value)))


def test_capture_path_requires_selector_and_is_shell_literal():
    import shlex
    with pytest.raises(ValueError):
        K.topology_env_prefix(dict(gen_env=dict(OT_NATIVE_PRODUCER_CONTEXT='/tmp/capture.json')))
    with pytest.raises(ValueError):
        K.topology_env_prefix(dict(gen_env=dict(OT_NATIVE_RESET_SCOPE='selected',OT_NATIVE_PRODUCER_CONTEXT='relative.json')))
    path='/tmp/captured plan/$(touch BAD)'
    prefix=K.topology_env_prefix(dict(gen_env=dict(OT_NATIVE_RESET_SCOPE='selected',OT_NATIVE_PRODUCER_CONTEXT=path)))
    assert shlex.split(prefix)==['OT_NATIVE_RESET_SCOPE=selected','OT_NATIVE_PRODUCER_CONTEXT='+path]


def test_item_env_narrow_capture_path_support():
    env=dict(OT_NATIVE_RESET_SCOPE='selected',OT_NATIVE_PRODUCER_CONTEXT='/srv/own/capture.json')
    assert K.item_env(dict(item_env={'T':env}),'T')==env
    for bad in (
        dict(OT_NATIVE_PRODUCER_CONTEXT='/srv/own/capture.json'),
        dict(OTHER='/srv/own/capture.json'),
        dict(OT_NATIVE_RESET_SCOPE='selected',OT_NATIVE_PRODUCER_CONTEXT='/tmp/$(touch_BAD)'),
    ):
        with pytest.raises(ValueError): K.item_env(dict(item_env={'T':bad}),'T')


def test_station_trees_off_reaches_the_topology_stage():
    off = 'kv3_pv_v3:i_a,i_b'
    assert K.topology_env_prefix(dict(gen_env=dict(OT_STATION_TREES_OFF=off, OTHER='$(bad)'))) == f'OT_STATION_TREES_OFF={off} '
    both = K.topology_env_prefix(dict(gen_env=dict(OT_STATION_TREES_OFF=off, OT_NATIVE_RESET_SCOPE='selected')))
    assert both == f'OT_STATION_TREES_OFF={off} OT_NATIVE_RESET_SCOPE=selected '


@pytest.mark.parametrize('value', ['kv3_pv_v3', 'kv3_pv_v3:', 'kv3_pv_v3:a b', 'kv3_pv_v3:a;id', '$(bad):a', 'kv3_pv_v3:a\n', 7])
def test_station_trees_off_refuses_other_text(value):
    with pytest.raises(ValueError):
        K.topology_env_prefix(dict(gen_env=dict(OT_STATION_TREES_OFF=value)))


def test_relay_sites_file_reaches_the_topology_stage():
    one, two = '/a/x_1.json:' + '0' * 64, '/a/y.json:' + 'f' * 64
    assert K.topology_env_prefix(dict(gen_env=dict(OT_RELAY_SITES_FILE=one))) == f'OT_RELAY_SITES_FILE={one} '
    both = K.topology_env_prefix(dict(gen_env=dict(OT_RELAY_SITES_FILE=one + ',' + two, OT_STATION_TREES_OFF='t:a', OT_NATIVE_RESET_SCOPE='selected')))
    assert both == f'OT_STATION_TREES_OFF=t:a OT_RELAY_SITES_FILE={one},{two} OT_NATIVE_RESET_SCOPE=selected '


@pytest.mark.parametrize('value', ['/a/x.json', 'x.json:' + '0' * 64, '/a/x.json:' + '0' * 63, '/a/x y.json:' + '0' * 64, '/a/$(bad).json', '/a/x.json:' + '0' * 64 + ',', 7])
def test_relay_sites_file_refuses_other_text(value):
    with pytest.raises(ValueError):
        K.topology_env_prefix(dict(gen_env=dict(OT_RELAY_SITES_FILE=value)))


def test_empty_station_settings_are_unset():
    assert K.topology_env_prefix(dict(gen_env=dict(OT_RELAY_SITES_FILE='', OT_STATION_TREES_OFF=''))) == ''

"""the netlist tool stops on an open input of a new cell"""
import gzip
import re

import pytest

import kv_hubboot_netlist as K


def test_committed_netlist_has_no_open_input_and_a_missing_pin_stops():
    t = gzip.decompress(K.OUT.read_bytes()).decode()
    K.open_inputs(t)
    line = [x for x in t.split('\n') if ' kvhb_flush (' in x][0]
    for pin in ('arm', 'rst_n', 'f'):
        cut = re.sub(r'\.%s\((\{[^{}]*\}|[^(){}]*)\),? ?' % pin, '', line, count=1)
        assert cut != line
        with pytest.raises(ValueError, match=f"open inputs .*'{pin}'"):
            K.open_inputs(t.replace(line, cut))


def test_header_lanes_go_straight_to_the_tile():
    t = gzip.decompress(K.OUT.read_bytes()).decode()
    assert 'kvhb_ret' not in t
    for p in (0, 1):
        line = [x for x in t.split('\n') if f' pvw_{p}__u_ctl (' in x][0]
        order = [f'{s}_{k}' for s in (K.STACKS[p + 2], K.STACKS[p]) for k in (3, 2, 1, 0)]
        got = re.search(r'\.in_valid\(\{([^}]*)\}', line).group(1).split(', ')
        assert [re.fullmatch(r'n_pvh_(\w\w_\d)__r\d+\[0\]', x).group(1) for x in got] == order


def test_ports_of_the_lock():
    f = K.HERE.parents[4] / 'rtl/qwen_sys/kv_hubboot_20261225/qkd_kv_hub_glue.sv'
    assert K.input_ports(f.read_text())['qkd_kv_flush_lock'] == {'ck', 'rst_n', 'arm', 'f', 'flush_in'}

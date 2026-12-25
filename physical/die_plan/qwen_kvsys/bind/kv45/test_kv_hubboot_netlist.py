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


def test_ports_of_the_lock():
    f = K.HERE.parents[4] / 'rtl/qwen_sys/kv_hubboot_20261225/qkd_kv_hub_glue.sv'
    assert K.input_ports(f.read_text())['qkd_kv_flush_lock'] == {'ck', 'rst_n', 'arm', 'f', 'flush_in'}

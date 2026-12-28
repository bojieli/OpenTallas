"""The kit_topology stage's memory is a spec value (default 8 GB): by item, die or global option, or set by hand in a private spec."""
import inspect

from test_kit_wave import KW, cfg


def spec(c, item="kv3_pc"):
    return KW.spec_for(c, "qwen_kvsys", item, "intel2")


def test_default_and_options():
    assert spec(cfg())["kit_topology_mem_gb"] == 8
    assert spec(cfg(kit_topology_mem_gb=16))["kit_topology_mem_gb"] == 16
    c = cfg(kit_topology_mem_gb=16)
    c["dies"]["qwen_kvsys"]["kit_topology_mem_gb_by_item"] = {"kv3_pc": 32}
    assert spec(c)["kit_topology_mem_gb"] == 32
    assert spec(c, "kv3_pv")["kit_topology_mem_gb"] == 16


def test_memory_does_not_change_the_input_hash():
    assert KW.input_hash(spec(cfg())) == KW.input_hash(spec(cfg(kit_topology_mem_gb=32)))


def test_stage_admits_with_the_spec_value():
    body = inspect.getsource(KW._run_item)
    assert 'run("kit_topology", otrun(int(sp.get("kit_topology_mem_gb") or 8), 2, W, prep,' in body

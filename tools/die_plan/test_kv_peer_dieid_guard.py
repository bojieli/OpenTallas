"""KV-PEER 12-26: each one-sided die_id build is refused; both-on and both-off pass."""
import json
import sys
from pathlib import Path

import pytest

import kv_peer_dieid_guard as G

REPO = Path(__file__).resolve().parents[2]
CORES = REPO / "physical/die_plan/qwen_kvsys/cores"
NEW_PINS = CORES / "qkd_hr_core_peer_pins_r26q5_dieid.json"


def pins(tmp_path, on):
    p = tmp_path / "pins.json"
    names = ["ck[0]"] + (sorted(G.BITS) if on else [])
    p.write_text(json.dumps(dict(pins=[dict(name=n) for n in names])))
    return p.name


def lef(tmp_path, on):
    p = tmp_path / "core.lef"
    p.write_text("".join(f"  PIN {n}\n" for n in ["ck"] + (sorted(G.BITS) if on else [])))
    return p.name


def hub(tmp_path, define, pins_on, lef_on):
    row = dict(inst="host__qkd_hr_core_peer", module=G.MODULE, pins_file=pins(tmp_path, pins_on),
               lef=lef(tmp_path, lef_on))
    plan = dict(partition_types=dict(kv3_hub_Wi=dict(hard_cores=[row])))
    parent = tmp_path / G.PARENT
    if not parent.is_file():
        parent.parent.mkdir(parents=True, exist_ok=True)
        parent.write_text((REPO / G.PARENT).read_text())
    G.check_hub(plan, dict(defines=[G.DEFINE] if define else []), tmp_path, tmp_path)


@pytest.mark.parametrize("on", [False, True])
def test_hub_agreeing_sides_pass(tmp_path, on):
    hub(tmp_path, on, on, on)


@pytest.mark.parametrize("define,pins_on,lef_on", [(False, True, True), (True, False, False), (True, True, False),
                                                   (False, False, True), (False, True, False), (True, False, True)])
def test_control_hub_one_sided_is_refused(tmp_path, define, pins_on, lef_on):
    with pytest.raises(G.PeerDieIdError, match="one-sided"):
        hub(tmp_path, define, pins_on, lef_on)


@pytest.mark.parametrize("new", [".die_id(),", ".die_id(3'd0),", ".die_id({2'b0, die_id[0]}),", ""])
def test_control_hub_die_id_open_tied_or_missing_is_refused(tmp_path, new):
    text = (REPO / G.PARENT).read_text()
    assert text.count(".die_id(die_id),\n`endif") == 1
    bad = tmp_path / G.PARENT
    bad.parent.mkdir(parents=True)
    bad.write_text(text.replace(".die_id(die_id),\n`endif", new + "\n`endif"))
    with pytest.raises(G.PeerDieIdError, match="does not connect"):
        hub(tmp_path, True, True, True)


def core(tmp_path, port, define, pins_on, hub_define=None, repo=REPO):
    cj = dict(module=G.MODULE, port_decl={"die_id": ["input", 3, 0]} if port else {})
    plan = {} if hub_define is None else dict(asbuilt=dict(defines=[G.DEFINE] if hub_define else []))
    G.check_core(cj, dict(defines=[G.DEFINE] if define else []), plan, dict(pins_file=pins(tmp_path, pins_on)),
                 tmp_path, repo)


def test_core_agreeing_sides_pass(tmp_path):
    core(tmp_path, True, True, True)
    core(tmp_path, True, True, True, hub_define=True)
    core(tmp_path, False, False, False)


@pytest.mark.parametrize("port,define,pins_on,hub_define", [(True, False, True, None), (False, True, True, None),
                                                            (True, True, False, None), (True, True, True, False),
                                                            (False, False, False, True)])
def test_control_core_one_sided_is_refused(tmp_path, port, define, pins_on, hub_define):
    with pytest.raises(G.PeerDieIdError, match="one-sided"):
        core(tmp_path, port, define, pins_on, hub_define)


def test_control_parent_without_connection_is_refused(tmp_path):
    text = (REPO / G.PARENT).read_text()
    assert G.CONNECT.search(text)
    bad = tmp_path / G.PARENT
    bad.parent.mkdir(parents=True)
    bad.write_text(text.replace(".die_id(die_id),\n`endif", "`endif"))
    with pytest.raises(G.PeerDieIdError, match="does not connect"):
        core(tmp_path, True, True, True, repo=tmp_path)


def test_committed_recipe_and_pins_have_the_option():
    rec = json.loads((CORES / "harden/recipes_kv.json").read_text())[G.MODULE]
    assert G.defined(rec["defines"]) and G.pins_file_has(NEW_PINS)


def test_control_core_json_with_older_sources_is_refused():
    sys.path.insert(0, str(CORES / "harden"))
    import gen_core_kit_kv as K
    rec = K.resolve_recipe(json.loads((CORES / "harden/recipes_kv.json").read_text()), G.MODULE)
    good = json.loads((REPO / "rtl/qwen_sys/peer_rf_r3_1105/qkd_hr_core_peer_core.json").read_text())
    K.check_required_ports(good, rec, G.MODULE)
    old = json.loads((REPO / "physical/die_plan/qwen_kvsys/bind/kv_host_wi/wrappers_s/qkd_hr_core_peer"
                      "/qkd_hr_core_peer_core.json").read_text())
    with pytest.raises(SystemExit, match="older sources"):
        K.check_required_ports(old, rec, G.MODULE)

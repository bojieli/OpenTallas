"""the last unrouted HEAD / QC units pass a memory hold only where size + margin is free"""
import importlib.machinery
import importlib.util
import pathlib

P = str(pathlib.Path(__file__).with_name("ot-run"))
loader = importlib.machinery.SourceFileLoader("ot_run_top", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_top", loader))
loader.exec_module(R)
HELD = {"epyc13": "FAIRSHARE-MEM 100 GB", "epyc10": "FAIRSHARE-MEM 90 GB", "epyc7": "FLEET-HEADROUTE x"}
FREE = {"epyc13": 130, "epyc10": 110, "epyc7": 900}


def run(cmd, mem=96):
    return R.top_class_exempt(HELD, list(HELD), cmd, "/srv/claude/X", mem, free=FREE.get)


def test_top_class_passes_only_a_memory_hold_with_room():
    assert set(run(["bash", "run_kit.sh", "/srv/HEAD-LEP0N13/build2/gen/hd_lep0N"])) == {"epyc10", "epyc7"}


def test_others_stay_held():
    assert run(["bash", "run_kit.sh", "/srv/x/col_h9_r1"]) == HELD
    assert run(["bash", "/srv/kit/hd_lep0N"], mem=150) == HELD


def test_never_pause_prefix_passes_a_memory_hold_with_room(tmp_path, monkeypatch):
    """FLEET-OPS-R 12-12 (COORD R52 Set B/Set C): a lane on fairshare's own never_pause list gets the SAME
    bypass as TOP_CLASS_RE, without needing a second, separately-maintained regex."""
    conf = tmp_path / "conf.json"
    conf.write_text('{"never_pause": ["KV-PVPC/urgent", {"m": "COL-CREDIT/seam", "until": 9999999999}, {"m": "expired/thing", "until": 1}]}')
    monkeypatch.setattr(R, "FAIRSHARE_CONF", str(conf))
    assert set(run(["bash", "run_kit.sh", "/srv/KV-PVPC/urgent/kv3_pv_v1"])) == {"epyc10", "epyc7"}
    assert set(run(["bash", "run_kit.sh", "/srv/x/COL-CREDIT/seam/armJ"])) == {"epyc10", "epyc7"}


def test_never_pause_still_needs_the_memory_margin(tmp_path, monkeypatch):
    conf = tmp_path / "conf.json"
    conf.write_text('{"never_pause": ["KV-PVPC/urgent"]}')
    monkeypatch.setattr(R, "FAIRSHARE_CONF", str(conf))
    assert run(["bash", "run_kit.sh", "/srv/KV-PVPC/urgent/kv3_pv_v1"], mem=150) == HELD


def test_an_expired_never_pause_entry_does_not_bypass(tmp_path, monkeypatch):
    conf = tmp_path / "conf.json"
    conf.write_text('{"never_pause": [{"m": "expired/thing", "until": 1}]}')
    monkeypatch.setattr(R, "FAIRSHARE_CONF", str(conf))
    assert run(["bash", "run_kit.sh", "/srv/expired/thing/x"]) == HELD


def test_malformed_conf_json_fails_closed_to_top_class_only(tmp_path, monkeypatch):
    conf = tmp_path / "conf.json"
    conf.write_text("not json")
    monkeypatch.setattr(R, "FAIRSHARE_CONF", str(conf))
    assert run(["bash", "run_kit.sh", "/srv/KV-PVPC/urgent/kv3_pv_v1"]) == HELD
    assert set(run(["bash", "run_kit.sh", "/srv/HEAD-LEP0N13/build2/gen/hd_lep0N"])) == {"epyc10", "epyc7"}

import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K
import place_mem_merge as M

T = {"items": {
    "raise_one": dict(die="s81", n=1, completed_max_gb=90.0, killed_max_gb=0, gb=126, single_run=True, killed_lower_bound=False),
    "single_lower": dict(die="s81", n=1, completed_max_gb=10.0, killed_max_gb=0, gb=24, single_run=True, killed_lower_bound=False),
    "multi_lower": dict(die="s81", n=5, completed_max_gb=20.0, killed_max_gb=0, gb=28, single_run=False, killed_lower_bound=False),
    "killed_lower": dict(die="s81", n=5, completed_max_gb=20.0, killed_max_gb=22.0, gb=31, single_run=False, killed_lower_bound=True),
    "covered_x": dict(die="s81", n=5, completed_max_gb=90.0, killed_max_gb=0, gb=126, single_run=False, killed_lower_bound=False),
    "synth": {"excluded": "not a place peak"},
}}


def test_rules():
    cfg = K.load_config('{"place_mem_gb_by_item": {"covered_*": 50}}')
    add, skipped = M.plan(cfg, T)
    assert add == {"raise_one": 126, "multi_lower": 55}          # s81 default 110: raise 126; multi-run lowers 110 -> 28
    s = dict(skipped)
    assert "single_lower" in s and "killed_lower" in s and "covered_x" in s and s["synth"] == "not a place peak"
    add2, _ = M.plan(cfg, T, lower_single=True)
    assert "single_lower" in add2 and "killed_lower" not in add2     # killed runs are a lower bound: never lower on them


def test_write_keeps_existing_first_and_is_picked_up():
    d = tempfile.mkdtemp()
    p = Path(d) / "kw.json"
    json.dump({"place_mem_gb_by_item": {"covered_*": 50}}, open(p, "w"))
    t = Path(d) / "t.json"
    json.dump(T, open(t, "w"))
    assert M.main([str(p), "--table", str(t), "--write"]) == 0
    cfg = K.load_config(open(p).read())
    assert list(cfg["place_mem_gb_by_item"])[0] == "covered_*"
    assert K.place_mem_gb(cfg, "s81", "raise_one") == 126 and K.place_mem_gb(cfg, "s81", "multi_lower") == 55
    assert K.place_mem_gb(cfg, "s81", "covered_x") == 50 and K.place_mem_gb(cfg, "s81", "single_lower") == 110


def test_real_table_loads():
    t = json.load(open(Path(M.__file__).with_name("place_mem_by_item_1224.json")))
    assert len(t["items"]) > 100 and all(("gb" in e) or ("excluded" in e) for e in t["items"].values())
    assert t["items"]["ot_s81sl_kv_leaf__t2"] == {"excluded": "not a place peak"}


def _e(die, n, gb, kl=False):
    return dict(die=die, n=n, completed_max_gb=1.0, killed_max_gb=0, gb=gb, single_run=(n == 1), killed_lower_bound=kl)


def test_review_boundaries():
    cfg = K.load_config("{}")
    cur = K.place_mem_gb(cfg, "s81", "x")
    T2 = {"items": {
        "n2": _e("s81", 2, 24), "n3": _e("s81", 3, 24),
        "gain_exact": _e("s81", 5, cur - 8), "gain_short": _e("s81", 5, cur - 7),
        "equal": _e("s81", 5, cur), "raise_by_one": _e("s81", 5, cur + 1)}}
    add, _ = M.plan(cfg, T2)
    assert "n2" not in add
    assert add["n3"] == -(-cur // 2)
    assert "gain_exact" in add and "gain_short" not in add
    assert "equal" not in add and add["raise_by_one"] == cur + 1
    assert "n2" in M.plan(cfg, T2, min_n=2)[0]


def test_die_mapping():
    cfg = K.load_config("{}")
    kv, s81 = K.place_mem_gb(cfg, "qwen_kvsys", "x"), K.place_mem_gb(cfg, "s81", "x")
    T3 = {"items": {"kv": _e("KV", 5, kv + 5), "s": _e("S81", 5, s81 + 5)}}
    add, _ = M.plan(cfg, T3)
    assert add == {"kv": kv + 5, "s": s81 + 5}
    cfg2 = K.load_config(json.dumps({"place_mem_gb_by_item": {}}))
    # a wrong mapping would compare against another die's value and flip raise/skip
    T4 = {"items": {"kv": _e("KV", 5, kv), "s": _e("S81", 5, s81)}}
    assert M.plan(cfg2, T4)[0] == {}


def test_write_is_atomic_with_backup():
    d = tempfile.mkdtemp()
    p = Path(d) / "kw.json"
    json.dump({"place_mem_gb_by_item": {}}, open(p, "w"))
    before = p.read_bytes()
    t = Path(d) / "t.json"
    json.dump({"items": {"r": _e("s81", 1, 400)}}, open(t, "w"))
    assert M.main([str(p), "--table", str(t), "--write"]) == 0
    assert (Path(d) / "kw.json.bak").read_bytes() == before
    assert not (Path(d) / "kw.json.tmp").exists() and json.load(open(p))["place_mem_gb_by_item"] == {"r": 400}

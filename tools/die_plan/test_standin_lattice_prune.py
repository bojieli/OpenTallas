"""stand-in chain points stay on the type's site grid; fstart_depth_fix --prune-orphans drops stand-in rows no landing uses."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fstart_depth_fix as F  # noqa: E402
import reanchor_grown as R  # noqa: E402
from test_fstart_depth_fix import _fake_env, _tiny_main_plan  # noqa: E402

TOL = 1.5e-3


def resid(v, p):
    r = v % p
    return 0.0 if p - r < 1e-9 else r


def same_res(a, b, pit):
    d = abs(resid(a, pit) - resid(b, pit))
    return min(d, pit - d) <= TOL


def test_snap_keeps_the_residue_of_the_reference_on_both_axes():
    ref = (901.792, 1218.208)
    for want in [(1234.5678, 77.7777), (902.0, 1218.0), (5000.123, 3.3333)]:
        x, y = R._snap(want, ref)
        assert same_res(x, ref[0], 0.054) and same_res(y, ref[1], 0.27)
        assert abs(x - want[0]) <= 0.027 + 1e-6 and abs(y - want[1]) <= 0.135 + 1e-6      # and it is the nearest such point


def test_chain_intermediates_have_the_residue_of_the_parent_relay():
    root = (100.0, 500.0)
    rows, err = R.plan_standin((1500.13, 500.37), 7, [], root, "r", set(), 300.0, (3000.0, 1000.0), 4.0, [], 900, "x")
    assert err is None and len(rows) == 7
    for r in rows[:-1]:
        assert same_res(r["xy"][0], root[0], 0.054) and same_res(r["xy"][1], root[1], 0.27), r["xy"]
    assert rows[-1]["xy"] == [1500.13, 500.37]                                           # the target itself is not moved


def test_chain_intermediates_stay_on_the_grid_round_a_core_too():
    root = (100.0, 500.0)
    rows, err = R.plan_standin((1500.0, 500.0), 7, [], root, "r", set(), 300.0, (3000.0, 1000.0), 4.0, [(950.0, 200.0, 1250.0, 800.0)], 900, "x", waypoints=True)
    assert err is None
    legal = [r for r in rows[:-1]]
    assert all(same_res(r["xy"][0], root[0], 0.054) and same_res(r["xy"][1], root[1], 0.27) for r in legal)


ROWS = [dict(name="rst_rl_1805", parent="rst_rl_1", depth=3, xy=[1.0, 1.0], reason="stand-in for a"),
        dict(name="rst_rl_1806", parent="rst_rl_1805", depth=4, xy=[2.0, 1.0], reason="stand-in for a"),
        dict(name="rst_rl_1807", parent="rst_rl_1806", depth=5, xy=[3.0, 1.0], reason="stand-in for a"),
        dict(name="rst_rl_1808", parent="rst_rl_1", depth=3, xy=[4.0, 1.0], reason="stand-in at depth 3 for t x"),
        dict(name="rst_rl_1809", parent="rst_rl_1", depth=3, xy=[5.0, 1.0], reason="declared by hand")]


def test_prune_keeps_the_used_chain_with_its_ancestors_and_every_declared_row():
    kept, gone = F.prune_orphan_standins(ROWS, ["rst_rl_1807"])
    assert [r["name"] for r in kept] == ["rst_rl_1805", "rst_rl_1806", "rst_rl_1807", "rst_rl_1809"] and gone == ["rst_rl_1808"]
    kept, gone = F.prune_orphan_standins(ROWS, ["rst_rl_1806"])
    assert [r["name"] for r in kept] == ["rst_rl_1805", "rst_rl_1806", "rst_rl_1809"] and gone == ["rst_rl_1807", "rst_rl_1808"]
    kept, gone = F.prune_orphan_standins(ROWS, ["rst_rl_77"])                            # a landing on a generated relay uses none
    assert [r["name"] for r in kept] == ["rst_rl_1809"] and len(gone) == 4
    assert F.prune_orphan_standins([], ["x"]) == ([], [])
    odd = ROWS + [dict(name="rst_rl_1810", parent="rst_rl_1", depth=3, xy=[6.0, 1.0], reason="standard cell relay declared by hand")]
    kept, gone = F.prune_orphan_standins(odd, ["rst_rl_1807"])                           # "standard..." is not "stand-in...": declared rows stay
    assert "rst_rl_1810" in [r["name"] for r in kept]
    odd = ROWS + [dict(name="rst_rl_1810", parent="rst_rl_1", depth=3, xy=[6.0, 1.0], reason="standard cell relay declared by hand")]
    kept, gone = F.prune_orphan_standins(odd, ["rst_rl_1807"])                           # "standard..." is not "stand-in...": declared rows stay
    assert "rst_rl_1810" in [r["name"] for r in kept]


def test_main_prunes_only_with_the_flag_and_writes_the_pruned_rows_to_plan_and_ops(tmp_path, monkeypatch, capsys):
    src, ab = _tiny_main_plan(tmp_path)
    _fake_env(monkeypatch)
    calls = []

    def fake_prune(rows, raws):
        calls.append((len(rows), list(raws)))
        return rows[:-1], [rows[-1]["name"]]
    monkeypatch.setattr(F, "prune_orphan_standins", fake_prune)
    base = ["fix", str(src), None, "--ops", None, "--asbuilt", str(ab), "--types", "mid", "--standins"]

    def run(tag, extra):
        a = list(base); a[2] = str(tmp_path / f"o{tag}.json"); a[4] = str(tmp_path / f"ops{tag}.json")
        F.main(a + extra); capsys.readouterr()
        return json.loads((tmp_path / f"o{tag}.json").read_text()), json.loads((tmp_path / f"ops{tag}.json").read_text())
    off, opsoff = run("a", [])
    assert calls == []                                                                   # no flag, no pruning
    on, opson = run("b", ["--prune-orphans"])
    assert len(calls) == 1 and calls[0][1] == [on["partition_types"]["mid"]["clock"]["landing_local_resets"][0]["raw"]]
    n_off = len(off["partition_types"]["mid"]["reset"]["extra_relays"])
    assert len(on["partition_types"]["mid"]["reset"]["extra_relays"]) == n_off - 1
    op = next(x for x in opson["ops"] if x["path"].endswith("/reset/extra_relays"))
    assert op["value"] == on["partition_types"]["mid"]["reset"]["extra_relays"] and sum(x["path"].endswith("/reset/extra_relays") for x in opson["ops"]) == 1


def test_a_whole_unused_chain_hanging_on_a_generated_relay_is_dropped_and_a_used_one_is_kept():
    chain = [dict(name="rst_rl_2158", parent="rst_rl_1508", depth=9, xy=[1.0, 1.0], reason="stand-in for fstart_0"),
             dict(name="rst_rl_2159", parent="rst_rl_2158", depth=10, xy=[2.0, 1.0], reason="stand-in for fstart_0"),
             dict(name="rst_rl_2160", parent="rst_rl_2159", depth=11, xy=[3.0, 1.0], reason="stand-in for fstart_0")]
    kept, gone = F.prune_orphan_standins(chain, ["rst_rl_1508"])                         # the landing now sits on the generated relay itself
    assert kept == [] and gone == ["rst_rl_2158", "rst_rl_2159", "rst_rl_2160"]
    kept, gone = F.prune_orphan_standins(chain, ["rst_rl_2159"])                         # a landing on the middle row keeps the head, drops the tail
    assert [r["name"] for r in kept] == ["rst_rl_2158", "rst_rl_2159"] and gone == ["rst_rl_2160"]
    kept, gone = F.prune_orphan_standins(chain, ["rst_rl_2160", "rst_rl_1508"])
    assert gone == [] and kept == chain

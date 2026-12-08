import json

import rows_kv_rebin as R


def types():
    a = {"inst": "a", "origin_um": [0.0, 0.0], "outline_um": [100.0, 100.0]}
    b = {"inst": "b", "origin_um": [300.0, 0.0], "outline_um": [100.0, 100.0]}
    old = {"outline_um": [1000.0, 500.0], "hard_cores": [a, b]}
    new = {"outline_um": [1000.0, 500.0], "hard_cores": [dict(a, origin_um=[600.0, 200.0]), b]}
    return old, new


def test_bins_follow_a_moved_core_only():
    old, new = types()
    f, n = R.core_move_map(old, new)
    assert n == 1
    assert f([50, 50]) == [650, 250]          # inside the moved core
    assert f([130, 50]) == [730, 250]         # within the halo
    assert f([350, 50]) == [350, 50]          # inside the still core
    assert f([200, 50]) == [200, 50]          # beyond the halo


def test_main_rewrites_bins_and_is_inert_without_moves(tmp_path, monkeypatch):
    old, new = types()
    (tmp_path / "bins.json").write_text(json.dumps({"bin_um": 10.8, "bins": [[50.0, 50.0, 3], [900.0, 400.0, 1]]}))
    for t in (old, new):
        t["clock"] = {"sink_bins_file": str(tmp_path / "bins.json")}
    (tmp_path / "ref.json").write_text(json.dumps({"partition_types": {"T": old}}))
    monkeypatch.setenv("OT_REPO_ROOT", str(tmp_path))
    for name, t, moved in (("moved", new, True), ("same", old, False)):
        pin, out = tmp_path / f"{name}.json", tmp_path / f"{name}.out.json"
        pin.write_text(json.dumps({"partition_types": {"T": t}}))
        assert R.main([str(pin), str(out), str(tmp_path / f"{name}.rep.json"), "--from", str(tmp_path / "ref.json")]) == 0
        got = json.loads(out.read_text())["partition_types"]["T"]["clock"]["sink_bins_file"]
        if moved:
            bins = json.loads((tmp_path / got).read_text())["bins"]
            assert bins == [[650.0, 250.0, 3], [900.0, 400.0, 1]]
        else:
            assert got == str(tmp_path / "bins.json")

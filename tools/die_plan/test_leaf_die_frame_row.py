"""leaf_die_frame_row: wraps die_frame_stretch.main, adds intended_drops (added taps the stretch renamed / dropped) to the report."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_die_frame_row as LD


def test_tap_keys_and_drops(tmp_path, monkeypatch):
    import die_frame_stretch as DF
    P = {"partition_types": {"t": {"clock": {"added_taps": [{"name": "clk_t1"}, {"name": "clk_t2"}]}}}}
    Q = {"partition_types": {"t": {"clock": {"added_taps": [{"name": "clk_t2"}]}}}}
    (tmp_path / "in.json").write_text(json.dumps(P))

    def fake(argv):
        Path(argv[1]).write_text(json.dumps(Q)); Path(argv[argv.index("--report") + 1]).write_text("{}")
    monkeypatch.setattr(DF, "main", fake)
    LD.main(["row", str(tmp_path / "in.json"), str(tmp_path / "out.json"), str(tmp_path / "rep.json"), "--types", "t"])
    assert json.load(open(tmp_path / "rep.json"))["intended_drops"] == ["partition_types.t.clock.added_taps[name=clk_t1]"]


def test_renumbered_types_declare_their_tap_table_patterns(tmp_path, monkeypatch):
    import die_frame_stretch as DF
    P = {"partition_types": {"t": {"clock": {"added_taps": []}}}}
    (tmp_path / "in.json").write_text(json.dumps(P))

    def fake(argv):
        Path(argv[1]).write_text(json.dumps(P))
        Path(argv[argv.index("--report") + 1]).write_text(json.dumps({"types": {"t": {"taps": {"renumbered": 3}}, "u": {"outline_um": []}}}))
    monkeypatch.setattr(DF, "main", fake)
    LD.main(["row", str(tmp_path / "in.json"), str(tmp_path / "out.json"), str(tmp_path / "rep.json"), "--types", "t"])
    d = json.load(open(tmp_path / "rep.json"))["intended_drops"]
    assert "clock.tap_window.per_port_ps.t.*" in d and "clock.tap_offset.per_port_ps.t.*" in d and not any(".u." in x for x in d)
    import compose_drop_guard as CDG
    pats = CDG.load_drop_list_lines(d)
    assert any(CDG.fnmatch.fnmatchcase("clock.tap_window.per_port_ps.t.clk_t159", p) for _, p in pats)

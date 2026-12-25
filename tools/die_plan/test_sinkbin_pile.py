"""C-STATION-BIN-PILE: sink_bins_compose does not count core<->core station rows twice on a native placed base, and the
PRECHECK ADV-SINKBIN-PILE flags bins that one tap cannot split."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_sinkbin_pile as AP  # noqa: E402
import sink_bins_compose as SC  # noqa: E402
from test_sink_bins_compose import NATIVE, plan  # noqa: E402

CC = dict(conn="core:u_a.hw_d|core:u_b.g_ln[4].u_l", regs_um=[[300.0, 200.0], [300.0, 250.0], [300.0, 300.0]], bits=256)


def _p():
    p = plan()
    p["partition_types"]["T"]["internal_stations"].append(dict(CC))
    return p


def test_core_core_rows_are_native_on_a_placed_native_base():
    doc, rep = SC.compose_bins(_p(), "T", dict(NATIVE, native_only=True), "n")
    assert not any(r.get("form") == "core_core" for r in rep["rows"])
    nc = [x for x in rep["not_counted"] if x.get("form") == "core_core"]
    assert nc and nc[0]["flops"] == 768
    assert "station.core_core" not in doc["added_forms"] and doc["base_is_native"] is True
    assert max(n for _, _, n in doc["bins"]) < 256


def test_core_core_rows_still_count_on_a_non_native_base_or_when_forced():
    for base, kw in ((NATIVE, {}), (dict(NATIVE, native_only=True), dict(count_core_core=True))):
        doc, rep = SC.compose_bins(_p(), "T", base, "n", **kw)
        assert doc["added_forms"]["station.core_core"] == 768
        assert sum(r["flops"] for r in rep["rows"] if r.get("form") == "core_core") == 768


def _plan_with_bins(tmp_path, bins, cap=1000):
    (tmp_path / "bins").mkdir()
    (tmp_path / "bins" / "b.json").write_text(json.dumps(dict(bin_um=10.8, bins=bins, type="T")))
    raw = dict(partition_types=dict(T=dict(outline_um=[400, 400], clock=dict(tap_mode="density", sink_bins_file="bins/b.json",
                                                                          tap_max_sinks=cap))),
               partitions=[dict(name="p", type="T")])
    pp = tmp_path / "plan.json"
    pp.write_text(json.dumps(raw))
    return raw, str(pp)


def test_adv_over_and_pile(tmp_path):
    raw, pp = _plan_with_bins(tmp_path, [[5.4, 5.4, 1529], [16.2, 5.4, 600], [27.0, 5.4, 100]])
    out = AP.findings(raw, pp, str(tmp_path))
    assert out[0].startswith("WARN ADV-SINKBIN-PILE OVER T max bin 1529")
    assert "bins over cap 1, over 0.5 x cap 2" in out[0]
    assert out[-1].endswith("1 types with bins, 1 flagged (1 OVER, 0 PILE)")


def test_adv_quiet_when_spread(tmp_path):
    raw, pp = _plan_with_bins(tmp_path, [[5.4, 5.4, 217], [16.2, 5.4, 200]])
    out = AP.findings(raw, pp, str(tmp_path))
    assert out == ["WARN ADV-SINKBIN-PILE summary 1 types with bins, 0 flagged (0 OVER, 0 PILE)"]


def test_adv_registered():
    import plan_advisory as PA
    src = Path(PA.__file__).read_text()
    assert '("SINKBIN-PILE", "adv_sinkbin_pile")' in src

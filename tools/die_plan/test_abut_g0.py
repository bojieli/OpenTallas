"""core-abutment report (never an ERROR) + edge-obstruction hook check (COL-ABUT 12-05)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abut_g0 as A  # noqa: E402
import kit_contract as KC  # noqa: E402

W, H = 100.0, 50.0


def _pins(tmp, name, face, ys):
    x = W - 0.012 if face == "E" else 0.012
    (tmp / name).write_text(json.dumps({"pins": [{"name": f"d[{i}]", "layer": "M4", "x": x, "y": y}
                                                 for i, y in enumerate(ys)]}))
    return name


def _plan(tmp, gap, a_ys, b_ys, orient="R0", offset=0.0):
    a = dict(inst="a", module="ma", origin_um=[0.0, 0.0], outline_um=[W, H], orient="R0",
             pins_file=_pins(tmp, "a.json", "E", a_ys))
    b = dict(inst="b", module="mb", origin_um=[W + gap - offset, 0.0], outline_um=[W, H], orient=orient,
             track_offset_um=[offset, 0.0], pins_file=_pins(tmp, "b.json", "E" if orient == "MY" else "W", b_ys))
    return dict(die=dict(name="t"), partition_types=dict(col=dict(hard_cores=[a, b])))


def _rows(tmp, raw):
    return A.plan_pairs(raw, tmp, repo=tmp)[0]


YA = [1 + 0.192 * i for i in range(64)]
YB = [30 + 0.192 * i for i in range(64)]


def test_abutted_dense_unaligned_faces_listed(tmp_path):
    r, = _rows(tmp_path, _plan(tmp_path, 0.0, YA, YB))
    assert r["kind"] == "no_channel" and r["pins"] == [64, 64] and r["unrouted"] == 128 and r["need_um"] >= 10.8


def test_narrow_slot_listed_and_channel_not(tmp_path):
    assert _rows(tmp_path, _plan(tmp_path, 4.32, YA, YB))[0]["kind"] == "no_channel"
    assert _rows(tmp_path, _plan(tmp_path, 12.96, YA, YB)) == []


def test_pin_on_pin_abutment_class(tmp_path):
    raw = _plan(tmp_path, 0.0, YA, YA)
    r, = _rows(tmp_path, raw)
    assert r["kind"] == "abutted" and r["aligned"] == 64 and r["unrouted"] == 0
    raw["die"]["abut_connected_ok"] = True
    assert _rows(tmp_path, raw)[0]["kind"] == "connected"
    assert _rows(tmp_path, _plan(tmp_path, 0.0, YA[:8], YA[:8]))[0]["kind"] == "sparse"


def test_mirrored_core_and_track_offset(tmp_path):
    r, = _rows(tmp_path, _plan(tmp_path, 0.0, YA, YB, orient="MY", offset=0.108))
    assert r["kind"] == "no_channel" and r["pins"] == [64, 64] and abs(r["gap_um"]) < 1e-3


def test_overlap_and_missing_pins(tmp_path):
    assert _rows(tmp_path, _plan(tmp_path, -0.5, YA, YB))[0]["kind"] == "overlap"
    raw = _plan(tmp_path, 0.0, YA, YB)
    del raw["partition_types"]["col"]["hard_cores"][1]["pins_file"]
    assert _rows(tmp_path, raw)[0]["kind"] == "no_pins"


class _R:
    def __init__(self):
        self.e, self.w = [], []

    def err(self, c, m, **k):
        self.e.append(m)

    def warn(self, c, m, **k):
        self.w.append(m)


def test_g0_is_report_only(tmp_path):
    raw = _plan(tmp_path, 0.0, YA, YB)
    raw["die"]["abut_rule"] = "error"                      # no plan key raises it
    R = _R()
    assert A.g0_check(raw, R, tmp_path, repo=tmp_path)["mode"] == "report"
    assert R.w and not R.e
    (tmp_path / "p.json").write_text(json.dumps(raw))
    assert A.main(["plan", str(tmp_path / "p.json"), "--repo", str(tmp_path)]) == 0


def _kit(tmp, hooks):
    (tmp / "config.mk").write_text("export CORE_AREA = 0 0 1 1\n" + "".join(
        f"export {v} = /work/{f}\n" for v, f, _ in hooks))
    for _, f, text in hooks:
        (tmp / f).write_text(text)
    return tmp


def test_edge_obstruction_hooks_flagged_and_stripped(tmp_path):
    k = _kit(tmp_path, [("PRE_DETAIL_ROUTE_TCL", "tile_edge_obs_add.tcl", "set ::ot_edge_obs {}\n"),
                        ("POST_DETAIL_ROUTE_TCL", "tile_edge_obs_del.tcl", "foreach o $::ot_edge_obs {}\n")])
    errors, info = KC.edge_obstruction_hooks(k)
    assert len(errors) == 2 and "edge-obstruction" in errors[0]
    assert len(A.strip_hooks(k)) == 2
    assert KC.edge_obstruction_hooks(k)[0] == [] and "CORE_AREA" in (k / "config.mk").read_text()


def test_renamed_hook_found_through_source_and_other_hooks_kept(tmp_path):
    (tmp_path / "inner.tcl").write_text("lappend ::ot_edge_obs {M4 0 0 1 1}\n")
    k = _kit(tmp_path, [("PRE_DETAIL_ROUTE_TCL", "pre.tcl", "source /work/inner.tcl\n"),
                        ("POST_DETAIL_ROUTE_TCL", "pad_abut_wire.tcl", "puts wire\n")])
    assert len(KC.edge_obstruction_hooks(k)[0]) == 1
    assert len(A.strip_hooks(k)) == 1
    assert "pad_abut_wire.tcl" in (k / "config.mk").read_text()

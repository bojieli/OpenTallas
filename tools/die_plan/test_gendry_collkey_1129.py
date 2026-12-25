"""C-GENDRY-SIDECAR-EVENT 11-29: PRE GENDRY refuses (instead of the later 'sidecar collector event differs' failure) only when the
bind's tool stamp lacks the plan-keying marker AND plan-keying re-keys a source of a type the gate generates."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_tool_stamp as BS  # noqa: E402
import plan_gate_pre as P  # noqa: E402

T = "kv3_pv_v2ne"


def _tree():
    return {"root": [0.0, 0.0], "depth": 1, "relays": [{"q": "rst_n_t0", "d": "rst_root_n", "xy": [0.0, 0.0], "depth": 1},
                                                      {"q": "rst_n_t1", "d": "rst_root_n", "xy": [1000.0, 0.0], "depth": 1}]}


def _case(tmp, stamp_features, rekey):
    """rekey: the sidecar keys source s1 on rst_n_t0 (1000 um from it) while the plan keys it on rst_n_t1 (in reach) -> plan-keying re-keys it"""
    pd = tmp / "plan"
    pd.mkdir()
    lc = {"collector_tree": _tree(), "collector_local_sources": [{"name": "s1", "node": "rst_n_t1", "tap": 1, "xy_um": [1000.0, 0.0]}],
          "collector_children": []}
    pb, pn = pd / "base.json", pd / "plan.json"
    pb.write_text(json.dumps({"partition_types": {T: {"x": 1}}}))
    pn.write_text(json.dumps({"partition_types": {T: {"x": 2, "clock": {"landing_contract": lc}}}}))
    sn = "rst_n_t0" if rekey else "rst_n_t1"
    sc = pd / "sidecar.json"
    sc.write_text(json.dumps({"collector": {"types": {T: {"tree": _tree(), "collector_root_node": "rst_root_n", "children": [],
                              "local_sources": [{"name": "s1", "node": sn, "tap": int(sn[-1]), "xy_um": [1000.0, 0.0]}]}}}}))
    out = tmp / "bind_out"
    out.mkdir()
    (out / "bind_report.json").write_text("{}")
    rec = {"tools_sha": "a" * 40, "generators": {}}
    if stamp_features is not None:
        rec["features"] = stamp_features
    (out / BS.STAMP).write_text(json.dumps(rec))
    return pn, pb, out, sc


def _run(tmp, feats, rekey):
    pn, pb, out, sc = _case(tmp, feats, rekey)
    ran = []
    res = P.check_gendry(tmp, pn, pb, sidecar=str(sc), env={"OT_PRE_KIT_RTL_MODE": "bind"},
                         runner=lambda c, w, t: (ran.append(c), (0, ""))[1], elab_dir=out)
    return res, ran


def test_old_bind_with_a_rekeyed_source_is_refused_naming_types_and_counts(tmp_path):
    res, ran = _run(tmp_path, None, True)
    assert len(res) == 1 and res[0].startswith("FAIL GENDRY C-GENDRY-SIDECAR-EVENT: bind tools predate collector plan-keying")
    assert f"{T} 1" in res[0] and "rebind on rt/current" in res[0] and not ran


def test_stamped_old_bind_with_no_rekeyed_source_runs_as_today(tmp_path):
    res, ran = _run(tmp_path, {"collector_plankey": False}, False)
    assert ran and not any("C-GENDRY-SIDECAR-EVENT" in x for x in res)


def test_plankeyed_bind_runs_the_gen(tmp_path):
    res, ran = _run(tmp_path, {"collector_plankey": True}, True)
    assert ran and not any("C-GENDRY-SIDECAR-EVENT" in x for x in res)


def test_cli_with_plan_and_sidecar_is_narrow(tmp_path):
    pn, pb, out, sc = _case(tmp_path, None, False)
    args = ["collkey", "--bind-out", str(out), "--plan", str(pn), "--sidecar", str(sc), "--type", T]
    assert BS.main(args) == 0                                        # nothing re-keyed: ok
    pn2, _, out2, sc2 = _case(tmp_path / "x", None, True) if (tmp_path / "x").mkdir() is None else (None,) * 4
    assert BS.main(["collkey", "--bind-out", str(out2), "--plan", str(pn2), "--sidecar", str(sc2), "--type", T]) == 3

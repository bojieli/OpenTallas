"""TOOLFIX origins-only (COORD 12-24): run-item / private-spec accept a kit plan that differs from the bind plan ONLY in partition origins
(strict deep diff of the two plan JSONs), record both shas + the moved partitions, and re-derive what the bind computed from an origin
(die-top pad stations, clock-landing region); every other difference keeps BIND-PLAN-MISMATCH.
python3 -m pytest -q tools/autopilot/test_bind_plan_origins_only.py"""
import copy
import hashlib
import inspect
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def plan():
    types = {tn: {"module": "m_" + tn, "outline_um": [100.0, 80.0], "hard_cores": [{"inst": "c0", "origin_um": [1.0, 2.0], "outline_um": [5, 5]}],
                  "params": {"DEPTH": 4}} for tn in ("svc", "kv", "io")}
    parts = [{"name": "s_6N_L1", "type": "kv", "origin_um": [28641.6, 100.0], "orient": "R0"},
             {"name": "u_svc", "type": "svc", "origin_um": [10.0, 10.0], "orient": "R0"},
             {"name": "NW_io", "type": "io", "origin_um": [0.0, 500.0], "orient": "R0"}]
    return {"die": {"name": "d"}, "partition_types": types, "partitions": parts,
            "ports": [{"id": "p0", "from": "u_svc", "to": "NW_io", "window_um": [0, 10], "stations": 2}],
            "lanes": [{"id": "l0", "depth": 3}], "latency": {"l0": {"cycles": 5}}}


def sha(txt):
    return hashlib.sha256(txt.encode()).hexdigest()


def put(tmp_path, bind_plan, kit_plan, die_pads=None, landing=None, sidecar=None, item="svc", write_sha=True):
    src = tmp_path / "src"
    (src / "physical").mkdir(parents=True, exist_ok=True)
    bt, kt = json.dumps(bind_plan, indent=1), json.dumps(kit_plan, indent=1)
    (src / "physical/bind_plan.json").write_text(bt)
    (src / "physical/kit_plan.json").write_text(kt)
    out = tmp_path / "bind"
    out.mkdir(exist_ok=True)
    prov = {"plan": "physical/bind_plan.json"}
    if write_sha:
        prov["plan_sha256"] = sha(bt)
    (out / "provenance_bind.json").write_text(json.dumps({"provenance": prov}))
    if die_pads is not None:
        (out / "bind_die_pads.json").write_text(json.dumps({"lanes": die_pads}))
    if landing is not None:
        (out / "bind_clock_landings.json").write_text(json.dumps(landing))
    if sidecar is not None:
        (src / "side.json").write_text(json.dumps(sidecar))
    return {"src": str(src), "plan": "physical/kit_plan.json", "item": item, "kit_rtl": {"bind_out": str(out)}}, sha(bt), sha(kt)


def moved_plan(dx=-77.76, name="s_6N_L1"):
    p = plan()
    for x in p["partitions"]:
        if x["name"] == name:
            x["origin_um"] = [x["origin_um"][0] + dx, x["origin_um"][1]]
    return p


def test_origins_only_is_accepted_and_both_shas_recorded(tmp_path, capsys):
    sp, b, k = put(tmp_path, plan(), moved_plan())
    rec = {}
    assert KW.bind_plan_refusal(sp, record=rec) is None
    assert rec["bind_plan_sha"] == b and rec["kit_plan_sha"] == k and b != k
    assert rec["bind_plan_diff"] == "origins-only"
    (m,) = rec["moved_partitions"]
    assert m["partition"] == "s_6N_L1" and m["from"] == [28641.6, 100.0] and m["dx"] == -77.76 and m["dy"] == 0
    assert "KW_BIND_PLAN origins-only" in capsys.readouterr().out
    assert KW.bind_out_spec_check(sp, sp["kit_rtl"]["bind_out"], record={})[0] == ""


def test_private_spec_check_reports_the_difference(tmp_path):
    sp, b, k = put(tmp_path, plan(), moved_plan())
    rec = {}
    why, warns = KW.bind_out_spec_check(sp, sp["kit_rtl"]["bind_out"], record=rec)
    assert why == "" and rec["bind_plan_diff"] == "origins-only" and any("origins only" in w and b[:12] in w and k[:12] in w for w in warns)


def test_env_provenance_decl_carries_the_record(tmp_path):
    spec = tmp_path / "spec.json"
    spec.write_text("{}")
    assert KW.env_provenance_decl({"gen_env": {}}, spec)["bind_plan_diff"] is None
    assert KW.env_provenance_decl({"gen_env": {}, "bind_plan_diff": {"bind_plan_diff": "origins-only"}}, spec)["bind_plan_diff"] == {"bind_plan_diff": "origins-only"}


def refused(tmp_path, kit, bind=None, **kw):
    sp, b, k = put(tmp_path, bind or plan(), kit, **kw)
    rec = {}
    why = KW.bind_plan_refusal(sp, record=rec)
    assert why and why.startswith("BIND-PLAN-MISMATCH") and not rec
    return why


def test_port_window_change_refused(tmp_path):
    p = plan()
    p["ports"][0]["window_um"] = [0, 12]
    assert "ports differs" in refused(tmp_path, p)


def test_type_param_change_refused(tmp_path):
    p = plan()
    p["partition_types"]["svc"]["params"]["DEPTH"] = 5
    assert "partition_types differs" in refused(tmp_path, p)


def test_station_lane_depth_outline_changes_refused(tmp_path):
    for i, f in enumerate((lambda p: p["ports"][0].__setitem__("stations", 3),
                           lambda p: p["lanes"][0].__setitem__("depth", 4),
                           lambda p: p["latency"]["l0"].__setitem__("cycles", 6),
                           lambda p: p["partition_types"]["kv"].__setitem__("outline_um", [100.0, 81.0]))):
        p = plan()
        f(p)
        refused(tmp_path / str(i), p)


def test_extra_and_missing_partition_refused(tmp_path):
    p = plan()
    p["partitions"].append({"name": "extra", "type": "io", "origin_um": [1, 1], "orient": "R0"})
    assert "partitions: count differs" in refused(tmp_path / "a", p)
    p = plan()
    p["partitions"].pop()
    refused(tmp_path / "b", p)
    p = plan()
    p["partitions"][2]["name"] = "renamed"
    refused(tmp_path / "c", p)
    p = plan()
    p["partitions"].reverse()
    refused(tmp_path / "d", p)


def test_origin_and_port_change_together_refused(tmp_path):
    p = moved_plan()
    p["ports"][0]["window_um"] = [0, 12]
    refused(tmp_path, p)


def test_orient_type_and_partition_key_changes_refused(tmp_path):
    p = moved_plan()
    p["partitions"][0]["orient"] = "R90"
    assert "orient differs" in refused(tmp_path / "a", p)
    p = moved_plan()
    p["partitions"][0]["type"] = "io"
    assert "type differs" in refused(tmp_path / "b", p)
    p = moved_plan()
    p["partitions"][0]["extra_key"] = 1
    refused(tmp_path / "c", p)
    p = plan()
    p["partitions"][0]["origin_um"] = [1, 2, 3]            # not an [x, y] pair
    refused(tmp_path / "d", p)


def test_top_level_key_added_refused(tmp_path):
    p = moved_plan()
    p["clock"] = {"f": 1}
    refused(tmp_path, p)


def test_bool_is_not_a_number(tmp_path):
    p = plan()
    b = plan()
    b["lanes"][0]["depth"] = 1
    p["lanes"][0]["depth"] = True
    p["partitions"][0]["origin_um"] = [1, 1]
    refused(tmp_path, p, bind=b)


def test_identical_content_different_bytes_still_refused(tmp_path):
    sp, b, k = put(tmp_path, plan(), plan())
    (Path(sp["src"]) / "physical/kit_plan.json").write_text(json.dumps(plan()))          # same content, other bytes
    why = KW.bind_plan_refusal(sp, record={})
    assert why.startswith("BIND-PLAN-MISMATCH") and "bytes only" in why


def test_bind_plan_file_unknown_or_changed_refused(tmp_path):
    sp, b, k = put(tmp_path, plan(), moved_plan())
    (Path(sp["src"]) / "physical/bind_plan.json").write_text(json.dumps(moved_plan(5)))   # the named file is no longer the bound plan
    assert "not found under src with the recorded sha" in KW.bind_plan_refusal(sp, record={})
    sp, b, k = put(tmp_path / "x", plan(), moved_plan(), write_sha=False)                 # old bind without a sha: unchanged behaviour
    assert KW.bind_plan_refusal(sp, record={}).startswith("BIND-PLAN-MISMATCH")


def test_moved_partition_of_the_built_type_refused(tmp_path):
    sp, b, k = put(tmp_path, plan(), moved_plan(name="u_svc"), item="svc")
    assert "built type svc" in KW.bind_plan_refusal(sp, record={})
    sp, b, k = put(tmp_path / "y", plan(), moved_plan(name="u_svc"), item="kv")
    assert KW.bind_plan_refusal(sp, record={}) is None


def test_die_pad_lane_on_a_moved_partition_refused(tmp_path):
    lane = {"lane": "x", "src": "s_6N_L1", "dst": "u_svc", "plans": {}}
    sp, *_ = put(tmp_path / "a", plan(), moved_plan(), die_pads=[lane])
    assert "die-top pad stations" in KW.bind_plan_refusal(sp, record={})
    sp, *_ = put(tmp_path / "b", plan(), moved_plan(), die_pads=[dict(lane, src="NW_io")])
    assert KW.bind_plan_refusal(sp, record={}) is None
    sp, *_ = put(tmp_path / "c", plan(), moved_plan(), die_pads=[])
    assert KW.bind_plan_refusal(sp, record={}) is None
    sp, *_ = put(tmp_path / "d", plan(), moved_plan())
    (Path(sp["kit_rtl"]["bind_out"]) / "bind_die_pads.json").write_text("{not json")
    assert "unreadable" in KW.bind_plan_refusal(sp, record={})


SIDE = {"regions": [{"tag": "A", "box_um": [28000, 0, 28600, 400]}, {"tag": "B", "box_um": [28600, 0, 29200, 400]}]}


def landing(sc):
    return {"clock_landing_sidecar": {"path": "side.json", "sha256": sha(json.dumps(sc))}}


def test_clock_landing_region_must_not_change(tmp_path):
    # centre x = origin + 50: 28641.6+50 = 28691.6 (B); 28563.84+50 = 28613.84 (B) -> same region
    sp, *_ = put(tmp_path / "a", plan(), moved_plan(), landing=landing(SIDE), sidecar=SIDE)
    assert KW.bind_plan_refusal(sp, record={}) is None
    sp, *_ = put(tmp_path / "b", plan(), moved_plan(-120), landing=landing(SIDE), sidecar=SIDE)      # 28571.6 -> A
    assert "region of s_6N_L1 changes" in KW.bind_plan_refusal(sp, record={})
    sp, *_ = put(tmp_path / "c", plan(), moved_plan(-120), landing=landing(SIDE), sidecar=dict(SIDE, part_region={"s_6N_L1": "B"}))
    (Path(sp["src"]) / "side.json").write_text(json.dumps(dict(SIDE, part_region={"s_6N_L1": "B"})))
    lj = landing(dict(SIDE, part_region={"s_6N_L1": "B"}))
    (Path(sp["kit_rtl"]["bind_out"]) / "bind_clock_landings.json").write_text(json.dumps(lj))
    assert KW.bind_plan_refusal(sp, record={}) is None                                                 # declared regions do not read origins
    sp, *_ = put(tmp_path / "d", plan(), moved_plan(), landing=landing(SIDE))                          # sidecar not found
    assert "sidecar cannot be found" in KW.bind_plan_refusal(sp, record={})
    sp, *_ = put(tmp_path / "e", plan(), moved_plan(), landing=landing(SIDE), sidecar=dict(SIDE, x=1))   # found but another sha
    assert "sidecar cannot be found" in KW.bind_plan_refusal(sp, record={})


def test_remote_probe_source_is_self_contained(tmp_path):
    """the gen-host script is plan_origin_diff + bind_plan_probe source only (python3 -I -c)"""
    sp, b, k = put(tmp_path, plan(), moved_plan())
    py = ("import json, sys\n" + inspect.getsource(KW.plan_origin_diff) + "\n" + inspect.getsource(KW.bind_plan_probe)
          + "\nprint('KW_BIND_PLAN ' + json.dumps(bind_plan_probe(*json.loads(sys.argv[1]))))\n")
    args = json.dumps([sp["kit_rtl"]["bind_out"], sp["src"], sp["plan"], None, "svc"])
    out = subprocess.run([sys.executable, "-I", "-c", py, args], capture_output=True, text=True, timeout=60)
    got = json.loads([x for x in out.stdout.splitlines() if x.startswith("KW_BIND_PLAN ")][-1][len("KW_BIND_PLAN "):])
    assert got["bind_sha"] == b and got["spec_sha"] == k and got["origin_diff"]["ok"] is True and got["origin_diff"]["moved"][0]["partition"] == "s_6N_L1"


def test_remote_run_path_accepts_through_the_run_hook(tmp_path):
    """bind_out not readable on the hub: the probe runs through `run` (here: the local interpreter) and the same acceptance applies"""
    sp, b, k = put(tmp_path, plan(), moved_plan())
    prov = Path(sp["kit_rtl"]["bind_out"]) / "provenance_bind.json"
    keep = prov.read_text()
    calls = []

    def run(argv, **kw):
        prov.write_text(keep)
        calls.append(argv)
        return subprocess.run(argv, **kw)
    real = KW.Path.is_file
    seen = {"n": 0}

    def fake(self):
        if self.name == "provenance_bind.json" and seen["n"] == 0:
            seen["n"] += 1
            return False
        return real(self)
    KW.Path.is_file = fake
    try:
        rec = {}
        assert KW.bind_plan_refusal(dict(sp, gen_host="localhost", hub="localhost"), run=run, record=rec) is None
    finally:
        KW.Path.is_file = real
    assert calls and rec["bind_plan_diff"] == "origins-only"


# ---- PR-REVIEW-2 additions: nested diffs, order, sidecar sha, spec / result record ----------------------------------------------------------------
def test_nested_extra_key_in_a_partition_or_type_is_refused(tmp_path):
    b = plan()
    b["partitions"][0]["meta"] = {"a": 1}
    k = moved_plan()
    k["partitions"][0]["meta"] = {"a": 1, "b": 2}
    assert "meta differs" in refused(tmp_path / "a", k, bind=b)
    k["partitions"][0]["meta"] = {"a": 1}                      # control: equal nested dict, origin-only -> accepted
    sp, *_ = put(tmp_path / "c", b, k)
    assert KW.bind_plan_refusal(sp, record={}) is None
    k = moved_plan()
    k["partition_types"]["kv"]["params"]["EXTRA"] = 1
    refused(tmp_path / "b", k)


def test_nested_list_one_longer_or_shorter_is_refused(tmp_path):
    b = plan()
    b["partitions"][1]["tags"] = [1, 2]
    for i, tags in enumerate(([1, 2, 3], [1])):                 # zip() would truncate to the common prefix
        k = moved_plan()
        k["partitions"][1]["tags"] = tags
        refused(tmp_path / f"p{i}", k, bind=b)
    for i, hc in enumerate(([{"inst": "c0", "origin_um": [1.0, 2.0], "outline_um": [5, 5]}] * 2, [])):
        k = moved_plan()
        k["partition_types"]["svc"]["hard_cores"] = hc
        refused(tmp_path / f"t{i}", k)
    k = moved_plan()
    k["lanes"].append({"id": "l1", "depth": 3})
    refused(tmp_path / "l", k)


def test_swapped_partition_order_is_refused_even_with_a_moved_origin(tmp_path):
    k = moved_plan()
    k["partitions"][0], k["partitions"][1] = k["partitions"][1], k["partitions"][0]
    assert "name/order" in refused(tmp_path, k)


def test_clock_landing_sidecar_with_the_wrong_sha_is_refused(tmp_path):
    other = dict(SIDE, note="another sidecar with the same regions")
    sp, *_ = put(tmp_path, plan(), moved_plan(), landing=landing(SIDE), sidecar=other)      # the file exists, but is not the one the bind hashed
    assert "sidecar cannot be found" in KW.bind_plan_refusal(sp, record={})
    sp, *_ = put(tmp_path / "ok", plan(), moved_plan(), landing=landing(SIDE), sidecar=SIDE)  # control: right bytes
    assert KW.bind_plan_refusal(sp, record={}) is None


def run_item_of(tmp_path, bind_plan, kit_plan, **extra):
    import test_kit_wave_stop_before_place as SB
    sp, b, k = put(tmp_path / "t", bind_plan, kit_plan)
    d = tmp_path / "run"
    d.mkdir()
    kit = d / "w" / "gen" / "T"
    fake = SB.Fake(kit)
    from unittest.mock import patch
    spec = {"plan": str(Path(sp["src"]) / sp["plan"]), "src": sp["src"], "kit_rtl": sp["kit_rtl"], "stop_before_place": True}
    spec.update(extra)
    with patch.object(KW, "repick_stage_hosts", lambda sp, cfg_path=None, **_kw: sp), patch.object(KW, "PLACE_POLL_S", 0), patch.object(KW.subprocess, "run", fake):
        rc = KW.run_item(SB.make_spec(d, **spec))
    return rc, json.loads((d / "result.json").read_text()), kit, b, k


def test_run_item_records_the_diff_in_result_and_kit_provenance(tmp_path):
    rc, res, kit, b, k = run_item_of(tmp_path, plan(), moved_plan())
    assert rc == 0, res
    assert res["bind_plan_diff"]["bind_plan_sha"] == b and res["bind_plan_diff"]["kit_plan_sha"] == k
    assert res["bind_plan_diff"]["bind_plan_diff"] == "origins-only"
    rec = json.loads((kit / "kit_env_provenance.json").read_text())["bind_plan_diff"]
    assert rec == res["bind_plan_diff"]
    assert json.loads((tmp_path / "run" / "bind_plan_diff.json").read_text()) == rec


def test_run_item_drops_a_stale_spec_record_and_keeps_none_when_shas_agree(tmp_path):
    stale = {"bind_plan_diff": "origins-only", "bind_plan_sha": "x", "kit_plan_sha": "y", "moved_partitions": []}
    rc, res, kit, b, k = run_item_of(tmp_path, plan(), plan(), bind_plan_diff=stale)         # same plan: the spec's record must not survive
    assert rc == 0, res
    assert "bind_plan_diff" not in res and json.loads((kit / "kit_env_provenance.json").read_text())["bind_plan_diff"] is None
    assert not (tmp_path / "run" / "bind_plan_diff.json").exists()


def test_run_item_refusal_leaves_no_record(tmp_path):
    p = moved_plan()
    p["ports"][0]["window_um"] = [0, 12]
    rc, res, kit, b, k = run_item_of(tmp_path, plan(), p)
    assert rc != 0 and res["stage"] == "bind_plan" and res["tail"].startswith("BIND-PLAN-MISMATCH") and "bind_plan_diff" not in res


def test_top_level_note_may_differ_but_nothing_else_free_text(tmp_path):
    """the real svc_lo pair (db94ea70 vs 2311af9a) differs in the plan's top-level free-text `note` besides one origin"""
    b = plan()
    b["note"] = "chain A"
    k = moved_plan()
    k["note"] = "chain A <- ft_nudge"
    sp, *_ = put(tmp_path / "a", b, k)
    rec = {}
    assert KW.bind_plan_refusal(sp, record=rec) is None and rec["top_level_note_differs"] is True
    k2 = plan()
    k2["note"] = "only the note"                                   # no origin moved: still refused
    assert "bytes only" in refused(tmp_path / "b", k2, bind=b)
    k3 = moved_plan()
    k3["partition_types"]["svc"]["note"] = "type note"             # a type-level note is not exempt
    refused(tmp_path / "c", k3)
    k4 = moved_plan()
    k4["partitions"][1]["note"] = "x"
    refused(tmp_path / "d", k4)

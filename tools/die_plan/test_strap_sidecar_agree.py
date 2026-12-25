import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_align_bind as B  # noqa: E402
import strap_sidecar_agree as G  # noqa: E402

SIDE = {"count_aligned": {"ports": {"p1": {"sched_lat": 3}, "p2": {"sched_lat": 4}}}}
PLAN = {"clock": {"landing_network": {"count_aligned_cycles": {"p1": 3, "p2": 4}}}}
TOP = {"count_straps": {"instances": {"a": {"values": {"strap_ca_k_x": 7, "strap_ca_pad": 0}},
                                      "b": {"values": {"strap_ca_k_y": 9}}}}}


def _stub(monkeypatch, inst):
    monkeypatch.setattr(B, "strap_ties", lambda ca, plan: {"instances": copy.deepcopy(inst)})


def test_agree_exit_clean(monkeypatch):
    _stub(monkeypatch, TOP["count_straps"]["instances"])
    r = G.check(SIDE, PLAN, TOP)
    assert r["instances"] == 2 and not r["instance_diffs"] and not r["cycle_diffs"]


def test_k_plus_one_in_sidecar_only_is_caught(monkeypatch):      # the 12-22 class: 19 ports +1 in the solve, not in the top
    inst = copy.deepcopy(TOP["count_straps"]["instances"])
    inst["a"]["values"]["strap_ca_k_x"] = 8
    _stub(monkeypatch, inst)
    r = G.check(SIDE, PLAN, TOP)
    assert r["instance_diffs"] == [dict(instance="a", top_only=False, sidecar_only=False, values={"strap_ca_k_x": [7, 8]})]


def test_missing_and_extra_instances(monkeypatch):
    inst = copy.deepcopy(TOP["count_straps"]["instances"])
    del inst["b"]
    inst["c"] = {"values": {"strap_ca_pad": 1}}
    _stub(monkeypatch, inst)
    d = {x["instance"]: x for x in G.check(SIDE, PLAN, TOP)["instance_diffs"]}
    assert d["b"]["top_only"] and d["c"]["sidecar_only"]


def test_plan_cycles_vs_sidecar(monkeypatch):
    _stub(monkeypatch, TOP["count_straps"]["instances"])
    side = copy.deepcopy(SIDE)
    side["count_aligned"]["ports"]["p2"]["sched_lat"] = 5
    assert G.check(side, PLAN, TOP)["cycle_diffs"] == [dict(port="p2", plan=4, sidecar=5)]


def test_main_exit_code(monkeypatch, tmp_path):
    import json
    _stub(monkeypatch, TOP["count_straps"]["instances"])
    f = {k: tmp_path / (k + ".json") for k in ("s", "p", "t")}
    for k, v in (("s", SIDE), ("p", PLAN), ("t", TOP)):
        f[k].write_text(json.dumps(v))
    args = ["--sidecar", str(f["s"]), "--plan", str(f["p"]), "--top", str(f["t"])]
    assert G.main(args) == 0
    bad = copy.deepcopy(TOP)
    bad["count_straps"]["instances"]["a"]["values"]["strap_ca_pad"] = 1
    f["t"].write_text(json.dumps(bad))
    assert G.main(args) == 1


def test_recorded_sidecar_sha_is_compared(monkeypatch):
    _stub(monkeypatch, TOP["count_straps"]["instances"])
    top = dict(TOP, clock_landing_sidecar=dict(path="s.json", sha256="aa"))
    assert G.check(SIDE, PLAN, top, "aa")["sidecar_record"] == "MATCH"
    r = G.check(SIDE, PLAN, top, "bb")
    assert r["sidecar_record"] == "MISMATCH" and r["recorded_sidecar"]["sha256"] == "aa"
    assert G.check(SIDE, PLAN, TOP, "aa")["sidecar_record"] == "NOT_RECORDED"      # an old bind: said, never a silent match
    assert G.check(SIDE, PLAN, top)["sidecar_record"] == "NOT_CHECKED"


def test_main_exit_code_on_a_sidecar_sha_mismatch(monkeypatch, tmp_path):
    import json
    import hashlib
    _stub(monkeypatch, TOP["count_straps"]["instances"])
    s, p, t = tmp_path / "s.json", tmp_path / "p.json", tmp_path / "t.json"
    s.write_text(json.dumps(SIDE)); p.write_text(json.dumps(PLAN))
    sha = hashlib.sha256(s.read_bytes()).hexdigest()
    args = ["--sidecar", str(s), "--plan", str(p), "--top", str(t)]
    t.write_text(json.dumps(dict(TOP, clock_landing_sidecar=dict(path="s.json", sha256=sha))))
    assert G.main(args) == 0
    t.write_text(json.dumps(dict(TOP, clock_landing_sidecar=dict(path="s.json", sha256="0" * 64))))
    assert G.main(args) == 1
    t.write_text(json.dumps(TOP))
    assert G.main(args) == 0                  # no record in an old bind: reported NOT_RECORDED, exit unchanged

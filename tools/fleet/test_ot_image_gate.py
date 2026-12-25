"""FLEET-OPS-R5 1.24 P-ORFS-IMAGE-NOT-ON-ALL-HOSTS: image presence at admission (fake docker listings, no ssh)."""
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_image_gate as G  # noqa: E402

OT3 = "openroad/orfs:asap7lock-ot3"
LISTS = {"epyc9": {"openroad/orfs:asap7lock", "openroad/orfs:asap7lock-ot1"},
         "epyc10": {"openroad/orfs:asap7lock", "openroad/orfs:asap7lock-ot1", OT3},
         "epyc2": {OT3}}


def test_find_images_command_env_spec_file(tmp_path):
    f = G.find_images(["bash", "-lc", "OT_KIT_ORFS_IMAGE=asap7lock-ot2 run.sh; docker run opentallas/orfs:asap7lock-grtoff x"])
    assert f == ["openroad/orfs:asap7lock-ot2", "opentallas/orfs:asap7lock-grtoff"]
    assert G.find_images(["ls", "/srv/x/opentallas/orfs_image", "/a/openroad/orfs/x"]) == []        # paths are not images
    assert G.find_images(["docker", "run", "openroad/orfs", "true"]) == ["openroad/orfs:latest"]
    spec = tmp_path / "s.json"
    spec.write_text(json.dumps({"name": "n", "image": "openroad/orfs:asap7lock", "x": {"y": ["--img", OT3]}}))
    assert G.find_images(["run.sh"], spec_path=str(spec)) == sorted([OT3, "openroad/orfs:asap7lock"])
    k = tmp_path / "K"
    k.mkdir()
    (k / "orfs_image").write_text("openroad/orfs:asap7lock-ot1\n")
    assert G.find_images(["bash", "run_kit.sh"], d=str(k)) == ["openroad/orfs:asap7lock-ot1"]
    assert G.find_images(["bash", str(k / "run_kit.sh")]) == ["openroad/orfs:asap7lock-ot1"]
    assert G.find_images(["echo", "hi"], d=str(tmp_path / "none")) == []


def test_host_images_cache_five_minutes(tmp_path):
    calls = []

    def run(argv, **kw):
        calls.append(argv)
        return types.SimpleNamespace(returncode=0, stdout="a/b:1\n<none>:<none>\nopenroad/orfs:asap7lock\n")
    p = str(tmp_path / "c.json")
    assert G.host_images("epyc9", run=run, now=1000, path=p) == {"a/b:1", "openroad/orfs:asap7lock"}
    G.host_images("epyc9", run=run, now=1200, path=p)
    assert len(calls) == 1 and calls[0][:3] == ["ssh", "-o", "BatchMode=yes"] and "epyc9" in calls[0]
    G.host_images("epyc9", run=run, now=1301, path=p)
    assert len(calls) == 2
    G.invalidate("epyc9", path=p)
    G.host_images("epyc9", run=run, now=1302, path=p)
    assert len(calls) == 3
    assert G.host_images("localhost", run=run, now=1, path=p) is not None and calls[-1][0] == "bash"


def test_unanswered_host_is_unknown_not_missing(tmp_path):
    def dead(argv, **kw):
        return types.SimpleNamespace(returncode=255, stdout="")
    assert G.host_images("epyc9", run=dead, now=1, path=str(tmp_path / "c.json")) is None
    kept, miss = G.filter_hosts(["epyc9", "epyc10"], [OT3], lister=lambda h: None if h == "epyc9" else LISTS[h])
    assert kept == ["epyc9", "epyc10"] and miss == {}


def test_filter_skips_host_without_image_and_names_it():
    hosts = ["epyc9", "epyc10", "epyc2"]
    kept, miss = G.filter_hosts(hosts, [OT3], lister=LISTS.get)
    assert kept == ["epyc10", "epyc2"] and miss == {"epyc9": [OT3]}
    same, none = G.filter_hosts(["epyc10"], [OT3], lister=LISTS.get)
    assert same == ["epyc10"] and none == {}
    s, _ = G.filter_hosts(hosts, [], lister=LISTS.get)
    assert s is hosts


def test_pinned_host_lacking_image_refuses_with_fix():
    kept, miss = G.filter_hosts(["epyc9"], [OT3], lister=LISTS.get)
    assert kept == []
    why = G.refusal(miss)
    assert why.startswith("SETUP image " + OT3 + " missing on epyc9") and "tools/fleet/ot-image-sync epyc9 " + OT3 + " --apply" in why


def test_ot_run_is_wired_without_a_load_rule():
    src = (HERE / "ot-run").read_text()
    assert "import ot_image_gate as OIG" in src and "OT_RUN_NO_IMAGE_CHECK" in src and "placing elsewhere" in src
    assert src.count("_img_keep(") == 3     # def + first pass + re-place pass


def _sync():
    return importlib.machinery.SourceFileLoader("ot_image_sync", str(HERE / "ot-image-sync")).load_module()


def test_sync_plan_refuses_terminated_busy_full_present():
    S = _sync()
    have = lambda h, t: t in LISTS.get(h, ())
    assert S.plan("epyc11", OT3, None, have, lambda h: 999, lambda h: "")[1][0].startswith("epyc11 is a terminated")
    assert S.plan("epyc9", OT3, "epyc12", have, lambda h: 999, lambda h: "")[1][0].startswith("source epyc12")
    src, bad = S.plan("epyc9", OT3, None, have, lambda h: 400, lambda h: "")
    assert src == "epyc10" and bad == []
    assert any("< 300" in b for b in S.plan("epyc9", OT3, None, have, lambda h: 120, lambda h: "")[1])
    assert any("already running" in b for b in S.plan("epyc9", OT3, None, have, lambda h: 400, lambda h: "123 docker load")[1])
    assert any("nothing to do" in b for b in S.plan("epyc10", OT3, None, have, lambda h: 400, lambda h: "")[1])
    assert any("no live host" in b for b in S.plan("epyc9", "x/y:z", None, have, lambda h: 400, lambda h: "")[1])


def test_sync_dry_prints_pipeline_and_never_runs(monkeypatch, capsys):
    S = _sync()
    monkeypatch.setattr(S, "lists", lambda h, t: t in LISTS.get(h, ()))
    monkeypatch.setattr(S, "free_gb", lambda h: 500.0)
    monkeypatch.setattr(S, "busy", lambda h: "")
    monkeypatch.setattr(S, "image_size_gb", lambda h, t: 1.6)
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(AssertionError("dry must not run")))
    assert S.main(["epyc9", OT3]) == 0
    out = capsys.readouterr().out
    assert "DRY" in out and "docker save" in out and "docker load" in out and "epyc10" in out


# ---- R58 item 5: id table ---------------------------------------------------------------------------------------------------------------------
TABLE = [
    {"family": "KV", "id": "ba2281ec34eb", "holds": {"epyc7": ["openroad/orfs:asap7lock-ot6"], "epyc8": ["openroad/orfs:kvlane-ba2281ec"]}},
    {"family": "S81 Codex", "id": "0ccf995aeaef", "holds": {"epyc10": ["openroad/orfs:asap7lock-ot6"]}},
]
OT6 = "openroad/orfs:asap7lock-ot6"


def test_same_tag_different_id_is_refused_negative_control():
    have = {"epyc7": {OT6: "ba2281ec34eb78cb"}, "epyc10": {OT6: "0ccf995aeaef0424"}, "epyc9": {OT6: "564af5a390ba03c1"}, "epyc8": {OT6: "bb6f6068fa3b5716"}}
    kept, miss = G.filter_hosts(list(have), [OT6], lister=lambda h: {OT6}, id_lister=have.get, table=TABLE)
    assert set(kept) == {"epyc7", "epyc10"}                     # epyc9 / epyc8 hold the same TAG with another id: refused
    assert "lists it only on" in miss["epyc9"][0]                 # not a table host of this tag: refused
    assert "lists it only on" in miss["epyc8"][0]                 # epyc8 is not a host of this tag in the table
    # the same tag on epyc7 carrying the OTHER family's id is refused too
    kept2, miss2 = G.filter_hosts(["epyc7"], [OT6], lister=lambda h: {OT6}, id_lister=lambda h: {OT6: "0ccf995aeaef0424"}, table=TABLE)
    assert kept2 == [] and "table expects ba2281ec34eb" in miss2["epyc7"][0]


def test_a_pinned_id_runs_only_on_a_host_that_holds_exactly_that_id():
    have = {"epyc7": {OT6: "ba2281ec34eb78cb"}, "epyc10": {OT6: "0ccf995aeaef0424"}}
    kept, miss = G.filter_hosts(["epyc7", "epyc10"], ["sha256:0ccf995aeaef0424"], lister=lambda h: set(), id_lister=have.get, table=[])
    assert kept == ["epyc10"] and "no image with that id" in miss["epyc7"][0]
    assert G.pinned_id("openroad/orfs:asap7lock-ot6") is None and G.pinned_id("ba2281ec34eb") == "ba2281ec34eb"


def test_tags_the_table_does_not_govern_stay_presence_only_and_no_table_changes_nothing():
    have = {"epyc7": {"openroad/orfs:asap7lock-ot3": "aaaaaaaaaaaa1"}, "epyc9": {"openroad/orfs:asap7lock-ot3": "bbbbbbbbbbbb2"}}
    kept, miss = G.filter_hosts(["epyc7", "epyc9"], ["openroad/orfs:asap7lock-ot3"], lister=lambda h: {"openroad/orfs:asap7lock-ot3"}, id_lister=have.get, table=TABLE)
    assert kept == ["epyc7", "epyc9"] and miss == {}
    kept, miss = G.filter_hosts(["epyc9"], [OT6], lister=lambda h: {OT6}, id_lister=lambda h: 1 / 0, table=[])      # empty table + no pin: id lister never called
    assert kept == ["epyc9"]


def test_find_images_reads_the_client_env_pin(monkeypatch):
    monkeypatch.setenv("OT_KIT_ORFS_IMAGE", "sha256:" + "0ccf995aeaef" + "0" * 52)
    assert any(G.pinned_id(i) for i in G.find_images(["true"]))


def test_unpinned_ot6_keeps_launching_on_fleet_accepted_hosts_but_a_pinned_job_does_not(monkeypatch):      # COORD 12-13
    table = TABLE + [{"family": "unpinned", "id": "bb6f6068fa3b", "accepted": "unpinned", "holds": {"epyc8": [OT6]}}]
    have = {"epyc7": {OT6: "ba2281ec34eb78cb"}, "epyc8": {OT6: "bb6f6068fa3b5716"}, "epyc9": {OT6: "564af5a390ba03c1"}}
    monkeypatch.delenv("OT_KIT_ORFS_IMAGE", raising=False)
    kept, _m = G.filter_hosts(["epyc7", "epyc8", "epyc9"], [OT6], lister=lambda h: {OT6}, id_lister=have.get, table=table)
    assert kept == ["epyc7", "epyc8"]                              # epyc9 is in no row at all: still refused
    monkeypatch.setenv("OT_KIT_ORFS_IMAGE", OT6)                  # the same tag, pinned: exact (pinned-family) rows only
    kept, miss = G.filter_hosts(["epyc7", "epyc8"], [OT6], lister=lambda h: {OT6}, id_lister=have.get, table=table)
    assert kept == ["epyc7"] and "lists it only on" in miss["epyc8"][0]      # pinned: the unpinned fleet-accepted row does not count


def test_resolved_ids_text_for_the_unit_env():
    have = {"epyc8": {OT6: "bb6f6068fa3b5716", "openroad/orfs:asap7lock": "16470cea1d346bfa"}}
    assert G.resolved_ids("epyc8", [OT6, "sha256:" + "a" * 12], id_lister=have.get) == OT6 + "=bb6f6068fa3b"
    assert G.resolved_ids("epyc8", ["x/y:z"], id_lister=lambda h: None) == ""

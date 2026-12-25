"""COORD-MOVE 12-06: one hub identity; intel2 is an ordinary build host when the hub is elsewhere"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_hub as H


def test_default_is_the_old_hub_and_it_is_a_build_host(monkeypatch):
    monkeypatch.delenv("OT_HUB_NAME", raising=False); monkeypatch.delenv("OT_BUILD_HOSTS", raising=False)
    assert H.name() == "intel2" and H.is_build_host()
    assert H.build_hosts() == ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
    assert H.client_hosts() == H.build_hosts()
    assert H.is_local("intel2") and H.is_local("localhost") and not H.is_local("epyc7")
    assert H.argv("intel2", "true") == ["bash", "-c", "true"]
    assert H.argv("epyc7", "true")[0] == "ssh" and H.argv("epyc7", "true")[-2:] == ["epyc7", "true"]


def test_hub_elsewhere_intel2_is_remote(monkeypatch):
    monkeypatch.setenv("OT_HUB_NAME", "rtx"); monkeypatch.delenv("OT_BUILD_HOSTS", raising=False)
    assert H.name() == "rtx" and not H.is_build_host()
    assert "intel2" in H.build_hosts() and "rtx" not in H.build_hosts()
    assert H.client_hosts() == H.build_hosts() + ["rtx"]
    assert not H.is_local("intel2") and H.is_local("rtx") and H.is_local("localhost")
    assert H.argv("intel2", "df")[0] == "ssh" and H.argv("rtx", "df") == ["bash", "-c", "df"]


def test_build_hosts_override_and_no_machine_file_in_tests(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_BUILD_HOSTS", "epyc7, epyc8 epyc7")
    assert H.build_hosts() == ["epyc7", "epyc8"]
    monkeypatch.delenv("OT_BUILD_HOSTS"); monkeypatch.delenv("OT_HUB_NAME", raising=False)
    (tmp_path / "name").write_text("rtx\n")
    monkeypatch.setattr(H, "CONF_DIR", str(tmp_path))
    assert H.name() == "intel2"                      # under pytest the file is not read
    monkeypatch.delenv("PYTEST_CURRENT_TEST")
    assert H.name() == "rtx"


def test_disk_rate_reaches_intel2_over_ssh_from_a_hub_elsewhere(monkeypatch):
    import disk_rate as D
    seen = []

    class R:
        returncode, stdout, stderr = 0, "", ""
    monkeypatch.setenv("OT_HUB_NAME", "rtx")
    D.sh_host("intel2", "df", run=lambda argv, **kw: seen.append(argv) or R())
    assert seen[-1][0] == "ssh" and seen[-1][-2:] == ["intel2", "df"]
    monkeypatch.setenv("OT_HUB_NAME", "intel2")
    D.sh_host("intel2", "df", run=lambda argv, **kw: seen.append(argv) or R())
    assert seen[-1] == ["bash", "-c", "df"]
    assert "intel2" in D.HOSTS and "intel1" not in D.HOSTS and "epyc2" not in D.HOSTS


def test_idle_fill_asks_the_old_hub_for_paths_and_never_runs_a_shell_item_on_a_coordination_hub(monkeypatch):
    import idle_fill as I
    import pytest

    class R:
        def __init__(self, rc, out):
            self.returncode, self.stdout, self.stderr = rc, out, ""
    monkeypatch.setenv("OT_HUB_NAME", "rtx")
    calls = []
    assert I.hub_exists("/srv/x y", run=lambda argv, **kw: calls.append(argv) or R(0, "Y\n")) is True
    assert calls[-1][0] == "ssh" and calls[-1][-2] == "intel2" and "'/srv/x y'" in calls[-1][-1]
    assert I.hub_exists("/srv/x", run=lambda argv, **kw: R(0, "N\n")) is False
    with pytest.raises(OSError):
        I.hub_exists("/srv/x", run=lambda argv, **kw: R(255, ""))
    a = I.argv_for({"kind": "replicate", "cmd": "echo hi"}, "epyc7")
    assert a[0] == "ssh" and a[-2:] == ["intel2", "echo hi"]
    monkeypatch.setenv("OT_HUB_NAME", "intel2")
    assert I.argv_for({"kind": "replicate", "cmd": "echo hi"}, "epyc7") == ["bash", "-c", "echo hi"]


def _reload_fls(monkeypatch, hub):
    monkeypatch.setenv("OT_HUB_NAME", hub)
    import fleet_live_sync as F
    return importlib.reload(F)


def test_fleet_live_sync_never_takes_this_machine_for_intel2(monkeypatch):
    """the catastrophic case: the hub elsewhere must ask intel2 over ssh and itself locally, under its own name"""
    calls = []

    class R:
        returncode, stdout = 0, "# host x 1 docker=none\n"
    F = _reload_fls(monkeypatch, "rtx")
    monkeypatch.setattr(F.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or R())
    assert F.HUB == "rtx" and F.HOSTS == ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3", "rtx"]
    F.export_host("intel2")
    assert calls[-1][0] == "ssh" and "intel2" in calls[-1]
    F.export_host("rtx")
    assert calls[-1] == ["python3", "-I", "-"]
    F.push("intel2", [("/tmp/a", ".local/state/ot-delete-guard/fleet_live.txt")])
    assert calls[-1][0] == "rsync" and calls[-1][-1] == "intel2:.local/state/ot-delete-guard/fleet_live.txt"
    F = _reload_fls(monkeypatch, "intel2")
    monkeypatch.setattr(F.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or R())
    assert F.HUB == "intel2" and F.HOSTS == ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]      # the old hub: unchanged
    F.export_host("intel2")
    assert calls[-1] == ["python3", "-I", "-"]


def test_fleet_live_merge_keeps_an_old_answer_of_a_machine_no_longer_asked(tmp_path, monkeypatch):
    F = _reload_fls(monkeypatch, "rtx")
    (tmp_path / "intel2.txt").write_text("# host tolerant-swine 100 docker=ok 3\n/srv/opentallas-scratch2/claude/A/x\n")
    (tmp_path / "rtx.txt").write_text("# host ubuntu 200 docker=none\n/srv/opentallas-scratch2/claude/B/y\n")
    text, ages = F.merge(str(tmp_path), now=1000)
    assert "/srv/opentallas-scratch2/claude/A/x" in text and "/srv/opentallas-scratch2/claude/B/y" in text
    assert set(ages) == {"intel2", "rtx"}

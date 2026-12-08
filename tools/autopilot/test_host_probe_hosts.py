import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import host_health as HH   # noqa: E402


def _setup(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_HOST_HEALTH_FILE", str(tmp_path / "hh.json"))
    monkeypatch.setenv("OT_HOST_DOWN_POST_S", "0")   # FLAP-GATE-1129 delays a HOST-DOWN post by 90 s; these tests are about probing, not the flap gate
    posts, now = [], [1000.0]
    HH.reset()
    monkeypatch.setattr(HH, "POST_FN", lambda lane, text: posts.append((lane, text)) or True)
    monkeypatch.setattr(HH, "CLOCK", lambda: now[0])
    return posts, now


def _fake(down, calls):
    def f(argv, **kw):
        calls.append(list(argv))
        h = HH.ssh_host(argv)
        if h in down[0]:
            return subprocess.CompletedProcess(argv, 255, "", f"ssh: connect to host {h} port 22: Connection timed out")
        return subprocess.CompletedProcess(argv, 0, "", "")
    return f


def test_list_is_epyc9_epyc10_epyc13():
    assert HH.HEALTH_PROBE_HOSTS == ["epyc9", "epyc10", "epyc13", "epyc14", "intel3"]


def test_down_posts_once_quiet_while_down_up_on_recovery(tmp_path, monkeypatch):
    posts, now = _setup(tmp_path, monkeypatch)
    calls, down = [], [{"epyc10"}]
    monkeypatch.setattr(subprocess, "run", _fake(down, calls))
    assert HH.probe_hosts() == ["epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
    assert len(calls) == 5 and all("ConnectTimeout=8" in c and c[-1] == "true" for c in calls)
    assert [t for _, t in posts if t.startswith("HOST-DOWN epyc10")] and len(posts) == 1
    # same tick again / a minute later: nothing probed (UP hosts memo), down host guarded -> quiet
    now[0] += 60; HH.MEM_DOWN.clear()
    HH.probe_hosts()
    assert len(calls) == 5 and len(posts) == 1
    # 301 s later: UP hosts probed again; the down host retried once, still down, no new post
    now[0] += 300; HH.MEM_DOWN.clear()
    HH.probe_hosts()
    assert len(calls) == 10 and len(posts) == 1
    # recovery on the next window
    now[0] += 301; HH.MEM_DOWN.clear(); down[0] = set()
    HH.probe_hosts()
    assert len(calls) == 15
    assert len(posts) == 2 and posts[1][1].startswith("HOST-UP epyc10 after ") and posts[1][0] == "HOST-WATCH"
    now[0] += 1; HH.MEM_DOWN.clear()
    HH.probe_hosts()
    assert len(calls) == 15 and len(posts) == 2


def test_custom_runner(tmp_path, monkeypatch):
    _setup(tmp_path, monkeypatch)
    seen = []
    assert HH.probe_hosts(["epyc10"], runner=lambda argv, **kw: seen.append(argv)) == ["epyc10"]
    assert seen[0][-2:] == ["epyc10", "true"]

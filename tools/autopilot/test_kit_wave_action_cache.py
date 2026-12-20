"""TOOL-CAS 11-29: kit_wave runs the front-end stages through tools/fleet/ot_action.py when the spec asks (action_cache); the wrapped command
is a plain shell line the existing ot-run argv carries, and a second attempt dir with the same inputs is served from the store."""
import os
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest

from test_kit_wave import KW


def test_action_cache_switch(monkeypatch):
    monkeypatch.delenv("OT_ACTION_CACHE", raising=False)
    assert KW.action_cache_on({})                                     # default on (COORD 506f8ff)
    monkeypatch.setenv("OT_ACTION_CACHE", "0")
    assert not KW.action_cache_on({})
    assert KW.action_cache_on({"action_cache": True})
    assert not KW.action_cache_on({"action_cache": False})
    monkeypatch.setenv("OT_ACTION_CACHE", "1")
    assert KW.action_cache_on({})
    assert not KW.action_cache_on({"action_cache": False})          # the spec field wins


def test_bundle_is_content_addressed():
    b, d = KW.ota_bundle()
    assert b and len(b) == 16 and all((d / n).is_file() for n in KW.OTA_TOOLS)
    assert KW.ota_tool_dir(b).endswith("/ot-action-" + b)


def test_action_mode_default_declared(monkeypatch):
    monkeypatch.delenv("OT_ACTION_MODE", raising=False)
    assert KW.action_mode({}) == "declared"
    assert KW.action_mode({"action_mode": "traced"}) == "traced"
    a = shlex.split(KW.ota_wrap({"src": "/srv/x/pub/tree"}, "gen", "/srv/x/w", "true", "/srv/x/pub/L", "b" * 16))
    assert "--declared" in a


@pytest.mark.parametrize("mode", ["declared", "traced"])
def test_cached_local_runtime_stages_only_required_inputs(mode):
    src, work = "/srv/x/tree", "/srv/x/attempt"
    rt, bind = "/srv/rt/dd297e399df5", "/srv/x/bind"
    sp = dict(src=src, tools_rt=rt, work=work, private=True, kind="type", action_mode=mode,
              kit_rtl={"bind_out": bind})
    launch = KW.sp_launch_path(sp)
    mirror = KW.rt_mirror_path(src, rt)
    seal = {"manifest_hash": "c" * 64}

    def stage(local, cmd):
        wrapped = KW.ota_wrap(sp, "kit_rtl", work, cmd, launch, "b" * 16, local_runtime=local)
        command = KW.rt_tree_cmd(sp, local_runtime=local) + wrapped
        args = KW.wave_stage_args(sp, work, command, (), event_env="", source_seal=seal)
        return shlex.split(wrapped), args

    command = f"cd {launch} && python3 tools/die_plan/bind.py kit-rtl --out {bind}"
    wrapped, args = stage(True, command)
    assert f"RTM={mirror}" not in wrapped and mirror not in wrapped and mirror not in args
    assert wrapped[wrapped.index("--sealed") + 1] == src
    assert f"RT={rt}" in wrapped and f"T={launch}" in wrapped and "RTSHA=dd297e399df5" in wrapped
    assert args == [v for path in (src, rt, launch, bind) for v in ("--stage", path)] + ["--no-spill"]
    if mode == "declared":
        assert wrapped[wrapped.index(rt) - 1] == "--immutable"
        assert wrapped[wrapped.index(launch) - 1] == "--input"
        assert wrapped[wrapped.index(bind) - 1] == "--input"

    for local, cmd in ((False, command), (True, f"cd {mirror} && true")):
        wrapped, args = stage(local, cmd)
        assert f"RTM={mirror}" in wrapped and mirror in args
        if mode == "declared":
            assert wrapped[wrapped.index(mirror) - 1] == "--immutable"


def test_wrap_names_roots_and_tokens():
    sp = {"src": "/srv/x/pub/tree", "tools_rt": "/srv/x/claude/rt/dd297e399df5", "action_mode": "traced"}
    w = KW.ota_wrap(sp, "preflight", "/srv/x/w", "cd /srv/x/pub/L && python3 tools/a.py 'q x'", "/srv/x/pub/L", "b" * 16,
                    tokens=(("PFO", "preflight.123.json"),))
    a = shlex.split(w)
    assert a[:3] == ["cd", "/srv/x/w", "&&"]
    assert "--root" in a and "T=/srv/x/pub/L" in a and "RT=/srv/x/claude/rt/dd297e399df5" in a
    assert "RTM=/srv/x/pub/rt_tools_launch/.rt/dd297e399df5" in a
    assert "RTSHA=dd297e399df5" in a and "PFO=preflight.123.json" in a
    assert a[-3:] == ["bash", "-c", "cd /srv/x/pub/L && python3 tools/a.py 'q x'"]
    # the die tree itself is never a relocatable root (its path is part of the key)
    assert "T=/srv/x/pub/tree" not in KW.ota_wrap(dict(sp), "gen", "/srv/x/w", "true", "/srv/x/pub/tree", "b" * 16)


def test_install_argv_hub_is_local(tmp_path, monkeypatch):
    b, d = KW.ota_bundle()
    monkeypatch.setattr(KW, "OTA_TOOL_ROOT", str(tmp_path / "tools"))
    argv = KW.ota_install_argv("localhost", "localhost", b, d)
    assert argv[0] == "bash" and subprocess.run(argv).returncode == 0
    assert all((tmp_path / "tools" / f"ot-action-{b}" / n).is_file() for n in KW.OTA_TOOLS)


@pytest.mark.skipif(not shutil.which("strace"), reason="strace not installed")
def test_wrapped_stage_hits_in_a_new_attempt_dir(tmp_path, monkeypatch):
    b, d = KW.ota_bundle()
    monkeypatch.setattr(KW, "OTA_TOOL_ROOT", str(tmp_path / "tools"))
    assert subprocess.run(KW.ota_install_argv("localhost", "localhost", b, d)).returncode == 0
    src = Path(tmp_path) / "src"
    src.mkdir()
    (src / "plan.json").write_text('{"v": 1}')
    env = dict(os.environ, OT_STORE=str(tmp_path / "store"), OT_ACTION_SANDBOX="off")
    outs = []
    for n in ("a1", "a2"):
        W = tmp_path / "runs" / n
        (W / "logs").mkdir(parents=True)
        cmd = f"cat {src}/plan.json > {W}/gen.txt && echo KIT {W}"
        line = KW.ota_wrap({"src": str(src)}, "gen", str(W), cmd, str(src), b)
        p = subprocess.run(["bash", "-c", line], capture_output=True, text=True, env=env)
        assert p.returncode == 0, p.stderr
        outs.append(p)
        assert (W / "gen.txt").read_text() == '{"v": 1}' and f"KIT {W}" in p.stdout
    assert "OT-ACTION STORED gen" in outs[0].stderr and "OT-ACTION HIT gen" in outs[1].stderr


def test_wrap_declared_mode_lists_inputs():
    sp = {"src": "/srv/x/pub/tree", "tools_rt": "/srv/x/claude/rt/dd297e399df5", "action_mode": "declared", "action_inputs": ["/srv/x/yosys"]}
    a = shlex.split(KW.ota_wrap(sp, "kit_rtl", "/srv/x/w", "true", "/srv/x/pub/L", "b" * 16))
    assert "--declared" in a and a[a.index("/srv/x/pub/L") - 1] == "--input"
    assert a[a.index("/srv/x/claude/rt/dd297e399df5") - 1] == "--immutable" and a[a.index("/srv/x/yosys") - 1] == "--input"
    assert "--declared" not in shlex.split(KW.ota_wrap({"src": "/srv/x/pub/tree", "action_mode": "traced"}, "gen", "/srv/x/w", "true", "/srv/x/pub/tree", "b" * 16))


def test_wrap_declared_mode_declares_bind_trees_and_snaps():
    sp = {"src": "/srv/x/pub/tree", "tools_rt": "/srv/x/claude/rt/dd297e399df5", "action_mode": "declared",
          "kit_rtl": {"bind_out": "/srv/x/pub/tree_postbind_1/_postbind/out"}}
    a = shlex.split(KW.ota_wrap(sp, "gen_lint", "/srv/opentallas-scratch2/w", "true", "/srv/x/pub/L", "b" * 16))
    for p in ("/srv/x/pub/tree_postbind_1/_postbind/out", "/srv/x/pub/tree_postbind_1/rtl"):
        assert a[a.index(p) - 1] == "--input"
    assert a[a.index("/srv/opentallas-scratch2/kit-store/snaps") - 1] == "--immutable"
    assert a[a.index("/srv/x/pub/tree_postbind_1/_postbind/out/provenance_bind.json") - 1] == "--refs"
    for n in ("asbuilt_sources.json", "bind.f"):
        assert a[a.index("/srv/x/pub/tree_postbind_1/_postbind/out/" + n) - 1] == "--ref-files"


def test_wrap_declared_staged_bind_declares_original_too():
    st = "/srv/opentallas-scratch2/kit-store/snaps/d19d/root/srv/x/pub/t_postbind_1/_postbind/out"
    sp = {"src": "/srv/x/pub/tree", "action_mode": "declared", "kit_rtl": {"bind_out": st}}
    a = shlex.split(KW.ota_wrap(sp, "kit_rtl", "/srv/opentallas-scratch2/w", "true", "/srv/x/pub/L", "b" * 16))
    for p in (st, "/srv/x/pub/t_postbind_1/_postbind/out", "/srv/x/pub/t_postbind_1/rtl"):
        assert a[a.index(p) - 1] == "--input"
    assert st.removesuffix("/_postbind/out") + "/rtl" not in a


def test_overlay_on_a_donor_host_is_identified_by_its_content():
    sp = {"type_overlay": "/srv/x/ovl.json", "hosts": ["g", "d1", "d2"], "gen_host": "g"}

    def fs(path, host):
        if host != "d2":
            raise subprocess.CalledProcessError(1, "sha256sum")
        return "a" * 64
    assert KW.donor_overlay_sha(sp, "g", "hub", file_sha=fs) == "a" * 64
    assert KW.donor_overlay_sha(sp, "g", "hub", file_sha=lambda p, h: "b" * 64) is None   # the gen host has it: read there
    assert KW.donor_overlay_sha(dict(sp, type_overlay_sha="c" * 64), "g", "hub", file_sha=fs) is None

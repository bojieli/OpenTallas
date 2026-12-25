"""GATE-REUSE 12-24: selrange_gate reuses a PASS only when the sha of ALL inputs is equal (same scheme as rtl_lint LINT-CACHE).
    python3 -m pytest -q tools/die_plan/test_selrange_cache.py       (a fake yosys: no real yosys needed)"""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import selrange_gate as G  # noqa: E402

FAKE = """#!/bin/sh
# fake yosys: counts runs; writes the -l log; a FAKE_FAIL file makes it report an out-of-range select
echo run >> "{count}"
while [ $# -gt 0 ]; do [ "$1" = -l ] && LOG="$2"; shift; done
: > "$LOG"
[ -f "{fail}" ] && echo "{kit}/rtl/demo.sv:1: Warning: Range [3:0] select out of bounds on signal \\`\\\\a': Setting 1 MSB bits to undef." >> "$LOG"
exit 0
"""


@pytest.fixture
def env(tmp_path, monkeypatch):
    kit = tmp_path / "kit"
    (kit / "rtl").mkdir(parents=True)
    (kit / "lib").mkdir()
    (kit / "lib" / "m.lib").write_text("cell (MAC) {}\n")
    (kit / "config.mk").write_text("export DESIGN_NAME = demo\nexport VERILOG_FILES = " + str(kit) + "/rtl/demo.sv\n"
                                   "export ADDITIONAL_LIBS = " + str(kit) + "/lib/m.lib\n")
    (kit / "rtl" / "demo.sv").write_text('`include "inc.svh"\nmodule demo; endmodule\n')
    (kit / "rtl" / "inc.svh").write_text("`define X 1\n")
    count, fail = tmp_path / "count", tmp_path / "fail"
    fake = tmp_path / "fake_yosys"
    fake.write_text(FAKE.format(count=count, kit=kit, fail=fail))
    fake.chmod(0o755)
    cache = tmp_path / "cache"
    cache.mkdir()
    monkeypatch.setenv(G.CACHE_ENV, str(cache))
    monkeypatch.delenv("OT_SELRANGE_CACHE_HOST", raising=False)
    monkeypatch.delenv("OT_RTL_LINT_CACHE", raising=False)

    class E:
        pass
    e = E()
    e.kit, e.fake, e.cache, e.count, e.fail = kit, fake, cache, count, fail
    e.runs = lambda: len(count.read_text().split()) if count.exists() else 0

    def go():
        rc = G.main([str(kit), "--yosys", str(fake)])
        return rc, json.loads((kit / "selrange.json").read_text())
    e.go = go
    return e


def test_off_by_default(env, monkeypatch):
    monkeypatch.delenv(G.CACHE_ENV)
    assert env.go()[1].get("selrange_cache") is None and env.go()[1].get("selrange_cache") is None
    assert env.runs() == 2


def test_pass_stored_then_reused_with_one_line(env, capsys):
    rc, first = env.go()
    assert rc == 0 and first["selrange_cache"]["status"] == "STORED" and env.runs() == 1
    assert "SELRANGE-REUSED" not in capsys.readouterr().out
    rc, second = env.go()
    out = capsys.readouterr().out
    key = first["selrange_cache"]["key"]
    assert rc == 0 and env.runs() == 1, "reused: yosys did not run again"
    lines = [ln for ln in out.splitlines() if ln.startswith("SELRANGE-REUSED")]
    assert lines == [f"SELRANGE-REUSED {key[:12]} {env.cache / key[:2] / key}"], out
    assert "SELRANGE PASS" in out and second["selrange_cache"]["status"] == "REUSED" and second["verdict"] == "PASS"


@pytest.mark.parametrize("victim,new", [("rtl/demo.sv", '`include "inc.svh"\nmodule demo; endmodule \n'),
                                        ("rtl/inc.svh", "`define X 2\n"), ("lib/m.lib", "cell (MAC2) {}\n"),
                                        ("lib/m.lib", "cell (MAC) { area : 2; }\n")])   # same cell names, other bytes: still a run
def test_one_changed_byte_runs_again(env, victim, new):
    env.go()
    (env.kit / victim).write_text(new)
    assert env.go()[1]["selrange_cache"]["status"] == "STORED" and env.runs() == 2


def test_unrelated_sibling_file_in_include_dir_also_keys(env):
    env.go()
    (env.kit / "rtl" / "other.svh").write_text("// new\n")      # `include would resolve in this dir: never reused
    assert env.go()[1]["selrange_cache"]["status"] == "STORED" and env.runs() == 2


def test_define_change_runs_again(env):
    env.go()
    cfg = env.kit / "config.mk"
    cfg.write_text(cfg.read_text() + "export VERILOG_DEFINES = -DNARROW\n")
    assert env.go()[1]["selrange_cache"]["status"] == "STORED" and env.runs() == 2


def test_tool_version_change_runs_again(env):
    env.go()
    env.fake.write_text(env.fake.read_text() + "# another yosys build\n")
    assert env.go()[1]["selrange_cache"]["status"] == "STORED" and env.runs() == 2


def test_gate_script_change_runs_again(env, monkeypatch, tmp_path):
    env.go()
    other = tmp_path / "other_gate.py"
    other.write_text("# another version\n")
    (tmp_path / "rtl_lint.py").write_text(Path(G.__file__).with_name("rtl_lint.py").read_text())   # the sibling helpers
    monkeypatch.setattr(G, "__file__", str(other))
    assert env.go()[1]["selrange_cache"]["status"] == "STORED" and env.runs() == 2


def test_fail_is_never_stored(env):
    env.fail.write_text("")
    rc, r = env.go()
    assert rc == 1 and r["verdict"] == "FAIL" and "only a PASS" in r["selrange_cache"]["reason"]
    assert not list(env.cache.rglob("entry.json"))
    env.fail.unlink()
    assert env.go()[1]["selrange_cache"]["status"] == "STORED" and env.runs() == 2


def test_fail_record_in_the_cache_is_not_reused(env):
    key = env.go()[1]["selrange_cache"]["key"]
    d = env.cache / key[:2] / key
    raw = json.dumps(dict(verdict="FAIL", top="demo", hits=[], errors=[])).encode()
    (d / "log.txt").write_bytes(raw)                 # a self-consistent entry whose record is a FAIL
    meta = json.loads((d / "entry.json").read_text())
    meta.update(log_sha256=hashlib.sha256(raw).hexdigest(), log_bytes=len(raw))
    (d / "entry.json").write_text(json.dumps(meta))
    rc, r = env.go()
    assert env.runs() == 2 and rc == 0 and r["verdict"] == "PASS"


def test_rc_nonzero_entry_is_not_reused(env):
    key = env.go()[1]["selrange_cache"]["key"]
    f = env.cache / key[:2] / key / "entry.json"
    meta = json.loads(f.read_text())
    meta["rc"] = 1
    f.write_text(json.dumps(meta))
    env.go()
    assert env.runs() == 2


@pytest.mark.parametrize("victim", ["log.txt", "entry.json"])
def test_truncated_entry_runs_again(env, victim):
    key = env.go()[1]["selrange_cache"]["key"]
    f = env.cache / key[:2] / key / victim
    f.write_bytes(f.read_bytes()[:-5])
    assert env.go()[1]["selrange_cache"]["status"] == "STORED" and env.runs() == 2
    assert env.go()[1]["selrange_cache"]["status"] == "REUSED"


def test_missing_rtl_lint_helpers_means_full_run(env, monkeypatch):
    monkeypatch.setattr(G, "_load_lint_helpers", lambda: (_ for _ in ()).throw(RuntimeError("gone")))
    env.go()
    r = env.go()[1]
    assert r["selrange_cache"]["status"] == "RUN" and env.runs() == 2


def test_run_kit_mounts_the_selrange_cache():
    import gen_phys
    rk = gen_phys.RUN_KIT
    assert "OT_SELRANGE_CACHE=${OT_SELRANGE_CACHE-/srv/opentallas-scratch2/claude/selrange-cache}" in rk
    assert ':/selrangecache -e OT_SELRANGE_CACHE=/selrangecache' in rk and 'LINTC+=(' in rk


def test_old_kit_uses_a_subdir_of_the_lint_cache_when_the_env_is_unset(env, monkeypatch, capsys):
    monkeypatch.delenv(G.CACHE_ENV)
    monkeypatch.setenv("OT_RTL_LINT_CACHE", str(env.cache))
    monkeypatch.setenv("OT_RTL_LINT_CACHE_HOST", "/host/lint-cache")
    key = env.go()[1]["selrange_cache"]["key"]
    assert (env.cache / "selrange" / key[:2] / key / "entry.json").is_file()
    capsys.readouterr()
    env.go()
    assert f"SELRANGE-REUSED {key[:12]} /host/lint-cache/selrange/{key[:2]}/{key}" in capsys.readouterr().out
    assert env.runs() == 1
    monkeypatch.setenv(G.CACHE_ENV, "")                 # set but empty = off, whatever the lint cache says
    assert env.go()[1].get("selrange_cache") is None and env.runs() == 2

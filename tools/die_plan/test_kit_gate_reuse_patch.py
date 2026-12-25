"""kit_gate_reuse_patch: refresh only rtl_lint.py / selrange_gate.py of a copied kit, dry run by default, seed only what is provable."""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_gate_reuse_patch as P  # noqa: E402
import rtl_lint  # noqa: E402
import selrange_gate as G  # noqa: E402
from test_rtl_lint_cache import FAKE as LINT_FAKE  # noqa: E402
from test_selrange_cache import FAKE as SEL_FAKE  # noqa: E402

OLD_GATE = subprocess.run(["git", "-C", str(HERE), "show", "origin/main:tools/die_plan/selrange_gate.py"], capture_output=True, text=True).stdout


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    (k / "rtl").mkdir(parents=True)
    (k / "config.mk").write_text(f"export DESIGN_NAME = demo\nexport VERILOG_FILES = {k}/rtl/demo.sv\n")
    (k / "rtl" / "demo.sv").write_text("module demo; endmodule\n")
    (k / "run_kit.sh").write_text('docker run -v "$K":/work "${LINTC[@]}" -v $X:/lintcache img\n')
    (k / "rtl_lint.py").write_text("# old lint\n")
    (k / "selrange_gate.py").write_text(OLD_GATE or "# old gate\n")
    (k / "other.py").write_text("# untouched\n")
    return k


def test_dry_run_is_default_and_writes_nothing(kit, capsys):
    before = {p.name: p.read_bytes() for p in kit.iterdir() if p.is_file()}
    assert P.main([str(kit)]) == 0
    assert {p.name: p.read_bytes() for p in kit.iterdir() if p.is_file()} == before
    out = capsys.readouterr().out
    assert "DRY-RUN rtl_lint.py: replace" in out and "dry run: nothing written" in out


def test_apply_replaces_only_the_two_files_with_backups(kit):
    other = (kit / "other.py").read_bytes()
    assert P.main([str(kit), "--apply"]) == 0
    for f in P.FILES:
        assert P.sha(kit / f) == P.sha(HERE / f)
        assert (kit / (f + ".orig")).is_file()
    assert (kit / "rtl_lint.py.orig").read_text() == "# old lint\n" and (kit / "other.py").read_bytes() == other
    assert sorted(p.name for p in kit.iterdir()) == sorted(["config.mk", "rtl", "run_kit.sh", "other.py", "rtl_lint.py", "selrange_gate.py",
                                                            "rtl_lint.py.orig", "selrange_gate.py.orig"])
    assert P.main([str(kit), "--apply"]) == 0           # idempotent: nothing to replace, no second backup
    assert not (kit / "rtl_lint.py.orig.1").exists()


def test_backup_is_never_overwritten(kit):
    (kit / "rtl_lint.py.orig").write_text("# first backup\n")
    P.main([str(kit), "--apply"])
    assert (kit / "rtl_lint.py.orig").read_text() == "# first backup\n" and (kit / "rtl_lint.py.orig.1").read_text() == "# old lint\n"


def test_refuses_a_kit_without_the_lintcache_mount(kit, capsys):
    (kit / "run_kit.sh").write_text("docker run -v $K:/work img\n")
    assert P.main([str(kit), "--apply"]) == 2
    assert (kit / "rtl_lint.py").read_text() == "# old lint\n" and "does not mount /lintcache" in capsys.readouterr().out


def test_refuses_a_non_kit_and_a_wrong_sha(kit, tmp_path):
    assert P.main([str(tmp_path)]) == 2
    assert P.main([str(kit), "--apply", "--expect-sha", "rtl_lint.py=" + "0" * 64]) == 2
    assert (kit / "rtl_lint.py").read_text() == "# old lint\n"


def test_seed_needs_apply_and_the_yosys_sha(kit):
    assert P.main([str(kit), "--seed"]) == 2


def _yosys(tmp_path, text):
    f = tmp_path / "fake_yosys"
    f.write_text(text)
    f.chmod(0o755)
    return f


def test_seed_selrange_then_the_gate_reuses_it(kit, tmp_path, monkeypatch, capsys):
    count, fail = tmp_path / "count", tmp_path / "nofail"
    fake = _yosys(tmp_path, SEL_FAKE.format(count=count, kit=kit, fail=fail))
    monkeypatch.delenv("OT_SELRANGE_CACHE", raising=False)
    monkeypatch.delenv("OT_RTL_LINT_CACHE", raising=False)
    # the kit's earlier PASS (written by the OLD gate = no cache)
    old = G.run("demo", [str(kit / "rtl" / "demo.sv")], yosys=str(fake))
    (kit / "selrange.json").write_text(json.dumps(old))
    time.sleep(0.02)
    cache = tmp_path / "lc"
    cache.mkdir()
    rc = P.main([str(kit), "--apply", "--seed", "--yosys-sha256", P.sha(fake), "--cwd", os.getcwd(), "--kit-mount", str(kit),
                 "--cache-dir", str(cache)])
    out = capsys.readouterr().out
    assert rc == 0 and "SEEDED selrange" in out, out
    runs = len(count.read_text().split())
    monkeypatch.setenv("OT_RTL_LINT_CACHE", str(cache))          # an old kit: only the lint cache is mounted
    capsys.readouterr()
    assert G.main([str(kit), "--yosys", str(fake)]) == 0
    assert "SELRANGE-REUSED" in capsys.readouterr().out and len(count.read_text().split()) == runs


def test_seed_selrange_refused_when_an_input_is_newer_or_record_is_not_pass(kit, tmp_path, capsys):
    fake = _yosys(tmp_path, "#!/bin/sh\n")
    (kit / "selrange.json").write_text(json.dumps(dict(verdict="FAIL")))
    cache = tmp_path / "lc"
    cache.mkdir()
    args = [str(kit), "--apply", "--seed", "--yosys-sha256", P.sha(fake), "--cache-dir", str(cache)]
    P.main(args)
    assert "not seeded (selrange): selrange.json verdict FAIL" in capsys.readouterr().out
    (kit / "selrange.json").write_text(json.dumps(dict(verdict="PASS")))
    os.utime(kit / "rtl" / "demo.sv", (time.time() + 100, time.time() + 100))
    shutil.copyfile(HERE / "selrange_gate.py", kit / "selrange_gate.py")     # (already refreshed: old == new gate)
    P.main(args)
    assert "newer than selrange.json" in capsys.readouterr().out
    assert not list(cache.rglob("entry.json"))


def test_seed_selrange_refused_when_the_old_gate_logic_differs(kit, tmp_path, capsys):
    fake = _yosys(tmp_path, "#!/bin/sh\n")
    (kit / "selrange.json").write_text(json.dumps(dict(verdict="PASS")))
    (kit / "selrange_gate.py").write_text(OLD_GATE.replace('"FAIL" if bad else "PASS"', '"PASS"'))
    cache = tmp_path / "lc"
    cache.mkdir()
    P.main([str(kit), "--apply", "--seed", "--yosys-sha256", P.sha(fake), "--cache-dir", str(cache)])
    assert "old gate differs from the new one in ['run']" in capsys.readouterr().out and not list(cache.rglob("entry.json"))


def test_seed_lint_from_the_kit_record_then_the_lint_reuses_it(kit, tmp_path, monkeypatch, capsys):
    count, rc = tmp_path / "lcount", tmp_path / "rc"
    fake = _yosys(tmp_path, LINT_FAKE.format(count=count, kit=kit, rc=rc))
    monkeypatch.delenv(rtl_lint.CACHE_ENV, raising=False)
    (kit / "config.mk").write_text(f"export DESIGN_NAME = demo\nexport VERILOG_FILES = /work/rtl/demo.sv\n")
    (kit / "rtl" / "demo.sv").write_text("module demo; endmodule\n")
    rtl_lint.run(kit, str(fake))                                  # the kit's earlier, uncached PASS
    assert json.loads((kit / "rtl_lint.json").read_text())["verdict"] == "PASS"
    time.sleep(0.02)
    cache = tmp_path / "lc"
    cache.mkdir()
    code = P.main([str(kit), "--apply", "--seed", "--yosys-sha256", P.sha(fake), "--cwd", os.getcwd(), "--cache-dir", str(cache)])
    out = capsys.readouterr().out
    assert code == 0 and "SEEDED lint" in out, out
    runs = len(count.read_text().split())
    monkeypatch.setenv(rtl_lint.CACHE_ENV, str(cache))
    capsys.readouterr()
    rtl_lint.run(kit, str(fake))
    assert "LINT-REUSED" in capsys.readouterr().out and len(count.read_text().split()) == runs
    # another yosys binary = another key = a full run
    fake.write_text(fake.read_text() + "# other build\n")
    rtl_lint.run(kit, str(fake))
    assert len(count.read_text().split()) == runs + 1


def test_seed_lint_refused_when_the_kit_script_is_not_what_the_new_lint_writes(kit, tmp_path, monkeypatch, capsys):
    fake = _yosys(tmp_path, LINT_FAKE.format(count=tmp_path / "c", kit=kit, rc=tmp_path / "rc"))
    monkeypatch.delenv(rtl_lint.CACHE_ENV, raising=False)
    (kit / "config.mk").write_text("export DESIGN_NAME = demo\nexport VERILOG_FILES = /work/rtl/demo.sv\n")
    rtl_lint.run(kit, str(fake))
    (kit / "rtl_lint.ys").write_text((kit / "rtl_lint.ys").read_text() + "# an extra old-version step\n")
    time.sleep(0.02)
    cache = tmp_path / "lc"
    cache.mkdir()
    P.main([str(kit), "--apply", "--seed", "--yosys-sha256", P.sha(fake), "--cwd", os.getcwd(), "--cache-dir", str(cache)])
    assert "not seeded (lint): the yosys script the new rtl_lint.py writes differs" in capsys.readouterr().out
    assert not list(cache.rglob("entry.json"))

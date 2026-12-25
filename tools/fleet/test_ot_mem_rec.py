import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pytest
import ot_mem_rec as M


@pytest.fixture(autouse=True)
def _no_real_docker(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "DOCKER_CGROUP", str(tmp_path / "no-docker-cgroup"))
    monkeypatch.setattr(M, "_CT_UNIT", {})


def scope(root, unit, cur, peak):
    d = root / f"{unit}.scope"; d.mkdir(parents=True)
    (d / "memory.current").write_text(str(cur << 20) + "\n"); (d / "memory.peak").write_text(str(peak << 20) + "\n")


def test_one_line_per_job_scope_with_class_and_ask(tmp_path):
    cg = tmp_path / "cg"; cg.mkdir()
    scope(cg, "oth-ubuntu-1-100", 1500, 2000); scope(cg, "oth-ubuntu-2-200", 30, 31); scope(cg, "other-thing", 5, 5)
    led = tmp_path / "ledger.tsv"; led.write_text("1\toth-ubuntu-1-100\t128\ta5d.sh:x\tdie\t99\n")
    n = M.once(str(tmp_path / "o"), str(cg), str(led), now=1_800_000_000)
    lines = next((tmp_path / "o").glob("mem-*.tsv")).read_text().splitlines()
    assert n == 2 and len(lines) == 2
    f = lines[0].split("\t")
    assert f[1:6] == ["oth-ubuntu-1-100", "die", "128", "1500", "2000"] and f[7] == "a5d.sh:x" and lines[1].split("\t")[2] == "-"


def test_old_job_line_far_back_in_a_big_ledger_is_found(tmp_path):
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-old", 1, 1)
    led = tmp_path / "l.tsv"; led.write_text("1\toth-old\t8\tx.sh:t\tordinary\t9\n" + "2\toth-z\t1\ty\tordinary\t9\n" * 100000)
    M.once(str(tmp_path / "o"), str(cg), str(led), now=1_800_000_000)
    assert next((tmp_path / "o").glob("mem-*.tsv")).read_text().split("\t")[2] == "ordinary"


def test_daily_file_name_and_appends(tmp_path):
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-a", 1, 1)
    M.once(str(tmp_path / "o"), str(cg), str(tmp_path / "none"), now=1_800_000_000)
    M.once(str(tmp_path / "o"), str(cg), str(tmp_path / "none"), now=1_800_000_030)
    M.once(str(tmp_path / "o"), str(cg), str(tmp_path / "none"), now=1_800_000_000 + 86400)
    names = sorted(p.name for p in (tmp_path / "o").glob("mem-*.tsv"))
    assert len(names) == 2 and len((tmp_path / "o" / names[0]).read_text().splitlines()) == 2


def test_oldest_days_go_first_when_over_the_cap(tmp_path):
    o = tmp_path / "o"; o.mkdir()
    for d in ("20261201", "20261202", "20261203"):
        (o / f"mem-{d}.tsv").write_bytes(b"x" * (400 << 10))
    M.rotate(str(o), 0.5)
    assert sorted(p.name for p in o.glob("mem-*.tsv")) == ["mem-20261203.tsv"]


def test_it_never_writes_into_the_cgroup(tmp_path):
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-a", 1, 1)
    before = sorted(str(p) for p in cg.rglob("*"))
    M.once(str(tmp_path / "o"), str(cg), str(tmp_path / "none"))
    assert sorted(str(p) for p in cg.rglob("*")) == before and (cg / "oth-a.scope/memory.current").read_text() == str(1 << 20) + "\n"


def test_scope_without_a_readable_memory_current_is_skipped(tmp_path):
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-a", 1, 1); (cg / "oth-b.scope").mkdir()
    assert M.once(str(tmp_path / "o"), str(cg), str(tmp_path / "none")) == 1


def test_once_applies_the_size_cap(tmp_path):
    o = tmp_path / "o"; o.mkdir()
    (o / "mem-20200101.tsv").write_bytes(b"x" * (600 << 10))
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-a", 1, 1)
    M.once(str(o), str(cg), str(tmp_path / "none"), max_mb=0.5)
    assert not (o / "mem-20200101.tsv").exists()


CID = "ab" * 32


def ct_scope(root, cid, cur_mb):
    d = root / f"docker-{cid}.scope"; d.mkdir(parents=True)
    (d / "memory.current").write_text(str(cur_mb << 20) + "\n")


def fake_inspect(monkeypatch, labels, calls=None):
    def run(cmd, **kw):
        if calls is not None:
            calls.append(cmd)
        assert cmd[:2] == ["docker", "inspect"] and kw.get("timeout") == 3 and 'Labels "ot.unit"' in cmd[3]
        v = labels.get(cmd[-1])
        return type("R", (), {"returncode": 0 if v is not None else 1, "stdout": (v or "") + "\n"})()
    monkeypatch.setattr(M.subprocess, "run", run)


def test_a_container_holding_90gb_shows_90gb_while_its_scope_shows_0_3gb(tmp_path, monkeypatch):
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-ubuntu-1-100", 300, 310)
    dk = tmp_path / "dk"; ct_scope(dk, CID, 92160); ct_scope(dk, "cd" * 32, 5000)
    fake_inspect(monkeypatch, {CID: "oth-ubuntu-1-100", "cd" * 32: "not-ours"})
    M.once(str(tmp_path / "o"), str(cg), str(tmp_path / "none"), now=1_800_000_000, docker_cgroup=str(dk))
    f = next((tmp_path / "o").glob("mem-*.tsv")).read_text().rstrip("\n").split("\t")
    assert f[4] == "300" and len(f) == 9 and f[8] == "92160" and f[7] == "-"


def test_no_container_or_failed_lookup_keeps_the_old_line_with_a_dash(tmp_path, monkeypatch):
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-a", 1, 1)
    dk = tmp_path / "dk"; ct_scope(dk, CID, 4096)
    fake_inspect(monkeypatch, {})
    M.once(str(tmp_path / "o"), str(cg), str(tmp_path / "none"), now=1_800_000_000, docker_cgroup=str(dk))
    f = next((tmp_path / "o").glob("mem-*.tsv")).read_text().rstrip("\n").split("\t")
    assert f[:2] == ["1800000000", "oth-a"] and f[4] == "1" and f[8] == "-"
    def boom(*a, **k): raise OSError("no docker")
    monkeypatch.setattr(M.subprocess, "run", boom); monkeypatch.setattr(M, "_CT_UNIT", {})
    assert M.container_mem_mb(str(dk), 1_800_000_000) == {}


def test_two_containers_of_one_unit_add_up_and_the_label_is_asked_once(tmp_path, monkeypatch):
    dk = tmp_path / "dk"; ct_scope(dk, CID, 100); ct_scope(dk, "ef" * 32, 50)
    calls = []; fake_inspect(monkeypatch, {CID: "oth-u-1-2", "ef" * 32: "oth-u-1-2"}, calls)
    assert M.container_mem_mb(str(dk), 1_800_000_000) == {"oth-u-1-2": 150} and len(calls) == 2
    assert M.container_mem_mb(str(dk), 1_800_000_030) == {"oth-u-1-2": 150} and len(calls) == 2


def test_the_old_fields_keep_their_place(tmp_path):
    cg = tmp_path / "cg"; cg.mkdir(); scope(cg, "oth-ubuntu-1-100", 1500, 2000)
    led = tmp_path / "ledger.tsv"; led.write_text("1\toth-ubuntu-1-100\t128\ta5d.sh:x\tdie\t99\n")
    M.once(str(tmp_path / "o"), str(cg), str(led), now=1_800_000_000)
    f = next((tmp_path / "o").glob("mem-*.tsv")).read_text().rstrip("\n").split("\t")
    assert f[1:6] == ["oth-ubuntu-1-100", "die", "128", "1500", "2000"] and f[7] == "a5d.sh:x" and f[8] == "-"


def run_stub(monkeypatch, rc=0, out="", calls=None, exc=None):
    def run(cmd, **kw):
        if calls is not None:
            calls.append(cmd)
        if exc:
            raise exc
        return type("R", (), {"returncode": rc, "stdout": out + "\n"})()
    monkeypatch.setattr(M.subprocess, "run", run)


@pytest.mark.parametrize("label,want", [("oth-ubuntu-1-2", "oth-ubuntu-1-2"), ("not-ours", ""), ("xoth-a", ""), ("oth-a b", ""), ("oth-a/b", ""), ("", ""), ("<no value>", "")])
def test_label_validation(monkeypatch, label, want):
    run_stub(monkeypatch, 0, label)
    assert M.container_unit("11" * 32, 1000.0) == want


def test_a_nonzero_docker_rc_is_not_attributed_even_with_a_valid_label(monkeypatch):
    run_stub(monkeypatch, 1, "oth-ubuntu-1-2")
    assert M.container_unit("22" * 32, 1000.0) == ""


@pytest.mark.parametrize("exc", [M.subprocess.TimeoutExpired("docker", 3), OSError("x"), ValueError("y")])
def test_lookup_exceptions_are_swallowed(monkeypatch, exc):
    run_stub(monkeypatch, exc=exc)
    assert M.container_unit("33" * 32, 1000.0) == ""


def test_cache_window_exact(monkeypatch):
    calls = []; run_stub(monkeypatch, 1, "", calls)
    M.container_unit("44" * 32, 1000.0); M.container_unit("44" * 32, 1059.0); assert len(calls) == 1      # failed lookup: not retried inside 60 s
    M.container_unit("44" * 32, 1061.0); assert len(calls) == 2                                          # retried after 60 s
    calls.clear(); run_stub(monkeypatch, 0, "oth-a", calls)
    M.container_unit("55" * 32, 1000.0); M.container_unit("55" * 32, 9e9); assert len(calls) == 1        # a hit is never asked again


def test_only_64_hex_docker_scopes_count(tmp_path, monkeypatch):
    dk = tmp_path / "dk"; ct_scope(dk, CID, 10); ct_scope(dk, "ab" * 31, 20); ct_scope(dk, "zz" * 32, 30); ct_scope(dk, "ab" * 32 + "c", 40)
    fake_inspect(monkeypatch, {CID: "oth-u", "ab" * 31: "oth-u", "zz" * 32: "oth-u", "ab" * 32 + "c": "oth-u"})
    assert M.container_mem_mb(str(dk), 1000.0) == {"oth-u": 10}


def test_default_docker_cgroup_and_cli_flag(tmp_path, monkeypatch):
    monkeypatch.undo()                                  # drop the autouse stub: the real default is under test
    assert M.DOCKER_CGROUP == "/sys/fs/cgroup/system.slice"
    seen = {}
    monkeypatch.setattr(M, "once", lambda *a, **k: seen.update(k) or 0)
    assert M.main(["--once", "--dir", str(tmp_path), "--docker-cgroup", "/x/y"]) == 0 and seen["docker_cgroup"] == "/x/y"

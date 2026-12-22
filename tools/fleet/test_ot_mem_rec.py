import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_mem_rec as M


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

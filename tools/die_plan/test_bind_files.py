"""BIND-ZST 12-25: asbuilt.json / bind_sinks.json are read plain, as .zst or as .gz; a missing or damaged file is an error, never a skipped check."""
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import bind  # noqa: E402
import bind_files as BF  # noqa: E402
import bind_rowcheck as RC  # noqa: E402
import bind_sink_sidecar as BS  # noqa: E402

pytestmark = pytest.mark.skipif(not shutil.which("zstd"), reason="no zstd")
DOC = {"modules": {"top": {"cells": {}, "ports": {}, "x": list(range(3000))}}}
TXT = json.dumps(DOC)


def put(d, form, text=TXT, name="asbuilt.json", cut=False):
    p = d / (name + {"plain": "", "zst": ".zst", "gz": ".gz"}[form])
    b = text.encode()
    b = subprocess.run(["zstd", "-qc"], input=b, stdout=subprocess.PIPE, check=True).stdout if form == "zst" else gzip.compress(b) if form == "gz" else b
    p.write_bytes(b[:len(b) // 2] if cut else b)
    return p


@pytest.mark.parametrize("form", ["plain", "zst", "gz"])
def test_every_form_gives_the_same_content_sha_and_path(tmp_path, form):
    put(tmp_path, form)
    p = tmp_path / "asbuilt.json"
    assert BF.exists(p) and BF.load(p) == DOC and BF.load(p, None) == DOC
    assert BF.sha256(p) == hashlib.sha256(TXT.encode()).hexdigest()
    q = BF.plain(p)
    assert q.read_text() == TXT and q.name == "asbuilt.json" and (q == p) == (form == "plain")
    assert len(list(tmp_path.iterdir())) == 1                       # nothing is written into the bind folder
    assert bind.load_asbuilt_netlist(tmp_path) == DOC


def test_missing_is_an_error_and_none_only_on_request(tmp_path):
    p = tmp_path / "asbuilt.json"
    assert not BF.exists(p) and BF.load(p, None) is None
    for f in (BF.load, BF.open_bytes, BF.sha256, BF.plain):
        with pytest.raises(FileNotFoundError):
            f(p)
    with pytest.raises(bind.BindError, match="no asbuilt.json"):
        bind.load_asbuilt_netlist(tmp_path)


@pytest.mark.parametrize("form", ["plain", "zst", "gz"])
def test_a_linked_file_reads_like_the_file(tmp_path, form):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    f = put(tmp_path / "a", form)
    (tmp_path / "b" / f.name).symlink_to(f)
    assert BF.load(tmp_path / "b" / "asbuilt.json") == DOC


def test_a_dangling_link_is_not_an_absent_file(tmp_path):
    (tmp_path / "asbuilt.json").symlink_to(tmp_path / "gone.json")
    with pytest.raises(FileNotFoundError, match="link to a missing file"):
        BF.exists(tmp_path / "asbuilt.json")


@pytest.mark.parametrize("form", ["plain", "zst", "gz"])
def test_a_damaged_file_alone_is_an_error_for_every_reader(tmp_path, form):
    put(tmp_path, form, cut=True)
    p = tmp_path / "asbuilt.json"
    for f in (BF.load, lambda x: BF.load(x, None), BF.sha256, BF.plain, lambda x: BF.open_bytes(x).read()):
        with pytest.raises(ValueError):
            f(p)
    with pytest.raises(bind.BindError, match="cannot be read"):
        bind.load_asbuilt_netlist(tmp_path)


@pytest.mark.parametrize("bad", ["cut", "empty", "middle"])
def test_both_forms_the_plain_file_wins_unless_damaged(tmp_path, bad, capfd):
    other = {"modules": {"from_zst": {}}}
    put(tmp_path, "zst", json.dumps(other))
    p = put(tmp_path, "plain")
    assert BF.load(p) == DOC and "damaged" not in capfd.readouterr().err
    p.write_text({"cut": TXT[:500], "empty": "", "middle": TXT[:500] + "#" + TXT[501:]}[bad])
    assert BF.load(p) == other
    assert "damaged, reading" in capfd.readouterr().err


def test_no_zstd_program_stops_with_the_reason(tmp_path, monkeypatch):
    put(tmp_path, "zst")
    monkeypatch.setattr(BF.shutil, "which", lambda n: None)
    with pytest.raises(RuntimeError, match="zstd program is missing"):
        BF.load(tmp_path / "asbuilt.json")


def test_a_file_written_anew_retires_the_packed_older_one(tmp_path):
    put(tmp_path, "zst", '{"old": 1}')
    p = put(tmp_path, "plain")
    BF.supersede(p)
    assert [q.name for q in BF.forms(p)] == ["asbuilt.json"] and (tmp_path / "asbuilt.json.zst.superseded").is_file()


def test_the_unpacked_copy_goes_when_the_process_ends(tmp_path):
    put(tmp_path, "zst")
    r = subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, {str(HERE)!r}); import bind_files as B; print(B.plain({str(tmp_path / 'asbuilt.json')!r}))"],
                       capture_output=True, text=True, check=True)
    assert r.stdout.strip().endswith("asbuilt.json") and not os.path.exists(r.stdout.strip())


def test_shell_use(tmp_path):
    put(tmp_path, "zst")
    run = lambda *a: subprocess.run([sys.executable, "-I", str(HERE / "bind_files.py"), *a], capture_output=True, text=True)
    p = str(tmp_path / "asbuilt.json")
    assert run("cat", p).stdout == TXT and run("exists", p).returncode == 0 and run("exists", p + "x").returncode == 1 and run("cat", p + "x").returncode == 3


# ---- the row checks: the silent skip
def checks(tmp_path, seen, monkeypatch, skip=("FIXEDCYC", "TOOLSTALE"), elab="d"):
    for n in ("check_relaysink", "check_leafparams", "check_rowsink", "check_modules"):
        monkeypatch.setattr(RC, n, lambda *a, _n=n: seen.append(_n) or [])
    d = tmp_path / "d"
    d.mkdir(exist_ok=True)
    return RC.check_all(str(tmp_path), "plan.json", {"asbuilt": {"top": "top"}}, None, str(d) if elab else None, "auto", skip, "warn")


@pytest.mark.parametrize("form", ["plain", "zst", "gz"])
def test_row_checks_run_on_a_packed_netlist(tmp_path, monkeypatch, form):
    (tmp_path / "d").mkdir()
    put(tmp_path / "d", form)
    seen = []
    assert checks(tmp_path, seen, monkeypatch) == []
    assert seen == ["check_relaysink", "check_leafparams", "check_rowsink", "check_modules"]


def test_row_checks_without_or_with_a_damaged_netlist_fail_and_name_the_checks(tmp_path, monkeypatch):
    out = checks(tmp_path, [], monkeypatch)
    assert len(out) == 1 and out[0].startswith("FAIL ELABNET") and "RELAYSINK, LEAFPARAM, ROWSINK, MODULES NOT checked" in out[0]
    put(tmp_path / "d", "zst", cut=True)
    out = checks(tmp_path, [], monkeypatch)
    assert len(out) == 1 and out[0].startswith("FAIL ELABNET") and "NOT checked" in out[0]
    seen = []
    assert checks(tmp_path, seen, monkeypatch, elab=None) == [] and seen == ["check_modules"]     # no elab folder named: as before


def test_sink_evidence(tmp_path):
    put(tmp_path, "zst", '{"a.b[0]": ["pin", "c.d[0]", 2, 1]}', name="bind_sinks.json")
    assert json.loads(BS.required_sink_sidecar(tmp_path).read_text()) == {"a.b[0]": ["pin", "c.d[0]", 2, 1]}
    with pytest.raises(FileNotFoundError):
        BS.required_sink_sidecar(tmp_path / "none")


def test_streamed_sinks_reader_takes_a_packed_file_and_stops_on_a_cut_one(tmp_path):
    sys.path.insert(0, str(ROOT / "tools/s81_dv/layer_prog"))
    from bound_die import object_items
    doc = {f"s{i}": ["pin", f"d{i}", i, 1] for i in range(5000)}
    put(tmp_path, "zst", json.dumps(doc), name="bind_sinks.json")
    assert dict(object_items(tmp_path / "bind_sinks.json", 1000)) == doc
    put(tmp_path, "zst", json.dumps(doc), name="bind_sinks.json", cut=True)
    with pytest.raises(ValueError):
        dict(object_items(tmp_path / "bind_sinks.json", 1000))


# ---- no reader outside bind_files.py may decide by the plain file alone
ALONE = re.compile(r"""['"](asbuilt|bind_sinks)\.json['"]\)*\.(is_file|exists)\(|isfile\([^\n]*['"](asbuilt|bind_sinks)\.json['"]""")
LEFT = {"tools/die_plan/bind_elab.py"}


def test_no_tool_asks_for_the_plain_file_alone():
    r = subprocess.run(["git", "-C", str(ROOT), "ls-files", "tools/*.py", "physical/die_plan/*.py"], capture_output=True, text=True)
    bad = []
    for f in r.stdout.split():
        p = ROOT / f
        if not p.is_file() or p.name.startswith("test_") or f in LEFT:
            continue
        bad += [f"{f}:{i}: {ln.strip()[:120]}" for i, ln in enumerate(p.read_text(errors="replace").splitlines(), 1) if ALONE.search(ln) and ".zst" not in ln]
    assert not bad, "\n".join(bad)

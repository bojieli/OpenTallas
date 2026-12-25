import hashlib
import os

import pytest

import tile_swap as S


def mk(tmp, name, data):
    p = tmp / name
    p.write_bytes(data)
    return p


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tile(tmp):
    d = tmp / "t1"
    d.mkdir()
    (d / "routed.odb").write_bytes(b"old odb")
    (d / "drt_drc.rpt").write_bytes(b"violation type: Short\n")      # original report with content
    (d / "drt.log").write_bytes(b"log")
    other = tmp / "band"
    other.mkdir()
    os.link(d / "drt_drc.rpt", other / "drt_drc.rpt")                # another directory's hardlink of the report
    os.link(d / "routed.odb", other / "routed.odb")
    return d, other


def test_swap_never_changes_a_hardlink_partner(tmp_path):
    d, other = tile(tmp_path)
    new_odb = mk(tmp_path, "new.odb", b"new odb")
    new_rpt = mk(tmp_path, "new.rpt", b"")
    S.swap(str(d), str(new_odb), str(new_rpt), sha(b"new odb"), str(tmp_path / "ledger.tsv"))
    assert (other / "drt_drc.rpt").read_bytes() == b"violation type: Short\n"       # partner untouched
    assert (other / "routed.odb").read_bytes() == b"old odb"
    assert (d / "drt_drc.rpt").read_bytes() == b"" and (d / "routed.odb").read_bytes() == b"new odb"
    assert os.stat(d / "drt_drc.rpt").st_ino != os.stat(other / "drt_drc.rpt").st_ino
    assert (d / "drt_drc_pre_old.rpt").read_bytes() == b"violation type: Short\n"
    assert (d / "routed_pre_old.odb").read_bytes() == b"old odb"


def test_ledger_row_and_sha_abort(tmp_path):
    d, _ = tile(tmp_path)
    new_odb = mk(tmp_path, "new.odb", b"new odb"); new_rpt = mk(tmp_path, "new.rpt", b"")
    with pytest.raises(SystemExit):
        S.swap(str(d), str(new_odb), str(new_rpt), "0" * 64, str(tmp_path / "ledger.tsv"))
    assert (d / "routed.odb").read_bytes() == b"old odb" and not (d / "routed_pre_old.odb").exists()
    old, new = S.swap(str(d), str(new_odb), str(new_rpt), sha(b"new odb"), str(tmp_path / "ledger.tsv"), note="n")
    rows = (tmp_path / "ledger.tsv").read_text().splitlines()
    assert rows[0].startswith("tile\t") and rows[1].split("\t")[:3] == ["t1", sha(b"old odb"), sha(b"new odb")]


def test_second_swap_needs_a_new_suffix(tmp_path):
    d, _ = tile(tmp_path)
    a = mk(tmp_path, "a.odb", b"a"); r = mk(tmp_path, "r.rpt", b"")
    S.swap(str(d), str(a), str(r), sha(b"a"), str(tmp_path / "l.tsv"))
    b = mk(tmp_path, "b.odb", b"b")
    with pytest.raises(SystemExit):
        S.swap(str(d), str(b), str(r), sha(b"b"), str(tmp_path / "l.tsv"))
    S.swap(str(d), str(b), str(r), sha(b"b"), str(tmp_path / "l.tsv"), suffix="fold")
    assert (d / "routed_pre_old.odb").read_bytes() == b"old odb" and (d / "routed_pre_fold.odb").read_bytes() == b"a"

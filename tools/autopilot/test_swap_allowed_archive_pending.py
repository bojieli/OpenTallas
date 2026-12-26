"""swap_allowed: a host-held ARCHIVE-PENDING row stands in for the archive index row of the record, and only a valid one (COORD 12-26)"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import swap_allowed as sa  # noqa: E402

NOW = 1798300000
REC, DB, OTHER = "a" * 64, "b" * 64, "c" * 64
GATE = "SIGNED, strict DRC 0: lanes/evidence/X/gate.txt"


def stamp(age_h, now=NOW):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - age_h * 3600))


def row(now=NOW, age=1, **kw):
    r = dict(die="QC", unit="u1", record_sha256=REC, db_sha256=DB, meta_sha256=REC, host1="epyc10", db_path1="/a/6_final.odb", db_sha1=DB,
             readback1_utc=stamp(age, now), host2="epyc13", db_path2="/b/6_final.odb", db_sha2=DB, readback2_utc=stamp(1, now), reason="no space")
    r.update(kw)
    return "\t".join(r[k] for k in sa.archive_pending.COLUMNS)


@pytest.fixture
def tree(tmp_path):
    lanes = tmp_path / "lanes"
    (lanes / "evidence" / "X").mkdir(parents=True)
    (lanes / "evidence" / "X" / "gate.txt").write_text("gate passed\n")
    index = tmp_path / "index.json"
    index.write_text(json.dumps({"agidock_index_tsv": "die\telement\trecord\nqwen_compute\tu1\t" + OTHER + "\n"}))

    def run(rows, record=REC, unit="u1", now=NOW, write=False):
        (lanes / "ARCHIVE-PENDING.tsv").write_text("\t".join(sa.archive_pending.COLUMNS) + "\n" + "".join(r + "\n" for r in rows))
        return sa.append(lanes, "QC", unit, record, GATE, index=index, author="t", write=write, now=now)[0]
    run.tmp, run.lanes, run.index = tmp_path, lanes, index
    return run


def test_valid_marker_is_accepted_and_named(tree):
    f = tree([row()], write=True).split("\t")
    assert f[:3] == ["QC", "u1", REC]
    assert "ARCHIVE-PENDING hosts epyc10 + epyc13" in f[3]
    assert f[7] == "lanes/evidence/X/gate.txt"             # the cited file is still the gate's own path
    assert ("QC", "u1", REC) in sa.read(tree.lanes)[0]


def test_record_in_the_index_needs_no_marker(tree):
    assert "ARCHIVE-PENDING" not in tree([], record=OTHER)


@pytest.mark.parametrize("rows, why", [
    ([], "no ARCHIVE-PENDING row"),
    ([row(host2="")], "two hosts"),
    ([row(host2="-")[:-9]], "ARCHIVE-PENDING"),
    ([row(host2="EPYC10")], "two hosts"),
    ([row(db_sha1=OTHER)], "read-back shas"),
    ([row(db_sha2=OTHER)], "read-back shas"),
    ([row(db_sha2=DB[:12])], "64 lowercase hex"),
    ([row(age=73)], "72 h"),
    ([row(readback2_utc=stamp(73))], "72 h"),
    ([row(readback1_utc=stamp(-2))], "future"),
    ([row(meta_sha256=OTHER)], "meta_sha256"),
    ([row(unit="u2")], "no ARCHIVE-PENDING row"),
    ([row(die="KV")], "no ARCHIVE-PENDING row"),
    ([row(record_sha256=OTHER, meta_sha256=OTHER)], "no ARCHIVE-PENDING row"),
    ([row(), row(age=73)], "72 h"),                        # the newest row decides
    ([row(), row(db_sha2=OTHER)], "read-back shas"),
])
def test_refused_without_a_valid_marker(tree, rows, why):
    with pytest.raises(ValueError, match="not in the archive index") as e:
        tree(rows)
    assert why in str(e.value)
    assert not (tree.lanes / sa.NAME).exists()


def test_unknown_unit_stays_refused(tree):
    with pytest.raises(ValueError, match="not a unit of the archive index"):
        tree([row(unit="u9")], unit="u9")


def test_command_line(tree):
    now = time.time()
    env = dict(os.environ, COUNT_COORD_ALLOW_NONHUB="1")      # a scratch tree, not the hub
    (tree.lanes / "ARCHIVE-PENDING.tsv").write_text(row(now=now) + "\n")
    cmd = [sys.executable, str(HERE / "swap_allowed.py"), "add", "--coord", str(tree.tmp), "--index", str(tree.index), "--die", "QC", "--unit", "u1",
           "--record", REC, "--gate", GATE]
    ok = subprocess.run(cmd, capture_output=True, text=True, env=env)
    assert ok.returncode == 0 and "DRY RUN" in ok.stdout and "ARCHIVE-PENDING hosts" in ok.stdout, ok.stderr
    (tree.lanes / "ARCHIVE-PENDING.tsv").write_text(row(now=now, age=80) + "\n")
    bad = subprocess.run(cmd, capture_output=True, text=True, env=env)
    assert bad.returncode == 2 and "72 h" in bad.stderr

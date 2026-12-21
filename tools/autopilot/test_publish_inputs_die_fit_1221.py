"""R93 N13 (TOOLFIX-F): DIE-FIT.tsv decides whether a DIE-BOUND pin may swap a counted unit, so its content is hashed into the publish inputs line of the tally.
It is NOT a required ledger: absent = no swap, count kept (fail closed), and it must never make the hourly count refuse."""
import ast
from pathlib import Path
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hub_coord  # noqa: E402
import stage1_tally as S  # noqa: E402
from test_stage1_tally import _publish, item, seed_required_ledgers  # noqa: E402


def hashes(tmp_path, die_fit=None, other=None):
    lanes = tmp_path / "lanes"
    lanes.mkdir(exist_ok=True)
    cache = tmp_path / "cache.json"
    cache.write_text("{}")
    f = lanes / "DIE-FIT.tsv"
    if die_fit is None:
        f.unlink(missing_ok=True)
    else:
        f.write_text(die_fit)
    if other is not None:
        (lanes / "DIE-FIT-OTHER.tsv").write_text(other)
    return S.input_hashes([], cache, lanes)


def test_die_fit_is_a_publish_input_and_an_optional_ledger():
    assert "DIE-FIT.tsv" in S.PUBLISH_INPUTS
    assert "DIE-FIT.tsv" in hub_coord.OPTIONAL_LEDGERS and "DIE-FIT.tsv" not in hub_coord.REQUIRED_LEDGERS


def test_a_change_of_die_fit_changes_the_inputs_hashes_and_the_header_line(tmp_path):
    fits, nofit = "S81\tu\tyes\tyes\tabcdef012345\tFITS\n", "S81\tu\tyes\tyes\tabcdef012345\tFITX\n"
    assert len(fits) == len(nofit)                          # same size: a hash of the size or the line count alone would not see the change
    a, b = hashes(tmp_path, fits), hashes(tmp_path, nofit)
    assert a["DIE-FIT.tsv"] != b["DIE-FIT.tsv"] and len(a["DIE-FIT.tsv"]) == 12
    assert hashes(tmp_path)["DIE-FIT.tsv"] == "absent"
    text = S.published_text([dict(die="QC", stage1="yes", signed="no")], "t", "r1", a, "s")
    line = next(ln for ln in text.splitlines() if ln.startswith("inputs: "))
    assert "DIE-FIT.tsv=%s" % a["DIE-FIT.tsv"] in line
    assert text != S.published_text([dict(die="QC", stage1="yes", signed="no")], "t", "r1", b, "s")     # only DIE-FIT.tsv differs


def test_the_hashed_file_is_the_file_the_tally_reads(tmp_path):
    """a content change of ANOTHER file must not move the DIE-FIT hash, and the tally's own die_fit_fits call names the same file"""
    one = hashes(tmp_path, "x\n", other="1\n")["DIE-FIT.tsv"]
    assert hashes(tmp_path, "x\n", other="2\n")["DIE-FIT.tsv"] == one
    called = []
    for node in ast.walk(ast.parse(Path(S.__file__).read_text())):
        if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "die_fit_fits":
            called += [n.value for a in node.args for n in ast.walk(a) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    assert called == ["DIE-FIT.tsv"] and called[0] in S.PUBLISH_INPUTS


def test_the_publish_path_reads_the_hashed_file(tmp_path, monkeypatch):
    """the real publish (S.write): the path die_fit_fits is called with is the hub's lanes/DIE-FIT.tsv, the file PUBLISH_INPUTS hashes (a tally that read another path would hash one file and judge on another)"""
    seed_required_ledgers(tmp_path)
    lanes = hub_coord.lanes(tmp_path)
    seen = []
    real = S.die_fit_fits
    monkeypatch.setattr(S, "die_fit_fits", lambda path: seen.append(Path(path)) or real(path))
    _publish(tmp_path, [item("a")])
    assert seen == [lanes / "DIE-FIT.tsv"]
    assert "DIE-FIT.tsv" in S.PUBLISH_INPUTS and (lanes / "DIE-FIT.tsv").parent == lanes


@pytest.mark.parametrize("rows", [0, 3])
def test_a_missing_die_fit_does_not_make_the_ledger_check_refuse(tmp_path, rows):
    hub = tmp_path / hub_coord.HUB_NAME
    lanes = hub / "lanes"
    lanes.mkdir(parents=True)
    for n in hub_coord.REQUIRED_LEDGERS:
        (lanes / n).parent.mkdir(parents=True, exist_ok=True)
        (lanes / n).write_text("".join("r%d\n" % i for i in range(3)))
    assert not (lanes / "DIE-FIT.tsv").exists()
    hub_coord.check_ledgers(hub)                       # raises CoordError when a required ledger is missing or collapsed
    (lanes / "DIE-FIT.tsv").write_text("".join("r%d\n" % i for i in range(rows)))     # empty or a few rows: still no refusal
    hub_coord.check_ledgers(hub)

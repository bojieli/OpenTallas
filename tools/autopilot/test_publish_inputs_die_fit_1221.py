"""R93 N13 (TOOLFIX-F): DIE-FIT.tsv decides whether a DIE-BOUND pin may swap a counted unit, so its content is hashed into the publish inputs line of the tally."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hub_coord  # noqa: E402
import stage1_tally as S  # noqa: E402


def hashes(tmp_path, die_fit=None):
    lanes = tmp_path / "lanes"
    lanes.mkdir(exist_ok=True)
    cache = tmp_path / "cache.json"
    cache.write_text("{}")
    f = lanes / "DIE-FIT.tsv"
    if die_fit is None:
        f.unlink(missing_ok=True)
    else:
        f.write_text(die_fit)
    return S.input_hashes([], cache, lanes)


def test_die_fit_is_a_publish_input_and_a_required_ledger():
    assert "DIE-FIT.tsv" in S.PUBLISH_INPUTS
    assert "DIE-FIT.tsv" in hub_coord.REQUIRED_LEDGERS and "DIE-FIT.tsv" not in hub_coord.OPTIONAL_LEDGERS


def test_a_change_of_die_fit_changes_the_inputs_hashes_and_the_header_line(tmp_path):
    a, b = hashes(tmp_path, "S81\tu\tyes\tyes\tabcdef012345\tFITS\n"), hashes(tmp_path, "S81\tu\tyes\tyes\tabcdef012345\tNO-FIT\n")
    assert a["DIE-FIT.tsv"] != b["DIE-FIT.tsv"] and len(a["DIE-FIT.tsv"]) == 12
    assert hashes(tmp_path)["DIE-FIT.tsv"] == "absent"
    text = S.published_text([dict(die="QC", stage1="yes", signed="no")], "t", "r1", a, "s")
    line = next(ln for ln in text.splitlines() if ln.startswith("inputs: "))
    assert "DIE-FIT.tsv=%s" % a["DIE-FIT.tsv"] in line
    text_b = S.published_text([dict(die="QC", stage1="yes", signed="no")], "t", "r1", b, "s")
    assert text != text_b                                   # the published header differs when only DIE-FIT.tsv differs

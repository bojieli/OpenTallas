"""The S81 token rate with the accepted-cost ledger: the numbers the report names, and the read as a term of its own."""
import copy
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools/throughput"))
import s81_ledger_rate as T  # noqa: E402


@pytest.fixture(scope="module")
def data():
    return T.load()


def test_rate_is_the_one_in_the_report(data):
    s = json.loads((ROOT / "results/arch/token_path_20261009/systems.json").read_text())["ds_rom"]["per_user_with_ledger"]
    assert T.rates() == {"ar": s["AR"]["value"], "mtp": s["MTP"]["value"]}
    alt = s["all_rows_on_every_reading_die"]
    slow, fast = T.rates(11041, 0), T.rates(9529, 0)
    assert [slow["ar"], fast["ar"]] == alt["AR"]["value"] and [slow["mtp"], fast["mtp"]] == alt["MTP"]["value"]


def test_ar_equals_the_plain_sum_of_the_ledger(data):
    docs, led = data
    tot = docs["ar"]["totals"]
    added = sum((r["per_workload"].get("ar") or {}).get("added_cycles") or 0 for r in T.ledger_rows(led))
    assert T.rate(docs["ar"], led, "ar") == pytest.approx(tot["tok_s"] * tot["cycles"] / (tot["cycles"] + added), abs=0.1)


def test_nothing_added_gives_the_published_rate(data):
    docs, led = data
    none = dict(led, rows=[])
    for w, doc in docs.items():
        node = next(n for n in doc["nodes"] if n["id"].endswith("L2.attn.rows_allgather"))
        assert T.rate(doc, none, w, exchange=node["cycles"]) == pytest.approx(doc["totals"]["tok_s"], abs=0.1)


@pytest.mark.parametrize("w", ["ar", "mtp"])
def test_the_read_counts(data, w):
    docs, led = data
    r = [T.rate(docs[w], led, w, read=c) for c in (811, 3000, 9529)]
    assert r[0] - r[1] > 5 and r[1] - r[2] > 5
    with pytest.raises(ValueError):
        T.rate(docs[w], led, w, read=-1)


def test_mtp_pays_the_slowest_stage_for_every_position(data):
    docs, led = data
    doc = copy.deepcopy(docs["mtp"])
    for n in doc["nodes"]:
        if n.get("op") == "wave.busy":
            n["op"] = "other"
    assert T.rate(doc, led, "mtp", read=9529) > T.rate(docs["mtp"], led, "mtp", read=9529) + 50


def test_superseded_rows_do_not_count(data):
    docs, led = data
    more = copy.deepcopy(led)
    row = copy.deepcopy(T.ledger_rows(led)[0])
    row["per_workload"]["ar"]["added_cycles"] = 50000.0
    more["rows"].append(dict(row, status="superseded"))
    assert T.rate(docs["ar"], more, "ar") == T.rate(docs["ar"], led, "ar")
    more["rows"][-1]["status"] = "proposed"
    assert T.rate(docs["ar"], more, "ar") < T.rate(docs["ar"], led, "ar") - 50


def test_the_generated_pages_carry_the_note():
    spec = importlib.util.spec_from_file_location("token_path_systems", ROOT / "tools/token_path_systems.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    s = json.loads((mod.OUT / "systems.json").read_text())
    page, doc = (mod.OUT / "README.md").read_text(), mod.DOC.read_text()
    assert page == mod.readme(s) and mod.doc_section(s) in doc
    for text in (page, doc):
        assert "superseded" in text and "1,259.6" in text and "3,655.4" in text and "1,447.7" in text
        assert "isn't built" in text and "no whole token has been simulated" in text and all(x in text for x in ("1,195.", "3,444."))

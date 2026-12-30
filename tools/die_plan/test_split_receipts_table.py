"""The RTL in git must be the RTL of a receipted split-lane reference, or every KV bind of this tree stops."""
import json
import shutil
from pathlib import Path

import split_receipts_table as T

ROOT = Path(__file__).resolve().parents[2]
TABLE = json.loads((ROOT / T.TABLE).read_text())


def copy(tmp_path, name):
    for m in TABLE["references"][name]["modules"]:
        d = tmp_path / m["file"]
        d.parent.mkdir(parents=True, exist_ok=True)
        if not d.exists():
            shutil.copy(ROOT / m["file"], d)
    return tmp_path


def test_this_tree_has_a_receipt():
    name, bad = T.check(ROOT, TABLE)
    assert name, f"no receipted split-lane reference stands for this RTL: {bad}; see tools/die_plan/split_receipts_table.py"


def test_every_reference_names_all_modules():
    own = set((TABLE.get("base", {}).get("receipts_by_netlist") or {}).values())     # another netlist may have more driver modules
    own |= {e["receipt"] for e in (TABLE.get("base", {}).get("receipts_by_key") or {}).values()}
    lists = {n: sorted(m["module"] for m in r["modules"]) for n, r in TABLE["references"].items()}
    first = next(x for n, x in lists.items() if n not in own)
    assert len(first) >= 31 and all(x == first or (n in own and set(first) < set(x)) for n, x in lists.items())


def test_every_receipt_of_the_base_stands_for_this_rtl():
    base = TABLE.get("base")
    for name in [base["receipt"], *(base.get("receipts_by_netlist") or {}).values(),
                 *(e["receipt"] for e in (base.get("receipts_by_key") or {}).values())] if base else []:
        assert T.check(ROOT, TABLE)[1][name] == []


def test_an_edit_of_the_control_tile_turns_red(tmp_path):
    name, _ = T.check(ROOT, TABLE)
    tree = copy(tmp_path, name)
    assert T.check(tree, TABLE)[0] == name
    f = tree / "rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv"
    text = f.read_text()
    assert "JOIN_GO=2" in text
    f.write_text(text.replace("JOIN_GO=2", "JOIN_GO=3"))
    got, bad = T.check(tree, TABLE)
    assert got is None and "ot_qwen_tp8_pv_wide_ctl_tbf" in bad[name]


def test_a_missing_file_turns_red(tmp_path):
    name, _ = T.check(ROOT, TABLE)
    tree = copy(tmp_path, name)
    (tree / "rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv").unlink()
    assert T.check(tree, TABLE)[0] is None


def test_a_mixture_of_two_references_is_no_match(tmp_path):
    (tmp_path / "a.sv").write_text("module a;\nendmodule\n")
    (tmp_path / "b.sv").write_text("module b;\nendmodule\n")
    a, b = T.body_sha(tmp_path, "a.sv", "a"), T.body_sha(tmp_path, "b.sv", "b")
    row = lambda x, y: dict(modules=[dict(module="a", file="a.sv", sha256=x), dict(module="b", file="b.sv", sha256=y)])
    assert T.check(tmp_path, dict(references=dict(x=row(a, "0"), y=row("0", b))))[0] is None
    assert T.check(tmp_path, dict(references=dict(x=row(a, "0"), y=row(a, b))))[0] == "y"

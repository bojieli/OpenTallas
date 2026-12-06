"""rows_qc_seams.tool_hunks: a staged copy of the row script (no clock_landings.py beside it) must be pointed at main with
--main-tools, and refuses with a clear message otherwise (r002u NOT-READY 12-06: [Errno 2] clock_landings.py, plan not written)."""
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_qc_seams as R  # noqa: E402

HERE = Path(__file__).resolve().parent
FILES = ("clock_landings.py", "landing_contract.py", "schema.py", "gen_phys.py")


def test_missing_main_tools_refused(tmp_path):
    with pytest.raises(ValueError, match="--main-tools"):
        R.tool_hunks(tmp_path, main_tools=tmp_path / "empty")


def test_main_tools_given_is_idempotent_on_main_tree(tmp_path):
    tree = tmp_path / "tree"
    tree.mkdir()
    for f in FILES:
        shutil.copy(HERE / f, tree / f)
    assert R.tool_hunks(tree, main_tools=HERE) == []

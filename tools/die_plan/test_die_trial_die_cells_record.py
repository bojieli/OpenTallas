"""the kit records the --die-cells file (START stages) it was built with: a copy in the kit and its sha in kit.json (count_align_plan --start-solved-kit)"""
import ast
import hashlib
import inspect
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT


def test_record_copies_the_file_and_records_the_sha_of_the_copied_bytes(tmp_path):
    src = tmp_path / "start_stages.json"; src.write_text('{"stages": []}')
    meta = {}
    rec = DT.record_die_cells_file(tmp_path / "kit", meta, src)
    assert meta["die_cells_file"] == rec and rec["name"] == "die_cells/start_stages.json" and rec["source"] == str(src)
    copy = tmp_path / "kit" / rec["name"]
    assert copy.read_bytes() == src.read_bytes() and rec["sha256"] == hashlib.sha256(copy.read_bytes()).hexdigest()


def test_write_kit_records_when_die_cells_were_given_and_main_sets_the_source():
    wk = ast.parse(textwrap.dedent(inspect.getsource(DT.write_kit)))
    calls = [n for n in ast.walk(wk) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "record_die_cells_file"]
    assert len(calls) == 1 and [ast.unparse(a) for a in calls[0].args] == ["out", "meta", "DIE_CELLS_SRC"]
    # the call sits before kit.json is written
    src = inspect.getsource(DT.write_kit)
    assert src.index("record_die_cells_file(out, meta, DIE_CELLS_SRC)") < src.index('(out / "kit.json").write_text')
    main_src = inspect.getsource(DT)
    assert 'globals()["DIE_CELLS_SRC"] = a.die_cells' in main_src and 'globals()["DIE_CELLS_SRC"] = None' in main_src

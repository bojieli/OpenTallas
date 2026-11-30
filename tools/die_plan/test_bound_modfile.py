"""wire_pipe must not call a pinned generator for bound_file (KV core8n 11-29: pin set refused, kits fell back to the bind rt)"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def test_wire_pipe_takes_bound_file_from_an_unpinned_module():
    import bind_tool_stamp as BTS
    assert "bound_modfile.py" not in BTS.GENERATORS
    src = (HERE / "wire_pipe.py").read_text()
    assert "RD.bound_file" not in src and re.search(r"BMF\.bound_file\(", src)

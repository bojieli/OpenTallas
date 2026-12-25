import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage1_backfill as B  # noqa: E402


def test_memory_scales_with_instance_count(tmp_path):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"x")
    assert B.mem_gb(str(odb)) == 8
    (tmp_path / "6_final.def").write_text("VERSION 5.8 ;\nCOMPONENTS 9825047 ;\n")
    assert B.mem_gb(str(odb)) == 107

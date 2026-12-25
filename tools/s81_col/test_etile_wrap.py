"""etile_wrap smoke test: the emitter parses, and its module header documents the kit port set (the proofs are run results on real regions: rc 0 with mutation rejection for ET00 h9_r2 c10, ET01 h9_r2 c14, ET02/ET03 h9_r0_p2 c2, ET04 h10_r1 cld c8)."""
import ast
from pathlib import Path

SRC = (Path(__file__).resolve().parent / "etile_wrap.py").read_text()


def test_parses_and_names_the_kit_ports():
    ast.parse(SRC)
    for p in ("xai_i", "xbi_i", "cc_i", "rst_i", "lane_a_o", "lane_b_o", "es_o", "st_o"):
        assert p in SRC
    assert "dup.json" in SRC and "rename.json" in SRC

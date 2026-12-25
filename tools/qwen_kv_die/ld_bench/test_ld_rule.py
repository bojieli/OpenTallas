"""KV-R5F-BENCH: LD rule guard. Full RTL bench = ld_bench/matrix.sh (run via ot-run): D=0 LD=2 PASS, LD 1/3 FAIL; D=1 LD=3 PASS, LD 1/2/4 FAIL."""
import re
from pathlib import Path
SRC = (Path(__file__).resolve().parents[1] / "kv_static_programme.py").read_text()


def test_ld_rule_present_and_opt_in():
    assert re.search(r"^LD_RETURN_BASE = 2\b", SRC, re.M)
    assert "OT_KV_LD_PER_GROUP" in SRC and "ld_g = LD_RETURN_BASE + d_g" in SRC
    assert "(ld_g << 4) | pr[\x27rc\x27]" in SRC


def test_default_image_unchanged():
    assert "ld_g = pr[\x27ld\x27]" in SRC
